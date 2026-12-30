"""Feishu/Lark collapsible daily summary cards."""

import json
import logging
from typing import Any

logger = logging.getLogger(__name__)

from ..ai.localization import get_labels
from ..ai.markdown_utils import clean_app_summary_markdown
from ..ai.summarizer import DailySummarizer
from ..models import ContentItem


def _text(value: str) -> dict[str, str]:
    return {"tag": "plain_text", "content": value}


def _markdown(content: str) -> dict[str, str]:
    return {"tag": "markdown", "content": content}


def _collapsible_panel(title: str, content: str) -> dict[str, Any]:
    return {
        "tag": "collapsible_panel",
        "expanded": False,
        "header": {
            "title": _text(title),
            "icon": {
                "tag": "standard_icon",
                "token": "down-small-ccm_outlined",
                "size": "16px 16px",
            },
            "icon_position": "right",
            "icon_expanded_angle": -180,
        },
        "border": {"color": "grey", "corner_radius": "5px"},
        "elements": [_markdown(clean_app_summary_markdown(content))],
    }


# Card for messages that are not a daily summary; placeholders are filled by
# the webhook renderer.
TEXT_CARD_TEMPLATE: dict[str, Any] = {
    "msg_type": "interactive",
    "card": {
        "schema": "2.0",
        "config": {"wide_screen_mode": True},
        "header": {"title": _text("#{message_title}"), "template": "blue"},
        "body": {"elements": [_markdown("#{summary}")]},
    },
}


def _overview(
    labels: dict[str, str], date: str, item_count: int, all_items_count: int,
    run_diagnostics: str | None = None,
) -> str:
    """Summarize the selection without repeating the items listed in panels."""
    header = f"# {labels['header']} - {date}\n\n"
    if item_count == 0:
        overview = header + f"> {labels['collapsible_empty'].format(total=all_items_count)}"
        return overview + ("\n\n" + run_diagnostics if run_diagnostics else "")
    selected = labels["overview_selected"].format(
        selected=item_count, total=all_items_count
    )
    overview = header + f"> {selected}\n\n{labels['collapsible_details']}"
    return overview + ("\n\n" + run_diagnostics if run_diagnostics else "")


# Keep a safety margin below Feishu's 30 KB card payload limit.
MAX_FEISHU_CARD_BYTES = 27 * 1024


def _fit_card_to_size(card: dict[str, Any], max_bytes: int = MAX_FEISHU_CARD_BYTES) -> dict[str, Any]:
    """Drop lowest-priority trailing panels until the serialized request fits."""
    elements = card["body"]["elements"]
    removed = 0

    def payload_size() -> int:
        request = {"msg_type": "interactive", "card": card}
        return len(json.dumps(request, ensure_ascii=False).encode("utf-8"))

    while payload_size() > max_bytes:
        panel_index = next(
            (i for i in range(len(elements) - 1, 0, -1)
             if elements[i].get("tag") == "collapsible_panel"),
            None,
        )
        if panel_index is None:
            raise ValueError(
                f"Feishu card overview alone exceeds the {max_bytes}-byte safety limit"
            )
        elements.pop(panel_index)
        removed += 1

        # Remove a group heading if its last panel was just removed.
        if panel_index > 0 and elements[panel_index - 1].get("tag") == "markdown":
            heading = elements[panel_index - 1].get("content", "")
            if heading.startswith("## ") and not any(
                element.get("tag") == "collapsible_panel"
                for element in elements[panel_index:]
            ):
                elements.pop(panel_index - 1)

    if removed:
        note = _markdown(
            f"> Note: {removed} lower-priority items were omitted from this Feishu message "
            "to fit the platform size limit. The full report remains available on the website/PDF."
        )
        elements[0]["content"] += "\n\n" + note["content"]
        # Recheck after adding the notice; remove more panels if necessary.
        while payload_size() > max_bytes:
            panel_index = next(
                (i for i in range(len(elements) - 1, 0, -1)
                 if elements[i].get("tag") == "collapsible_panel"),
                None,
            )
            if panel_index is None:
                elements[0]["content"] = elements[0]["content"].replace(
                    "\n\n" + note["content"], ""
                )
                break
            elements.pop(panel_index)
            removed += 1
        logger_message = (
            f"Feishu card trimmed by {removed} items to {payload_size()} bytes "
            f"(limit {max_bytes})."
        )
        logger.warning(logger_message)

    return card


def build_collapsible_message(
    important_items: list[ContentItem],
    all_items_count: int,
    date: str,
    lang: str,
    summarizer: DailySummarizer,
    run_diagnostics: str | None = None,
) -> dict[str, Any]:
    """Render the webhook variables and Card JSON 2.0 body for one daily summary."""
    labels = get_labels(lang)
    title = labels["title_collapsible"].format(date=date)
    overview = _overview(labels, date, len(important_items), all_items_count, run_diagnostics)
    elements: list[dict[str, Any]] = [_markdown(overview)]

    view = summarizer.build_view(important_items, lang)
    for group in view.groups:
        elements.append(_markdown(f"## {group.name}"))
        for view_item in group.items:
            panel_title = f"{view_item.index}. {view_item.title}"
            if view_item.score != "?":
                panel_title += f" ⭐️ {view_item.score}/10"
            content = summarizer.generate_webhook_item(
                view_item.item,
                language=lang,
                index=view_item.index,
                total=view_item.group_count,
                title=view_item.title,
                score=view_item.score,
            )
            elements.append(_collapsible_panel(panel_title, content))

    card = {
        "schema": "2.0",
        "config": {"wide_screen_mode": True, "update_multi": True},
        "header": {"title": _text(title), "template": "blue"},
        "body": {"elements": elements},
    }
    card = _fit_card_to_size(card)
    return {
        "message_title": title,
        "message_kind": "collapsible",
        "summary": overview,
        "_request_body_override": {"msg_type": "interactive", "card": card},
    }
