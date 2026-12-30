"""Main orchestrator coordinating the entire workflow."""

from collections import Counter
from datetime import datetime, timedelta, timezone
from functools import cached_property
from pathlib import Path
from typing import List, Optional

from rich.console import Console

from .cli.icons import get_icons
from .cli.summary import RunSummary
from .models import Config, ContentItem
from .storage.manager import StorageManager
from .services.publisher import DigestPublisher
from .scrapers.collector import FetchReport, SourceCollector, sub_source_label
from .ai.client import AIClient, create_ai_client
from .ai.analyzer import ContentAnalyzer
from .ai.enricher import ContentEnricher, EnrichmentBatchResult
from .ai.tokens import reset_usage
from .processing import ProfileRegistry, deduplication, filtering
from .processing.filtering import BalancedDigestResult
from .processing.selection import DigestSelector, FilteringPipelineResult
from .processing.tools import ToolRegistry


class HorizonOrchestrator:
    """Orchestrates the complete workflow for content aggregation and analysis."""

    def __init__(
        self,
        config: Config,
        storage: StorageManager,
        console: Optional[Console] = None,
        profiles: Optional[ProfileRegistry] = None,
        *,
        base_dir: Path | None = None,
    ):
        """Initialize orchestrator.

        Args:
            config: Application configuration
            storage: Storage manager
            console: Shared Rich Console instance
            profiles: Preloaded profiles, if supplied by the caller
            base_dir: Workspace for relative profile paths when loading profiles
        """
        self.config = config
        self.storage = storage
        self.console = console or Console(stderr=True)
        self.icons = get_icons(config.display.icon_style)
        if profiles is None:
            profiles = ProfileRegistry.from_config(config, base_dir=base_dir)
        else:
            profiles.validate_config(config)
        self.profiles = profiles
        self.collector = SourceCollector(config, self.console, self.icons)
        self.selector = DigestSelector(config, self.console, self.icons, get_analyzer=lambda: self.analyzer)
        self.publisher = DigestPublisher(config, storage, self.profiles, self.console, self.icons)

    @cached_property
    def ai_client(self) -> AIClient:
        """Share one client and account selection across the run's AI stages."""
        return create_ai_client(self.config.ai)

    @cached_property
    def analyzer(self) -> ContentAnalyzer:
        return ContentAnalyzer(
            self.ai_client, self.profiles, console=self.console,
            concurrency=self.config.ai.analysis_concurrency,
            throttle_sec=self.config.ai.throttle_sec,
        )

    async def run(self, force_hours: Optional[int] = None) -> None:
        """Execute the complete workflow.

        Args:
            force_hours: Hours already returned by collection_hours(). This
                method does not check the window again.
        """
        reset_usage()
        summary = RunSummary(self.console, self.icons)
        self.console.print(
            f"[bold cyan]{self.icons['start']} Horizon - Starting aggregation...[/bold cyan]\n"
        )

        self.publisher.check_subscriptions()

        try:
            since = self._determine_time_window(force_hours)
            self.console.print(
                f"{self.icons['date']} Fetching content since: "
                f"{since.strftime('%Y-%m-%d %H:%M:%S')}\n"
            )

            report, merged_items = await self.collect_for_digest(since)
            summary.collection(report, len(merged_items))
            if report.status == "failure":
                raise RuntimeError(report.failure_message())

            if not merged_items:
                summary.finish()
                return

            analyzed_items = await self.analyze_items(merged_items)
            self._print_score_distribution(analyzed_items)
            scored = sum(filtering.score_of(item) >= 0 for item in analyzed_items)
            summary.batch("Analysis", scored, len(merged_items))

            selected = await self.select_digest_items(analyzed_items)
            run_diagnostics = self._build_run_diagnostics(
                report, merged_items, analyzed_items, selected
            )
            summary.add("Selection", f"{len(selected.items):,} selected")
            self._print_selection(selected.items)
            enrichment = await self.enrich_items(selected.items)
            summary.batch("Enrichment", enrichment.succeeded_count, len(selected.items))
            if enrichment.status == "failure":
                # Background enrichment is an optional second AI pass. Keep the
                # already selected and analyzed items publishable when the free
                # model quota is exhausted; missing enrichment is preferable to
                # losing the entire digest.
                self.console.print(
                    "   Background enrichment unavailable; publishing the "
                    "selected items without added context.",
                    style="yellow", markup=False,
                )

            published = await self.publisher.publish(
                selected.items,
                total_fetched=report.total_fetched,
                date=datetime.now(timezone.utc).date().isoformat(),
                run_diagnostics=run_diagnostics,
            )
            summary.publication(published)
        except Exception as exc:
            summary.finish(error=exc)
            await self.publisher.notify_failure(exc)
            raise

        summary.finish()


    def _build_run_diagnostics(
        self,
        report: FetchReport,
        merged_items: List[ContentItem],
        analyzed_items: List[ContentItem],
        selection: FilteringPipelineResult,
    ) -> dict[str, str]:
        """Build a transparent, deterministic audit of collection and selection."""
        total = report.total_fetched
        merged = len(merged_items)
        analyzed = sum(
            1 for item in analyzed_items
            if item.processing and item.processing.analysis
            and item.processing.analysis.score is not None
        )
        failed = max(0, len(analyzed_items) - analyzed)
        selected_count = len(selection.items)
        # Keep integrations and tests that provide a lightweight selection
        # result compatible; production DigestSelector supplies every metric.
        threshold_count = getattr(selection, "threshold_count", analyzed)
        topic_count = getattr(selection, "topic_dedup_count", threshold_count)
        eligible_count = getattr(selection, "eligible_count", None)
        after_reanalysis = eligible_count if eligible_count is not None else topic_count
        cross_duplicates = max(0, total - merged)
        threshold_removed = max(0, analyzed - threshold_count)
        topic_removed = max(0, threshold_count - topic_count)
        reanalysis_removed = max(0, topic_count - after_reanalysis)
        quota_removed = max(0, after_reanalysis - selected_count)

        source_lines: list[str] = []
        for outcome in report.outcomes:
            status_note = (
                f"（异常：{outcome.status}）"
                if outcome.status in {"failure", "partial_failure"} else ""
            )
            source_lines.append(f"- {outcome.source_name}: {len(outcome.items)}{status_note}")
            if outcome.source_name == "Scholarly APIs":
                provider_items = Counter(
                    str(item.metadata.get("provider", "unknown"))
                    for item in outcome.items
                )
                provider_failures = Counter(
                    label.split(":", 1)[0] for label in outcome.failures
                )
                for provider in sorted(set(provider_items) | set(provider_failures)):
                    source_lines.append(
                        f"  - {provider}: {provider_items.get(provider, 0)} records, "
                        f"{provider_failures.get(provider, 0)} failed queries"
                    )
            elif outcome.failures:
                for label, error in list(outcome.failures.items())[:3]:
                    source_lines.append(f"  - {label}: {error[:180]}")
                if len(outcome.failures) > 3:
                    source_lines.append(f"  - ... and {len(outcome.failures) - 3} more source errors")
        profiles: dict[str, dict[str, float | int]] = {}
        for item in analyzed_items:
            processing = item.processing
            profile = (
                processing.classification.profile
                if processing and processing.classification else "unclassified"
            )
            settings = self.config.processing.profile_settings.get(profile)
            threshold = settings.threshold if settings else 0.0
            stats = profiles.setdefault(profile, {
                "threshold": threshold, "eligible": 0, "near": 0,
                "below": 0, "unscored": 0,
            })
            score = processing.analysis.score if processing and processing.analysis else None
            if score is None:
                stats["unscored"] += 1
            elif score >= threshold:
                stats["eligible"] += 1
            elif score >= max(0.0, threshold - 1.0):
                stats["near"] += 1
            else:
                stats["below"] += 1

        zh_profiles = [
            f"- {name}（门槛 {v['threshold']:g} 分）：达标 {v['eligible']}，临界区 {v['near']}，低于门槛超过 1 分 {v['below']}，未评分 {v['unscored']}"
            for name, v in sorted(profiles.items())
        ]
        en_profiles = [
            f"- {name} (threshold {v['threshold']:g}): passed {v['eligible']}, near-miss {v['near']}, below by more than 1 point {v['below']}, unscored {v['unscored']}"
            for name, v in sorted(profiles.items())
        ]

        success_rate = analyzed / len(analyzed_items) * 100 if analyzed_items else 0.0
        threshold_pass_rate = threshold_count / analyzed * 100 if analyzed else 0.0
        final_yield_rate = selected_count / merged * 100 if merged else 0.0
        near_total = sum(int(v["near"]) for v in profiles.values())
        scored_total = analyzed
        near_rate = near_total / scored_total * 100 if scored_total else 0.0
        if failed:
            zh_assessment = (
                f"AI 分析成功率 {success_rate:.1f}%。存在 {failed} 条未完成分析；"
                "这些内容不能视为低分淘汰，当前筛选结果存在分析覆盖偏差。应优先修复模型限流/回退，再评价阈值。"
            )
            en_assessment = (
                f"AI analysis success rate: {success_rate:.1f}%. {failed} items were not analyzed; "
                "they must not be treated as low-score rejections. Repair provider throttling/fallback before judging thresholds."
            )
        else:
            zh_assessment = f"AI 分析成功率 {success_rate:.1f}%，本轮分析覆盖完整。"
            en_assessment = f"AI analysis success rate: {success_rate:.1f}%; analysis coverage is complete."
        if near_rate >= 20:
            zh_assessment += f" 临界区内容占已评分内容 {near_rate:.1f}%，建议抽查这些条目的 AI 评分依据，确认门槛是否过严；本系统不会据此自动降低门槛。"
            en_assessment += f" Near-miss items account for {near_rate:.1f}% of scored items; spot-check their rationales before changing thresholds. No automatic threshold reduction is applied."
        else:
            zh_assessment += " 临界区比例未显示明显的门槛过严信号；仍建议定期抽样复核 AI 评分理由。"
            en_assessment += " The near-miss share does not indicate an obvious overly strict threshold; periodic rationale spot-checks are still recommended."

        rubric_zh = [
            "- 评分框架：汽车 AI 新闻按技术创新 3 分、汽车相关性 3 分、产业影响 2 分、证据可信度 2 分评价；汽车学术研究按方法创新 3 分、汽车控制相关性 3 分、验证严谨性 2 分、证据/可复现性 2 分评价。",
            "- 策略原则：不以期刊/会议名气直接加分；区分论文实际证明、作者主张和未验证信息；仿真/离线研究不因尚未上车而自动判低分。",
        ]
        rubric_en = [
            "- Scoring rubric: automotive AI news uses technical innovation (3), automotive relevance (3), industrial impact (2), and evidence credibility (2); academic research uses methodological novelty (3), automotive-control relevance (3), validation rigor (2), and evidence/reproducibility (2).",
            "- Policy: venue prestige alone earns no points; distinguish demonstrated results from author claims and unverified details; simulation/offline work is not automatically penalized for lacking vehicle deployment.",
        ]

        zh = [
            "## 本次运行数据与 AI 策略评估",
            f"- 数据流：采集 {total} 条 → 跨源去重 {cross_duplicates} 条 → 剩余 {merged} 条 → AI 分析成功 {analyzed} / 失败 {failed} → 达到评分门槛 {threshold_count} 条（成功分析中通过率 {threshold_pass_rate:.1f}%）→ 主题去重后 {topic_count} 条 → 最终入选 {selected_count} 条（占去重后总量 {final_yield_rate:.1f}%）。",
            f"- 筛选损耗：评分门槛未通过 {threshold_removed} 条；主题重复合并 {topic_removed} 条；补充上下文复分析后不再达标 {reanalysis_removed} 条；配额/数量上限筛除 {quota_removed} 条。",
            "- 来源采集量：",
            *source_lines,
            "- 各主题评分分布：",
            *(zh_profiles or ["- 无可用评分数据"]),
            *rubric_zh,
            f"- 策略合理性检查：{zh_assessment}",
            "- 评估边界：以上为流程统计和规则诊断，不等同于 AI 评分准确率；需结合入选样本、临界样本和低分样本人工抽检。",
        ]
        en = [
            "## Run Metrics & AI Selection Strategy Audit",
            f"- Funnel: {total} collected → {cross_duplicates} cross-source duplicates merged → {merged} unique → {analyzed} AI analyses succeeded / {failed} failed → {threshold_count} passed score thresholds ({threshold_pass_rate:.1f}% of successful analyses) → {topic_count} after topic deduplication → {selected_count} finally selected ({final_yield_rate:.1f}% of unique items).",
            f"- Selection losses: {threshold_removed} below score thresholds; {topic_removed} topic duplicates merged; {reanalysis_removed} no longer eligible after context re-analysis; {quota_removed} removed by quotas/caps.",
            "- Collection by source:",
            *source_lines,
            "- Score distribution by profile:",
            *(en_profiles or ["- No score data available"]),
            *rubric_en,
            f"- Strategy check: {en_assessment}",
            "- Scope: these are pipeline metrics and deterministic diagnostics, not a measurement of AI scoring accuracy. Human spot-checks should include selected, near-miss, and low-score items.",
        ]
        return {"zh": "\n".join(zh), "en": "\n".join(en)}

    def _print_score_distribution(self, items: List[ContentItem]) -> None:
        """Show per-profile score bands so recall losses are visible in run logs."""
        grouped: dict[str, dict[str, float | int]] = {}
        for item in items:
            processing = item.processing
            profile = (
                processing.classification.profile
                if processing and processing.classification
                else "unclassified"
            )
            settings = self.config.processing.profile_settings.get(profile)
            threshold = settings.threshold if settings else 0.0
            stats = grouped.setdefault(profile, {
                "threshold": threshold, "total": 0, "eligible": 0,
                "near": 0, "below": 0, "missing": 0,
            })
            stats["total"] += 1
            score = processing.analysis.score if processing and processing.analysis else None
            if score is None:
                stats["missing"] += 1
            elif score >= threshold:
                stats["eligible"] += 1
            elif score >= max(0.0, threshold - 1.0):
                stats["near"] += 1
            else:
                stats["below"] += 1

        for profile, stats in sorted(grouped.items()):
            self.console.print(
                f"      {self.icons['detail']} {profile}: "
                f"{stats['total']} analyzed; "
                f"{stats['eligible']} eligible (≥{stats['threshold']:g}); "
                f"{stats['near']} near-miss; {stats['below']} below; "
                f"{stats['missing']} unscored",
                markup=False,
            )
        if grouped:
            self.console.print("")

    def _print_selection(self, items: List[ContentItem]) -> None:
        counts = Counter(f"{item.source_type.value}/{sub_source_label(item)}" for item in items)
        for source, count in sorted(counts.items()):
            self.console.print(f"      {self.icons['detail']} {source}: {count}", markup=False)
        self.console.print("")

    def _determine_time_window(self, force_hours: Optional[int] = None) -> datetime:
        hours = force_hours if force_hours is not None else self.config.collection.time_window_hours
        return datetime.now(timezone.utc) - timedelta(hours=hours)

    async def fetch_all_sources(self, since: datetime) -> List[ContentItem]:
        """List-only API for integrations. Use collector.fetch() for diagnostics."""
        return (await self.collector.fetch(since)).items

    async def collect_for_digest(self, since: datetime) -> tuple[FetchReport, list[ContentItem]]:
        """Keep source diagnostics and pre-merge counts alongside the items to score."""
        report = await self.collector.fetch(since)
        total = report.total_fetched
        self.console.print(f"{self.icons['fetched']} Fetched {total} items from all sources\n")
        merged = self.merge_cross_source_duplicates(report.items)
        if len(merged) < total:
            self.console.print(
                f"{self.icons['merge']} Merged {total - len(merged)} cross-source duplicates "
                f"→ {len(merged)} unique items\n"
            )
        return report, merged

    def merge_cross_source_duplicates(self, items: List[ContentItem]) -> List[ContentItem]:
        """Merge same-URL items using the same content policy as topic dedup."""
        return deduplication.merge_cross_source_duplicates(items)

    async def merge_topic_duplicates(
        self,
        items: List[ContentItem],
        *,
        log: bool = True,
    ) -> List[ContentItem]:
        """Merge one profile's topic duplicates into their highest-scored items."""
        return await self.selector.merge_topic_duplicates(items, log=log)

    async def filter_items(
        self,
        items: List[ContentItem],
        *,
        threshold: Optional[float] = None,
        topic_dedup: bool = True,
        apply_balance: bool = True,
        log: bool = True,
    ) -> FilteringPipelineResult:
        """Filter existing scores without fetching discussions or re-analyzing."""
        return await self.selector.select(
            items, threshold=threshold, topic_dedup=topic_dedup,
            expand_discussions=False, apply_balance=apply_balance, log=log,
        )

    async def select_digest_items(
        self,
        items: List[ContentItem],
        *,
        threshold: Optional[float] = None,
        topic_dedup: bool = True,
        log: bool = True,
    ) -> FilteringPipelineResult:
        """Run the full selection stage shared by the CLI and MCP."""
        return await self.selector.select(
            items, threshold=threshold, topic_dedup=topic_dedup, log=log,
        )

    def passes_profile_filter(
        self,
        item: ContentItem,
        threshold: Optional[float] = None,
    ) -> bool:
        return self.selector.passes_profile_filter(item, threshold)

    def apply_balanced_digest(
        self,
        items: List[ContentItem],
        *,
        log: bool = True,
    ) -> BalancedDigestResult:
        """Apply category or profile quotas and the final item cap."""
        return self.selector.balance(items, log=log)

    async def enrich_items(self, items: List[ContentItem]) -> EnrichmentBatchResult:
        """Enrich items with background knowledge (2nd AI pass).

        For each item that passed the score threshold, call AI to generate
        background knowledge based on the item's actual content.

        Args:
            items: Important items to enrich (modified in-place)
        """
        if not items:
            return EnrichmentBatchResult()

        self.console.print(
            f"{self.icons['enrich']} Enriching with background knowledge..."
        )
        ai_client = self.ai_client
        enricher = ContentEnricher(
            ai_client,
            self.profiles,
            self.config.ai.languages,
            console=self.console,
            tools=ToolRegistry(self.storage.summaries_dir),
            concurrency=self.config.ai.enrichment_concurrency,
        )
        result = await enricher.enrich_batch(items)
        self.console.print(
            f"   Enriched {result.succeeded_count}/{len(items)} items"
        )
        if result.failed_count:
            self.console.print(
                f"   Skipped {result.failed_count} items after enrichment "
                f"failed: {', '.join(result.failed_ids)}",
                style="yellow", markup=False,
            )
        self.console.print("")
        return result

    async def analyze_items(self, items: List[ContentItem]) -> List[ContentItem]:
        """Analyze content items with AI.

        Args:
            items: Items to analyze

        Returns:
            List[ContentItem]: Analyzed items
        """
        self.console.print(f"{self.icons['ai']} Analyzing content with AI...")

        analyzed = await self.analyzer.analyze_batch(items)
        # Zero is a valid score; only missing scores indicate failed analysis.
        if items and not any(filtering.score_of(item) >= 0 for item in analyzed):
            raise RuntimeError(
                f"AI analysis failed for all {len(items)} items: no valid scores returned."
            )
        return analyzed
