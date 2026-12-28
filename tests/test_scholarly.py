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
