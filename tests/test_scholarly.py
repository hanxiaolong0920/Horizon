from datetime import datetime, timezone

from src.models import SOURCE_REGISTRY, ScholarlyConfig, SourceType
from src.scrapers.scholarly import _abstract_from_inverted_index, _parse_date


def test_scholarly_source_is_registered_and_counted():
    config = ScholarlyConfig.model_validate({
        "enabled": True,
        "queries": [
            {
                "provider": "openalex",
                "query": "vehicle torque vectoring",
                "max_results": 20,
            }
        ],
    })
    assert SourceType.SCHOLARLY.value in SOURCE_REGISTRY
    assert SOURCE_REGISTRY[SourceType.SCHOLARLY.value].config_field == "scholarly"
    assert config.queries[0].profile == "automotive-research"


def test_scholarly_query_rejects_unknown_provider():
    try:
        ScholarlyConfig.model_validate({
            "queries": [{"provider": "unknown", "query": "vehicle control"}]
        })
    except Exception:
        return
    raise AssertionError("unknown scholarly provider should be rejected")


def test_parse_openalex_and_crossref_dates():
    assert _parse_date("2026-12-20").date().isoformat() == "2026-12-20"
    assert _parse_date([[2026, 11, 5]]).date().isoformat() == "2026-11-05"
    assert _parse_date(None, 2024).date().isoformat() == "2024-01-01"


def test_reconstruct_openalex_abstract():
    assert _abstract_from_inverted_index({
        "control": [2],
        "vehicle": [0],
        "torque": [1],
    }) == "vehicle torque control"



def test_semantic_scholar_retries_429_after_retry_after(monkeypatch):
    import asyncio
    import httpx
    from unittest.mock import AsyncMock

    from src.scrapers.scholarly import ScholarlyScraper

    requests = []

    def handler(request):
        requests.append(request)
        if len(requests) == 1:
            return httpx.Response(429, headers={"Retry-After": "7"})
        return httpx.Response(200, json={"data": [{"paperId": "p1"}]})

    sleep = AsyncMock()
    monkeypatch.setattr("src.scrapers.scholarly.asyncio.sleep", sleep)
    config = ScholarlyConfig.model_validate({
        "enabled": True,
        "queries": [{
            "provider": "semantic_scholar",
            "query": "vehicle dynamics reinforcement learning",
            "max_results": 5,
        }],
    })

    async def run():
        async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as client:
            scraper = ScholarlyScraper(config, client)
            return await scraper._semantic_scholar(
                config.queries[0], datetime(2026, 12, 1, tzinfo=timezone.utc)
            )

    records = asyncio.run(run())
    assert len(records) == 1
    assert len(requests) == 2
    sleep.assert_awaited_once_with(7.0)


def test_semantic_scholar_skips_retry_when_retry_after_exceeds_budget(monkeypatch):
    import asyncio
    import httpx
    import pytest
    from unittest.mock import AsyncMock

    from src.scrapers.scholarly import ScholarlyScraper

    requests = []

    def handler(request):
        requests.append(request)
        return httpx.Response(429, headers={"Retry-After": "120"})

    sleep = AsyncMock()
    monkeypatch.setattr("src.scrapers.scholarly.asyncio.sleep", sleep)
    config = ScholarlyConfig.model_validate({
        "enabled": True,
        "queries": [{
            "provider": "semantic_scholar",
            "query": "vehicle dynamics reinforcement learning",
            "max_results": 5,
        }],
    })

    async def run():
        async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as client:
            scraper = ScholarlyScraper(config, client)
            return await scraper._semantic_scholar(
                config.queries[0], datetime(2026, 12, 1, tzinfo=timezone.utc)
            )

    with pytest.raises(httpx.HTTPStatusError):
        asyncio.run(run())
    assert len(requests) == 1
    sleep.assert_not_awaited()


def test_academic_status_never_equates_journal_or_conference_record_with_verified_peer_review():
    from src.scrapers.scholarly import _academic_status

    assert _academic_status("crossref", "posted-content") == "preprint"
    assert _academic_status("crossref", "journal-article") == "journal_record_unverified"
    assert _academic_status("crossref", "proceedings-article") == "conference_record_unverified"
    assert _academic_status("crossref", "report") == "technical_report"
    assert _academic_status("openalex", "article", "repository") == "repository_record_unverified"
    assert _academic_status("semantic_scholar", ["Conference"]) == "conference_record_unverified"
    assert _academic_status("unknown", "unknown") == "unverified"



def test_scholarly_provider_stops_after_first_429_in_run(monkeypatch):
    import asyncio
    import httpx
    from unittest.mock import AsyncMock

    from src.scrapers.scholarly import ScholarlyScraper

    requests = []

    def handler(request):
        requests.append(request)
        return httpx.Response(429, headers={"Retry-After": "60"})

    sleep = AsyncMock()
    monkeypatch.setattr("src.scrapers.scholarly.asyncio.sleep", sleep)
    config = ScholarlyConfig.model_validate({
        "enabled": True,
        "queries": [
            {"provider": "openalex", "query": "vehicle torque vectoring", "max_results": 5},
            {"provider": "openalex", "query": "hybrid engine restart", "max_results": 5},
        ],
    })

    async def run():
        async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as client:
            return await ScholarlyScraper(config, client).fetch(
                datetime(2026, 12, 1, tzinfo=timezone.utc)
            )

    result = asyncio.run(run())
    assert len(requests) == 1
    assert len(result.failures) == 2
    assert all("429" in message for message in result.failures.values())
