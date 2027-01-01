---
layout: default
title: "Horizon Summary: 2027-01-01 (EN)"
date: 2027-01-01
lang: en
---

{% raw %}
> Analyzed 554 items, but none met the importance threshold.

No significant developments today. This might indicate:
- A quiet day in your tracked sources
- The AI score threshold is too high
- Your information sources need expansion

Consider:
1. Lowering the configured profile threshold
2. Adding more diverse information sources
3. Checking if the AI model is working correctly


## Run Metrics & AI Selection Strategy Audit
- Funnel: 554 collected → 36 cross-source duplicates merged → 518 unique → 15 AI analyses succeeded / 503 failed → 8 passed score thresholds (53.3% of successful analyses) → 8 after topic deduplication → 8 finally selected (1.5% of unique items).
- Selection losses: 7 below score thresholds; 0 topic duplicates merged; 0 no longer eligible after context re-analysis; 0 removed by quotas/caps.
- Collection by source:
- GitHub: 11
- Hacker News: 10
- RSS Feeds: 291
- Reddit: 0（异常：failure）
  - r/MachineLearning: RedditBlockedError: Anonymous Reddit access failed (HTML: HTTP 403; JSON: HTTP 403; RSS: HTTP 404). Check whether the subreddit is public.
  - r/LocalLLaMA: RedditBlockedError: Anonymous Reddit access failed (HTML: HTTP 403; JSON: HTTP 403; RSS: HTTP 429). Check whether the subreddit is public.
- Telegram: 19
- Scholarly APIs: 223（异常：partial_failure）
  - crossref: 160 records, 0 failed queries
  - openalex: 63 records, 3 failed queries
  - semantic_scholar: 0 records, 4 failed queries
- Score distribution by profile:
- tech-news (threshold 7): passed 8, near-miss 1, below by more than 1 point 6, unscored 3
- unclassified (threshold 0): passed 0, near-miss 0, below by more than 1 point 0, unscored 500
- Scoring rubric: automotive AI news uses technical innovation (3), automotive relevance (3), industrial impact (2), and evidence credibility (2); academic research uses methodological novelty (3), automotive-control relevance (3), validation rigor (2), and evidence/reproducibility (2).
- Policy: venue prestige alone earns no points; distinguish demonstrated results from author claims and unverified details; simulation/offline work is not automatically penalized for lacking vehicle deployment.
- Strategy check: AI analysis success rate: 2.9%. 503 items were not analyzed; they must not be treated as low-score rejections. Repair provider throttling/fallback before judging thresholds. The near-miss share does not indicate an obvious overly strict threshold; periodic rationale spot-checks are still recommended.
- Scope: these are pipeline metrics and deterministic diagnostics, not a measurement of AI scoring accuracy. Human spot-checks should include selected, near-miss, and low-score items.
{% endraw %}
