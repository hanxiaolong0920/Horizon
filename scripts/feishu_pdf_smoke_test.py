"""Send one synthetic PDF to the configured Feishu test chat."""
from datetime import datetime, timezone
import asyncio
import os

from src.models import (
    ContentAnalysis, ContentArtifact, ContentBlock, ContentItem,
    ProcessingResult, ClassificationResult, SourceType,
)
from src.services.feishu_app import FeishuAppBotNotifier


async def main() -> None:
    notifier = FeishuAppBotNotifier.from_env()
    if notifier is None:
        raise SystemExit("Missing FEISHU_APP_ID, FEISHU_APP_SECRET, or FEISHU_CHAT_ID")
    item = ContentItem(
        id="smoke:feishu-pdf:001",
        source_type=SourceType.RSS,
        title="Horizon Feishu PDF delivery smoke test",
        url="https://example.com/horizon-feishu-pdf-smoke-test",
        published_at=datetime.now(timezone.utc),
        content="Synthetic test record. No source article text is included.",
        author="Horizon automated test",
        metadata={"feed_name": "Horizon PDF delivery test"},
        processing=ProcessingResult(
            classification=ClassificationResult(profile="vehicle-control", method="ai_match"),
            analysis=ContentAnalysis(
                score=9.0,
                reason="验证飞书 PDF 文件上传与消息投递链路。",
                summary="这是一条合成测试资讯，用于验证 Horizon 是否能够生成中文 PDF 并发送到指定飞书群聊。",
                tags=["Horizon", "PDF", "Feishu", "smoke-test"],
            ),
            artifacts={
                "zh": ContentArtifact(
                    language="zh",
                    title="Horizon 飞书 PDF 投递测试",
                    blocks=[
                        ContentBlock(
                            id="test-result",
                            title="测试内容",
                            content="如果你能在测试群收到并打开本 PDF，说明文件生成、上传和消息发送链路正常。",
                            primary=True,
                        )
                    ],
                )
            },
        ),
    )
    await notifier.send_item_pdf(item, language="zh", index=1)
    print("FEISHU_PDF_SMOKE_TEST=SUCCESS")
    print("已向配置的飞书测试群发送 1 份合成测试 PDF。")


if __name__ == "__main__":
    asyncio.run(main())
