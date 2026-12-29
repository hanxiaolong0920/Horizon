"""Scholarly metadata API scraper for OpenAlex, Crossref, and Semantic Scholar."""

import asyncio
import logging
import os
import re
from datetime import date, datetime, timezone
from email.utils import parsedate_to_datetime
from typing import Any

import httpx

from ..common.retry import retry_delay_within_budget
from .base import BaseScraper, FetchResult
from ..models import ContentItem, SourceType, ScholarlyConfig, ScholarlyQueryConfig

logger = logging.getLogger(__name__)
USER_AGENT = "Horizon/2.0 (automotive research discovery)"


def _parse_date(value: Any, year: Any = None) -> datetime | None:
    """Parse common scholarly publication-date representations."""
    if isinstance(value, str) and value:
        try:
            parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
            return parsed.replace(tzinfo=timezone.utc) if parsed.tzinfo is None else parsed.astimezone(timezone.utc)
        except ValueError:
            try:
                parsed = parsedate_to_datetime(value)
                return parsed.replace(tzinfo=timezone.utc) if parsed.tzinfo is None else parsed.astimezone(timezone.utc)
            except (TypeError, ValueError):
                pass
    if isinstance(value, list) and value and isinstance(value[0], list):
        parts = value[0]
        try:
            return datetime(int(parts[0]), int(parts[1] if len(parts) > 1 else 1), int(parts[2] if len(parts) > 2 else 1), tzinfo=timezone.utc)
        except (TypeError, ValueError):
            pass
    if isinstance(year, int) and 1900 <= year <= 2200:
        return datetime(year, 1, 1, tzinfo=timezone.utc)
    return None


def _abstract_from_inverted_index(index: Any) -> str:
    if not isinstance(index, dict):
        return ""
    words: dict[int, str] = {}
    for word, positions in index.items():
        if isinstance(positions, list):
            for position in positions:
                if isinstance(position, int):
                    words[position] = word
    return " ".join(words[key] for key in sorted(words))


def _clean_abstract(value: Any) -> str:
    if not isinstance(value, str):
        return ""
    return re.sub(r"<[^>]+>", " ", value).replace("\\n", " ").strip()


def _academic_status(provider: str, paper_type: Any, source_type: Any = None) -> str:
    """Classify bibliographic records conservatively; record type does not prove peer review."""
    values = paper_type if isinstance(paper_type, list) else [paper_type]
    kinds = {str(value).strip().casefold().replace("_", "-") for value in values if value}
    source = str(source_type or "").strip().casefold()
    if "posted-content" in kinds or "preprint" in kinds:
        return "preprint"
    if provider == "crossref":
        if "journal-article" in kinds:
            return "journal_record_unverified"
        if "proceedings-article" in kinds or "proceedings" in kinds:
            return "conference_record_unverified"
        if "report" in kinds:
            return "technical_report"
    if provider == "openalex":
        if source == "journal":
            return "journal_record_unverified"
        if source == "conference":
            return "conference_record_unverified"
        if source == "repository":
            return "repository_record_unverified"
    if provider == "semantic_scholar":
        if "journalarticle" in kinds:
            return "journal_record_unverified"
        if "conference" in kinds or "conferencepaper" in kinds:
            return "conference_record_unverified"
    return "unverified"


class ScholarlyScraper(BaseScraper):
    """Search scholarly metadata APIs and normalize records into ContentItems."""

    def __init__(self, config: ScholarlyConfig, http_client: httpx.AsyncClient):
        super().__init__({"source": config}, http_client)
        self.config = config

    async def fetch(self, since: datetime) -> FetchResult:
        result = FetchResult()
        queries = [q for q in self.config.queries if q.enabled and q.query.strip()]
        rate_limited_providers: set[str] = set()
        for query in queries:
            label = f"{query.provider}:{query.query[:70]}"
            if query.provider in rate_limited_providers:
                result.fail(label, RuntimeError(
                    f"{query.provider} skipped after HTTP 429 rate limiting earlier in this run"
                ))
                continue
            try:
                items = await self._fetch_query(query, since)
            except httpx.HTTPStatusError as exc:
                result.fail(label, exc)
                if exc.response.status_code == 429:
                    rate_limited_providers.add(query.provider)
                    logger.warning(
                        "Scholarly provider %s returned HTTP 429; skipping its remaining queries for this run",
                        query.provider,
                    )
            except Exception as exc:
                result.fail(label, exc)
            else:
                result.items.extend(items)
                result.successful += 1
            # Keep requests gentle, especially for public endpoints.
            await asyncio.sleep(3.0 if query.provider == "semantic_scholar" else 0.2)
        return result

    async def _fetch_query(self, query: ScholarlyQueryConfig, since: datetime) -> list[ContentItem]:
        if query.provider == "openalex":
            records = await self._openalex(query, since)
        elif query.provider == "crossref":
            records = await self._crossref(query, since)
        else:
            records = await self._semantic_scholar(query, since)
        items = []
        for record in records:
            item = self._normalize(query, record, since)
            if item:
                items.append(item)
        return items

    async def _openalex(self, query: ScholarlyQueryConfig, since: datetime) -> list[dict]:
        response = await self.client.get(
            "https://api.openalex.org/works",
            params={
                "search": query.query,
                "filter": f"from_publication_date:{since.date().isoformat()}",
                "sort": "publication_date:desc",
                "per_page": query.max_results,
                "select": "id,doi,title,publication_date,authorships,primary_location,type,abstract_inverted_index,ids",
            },
            headers={"User-Agent": USER_AGENT},
        )
        response.raise_for_status()
        payload = response.json()
        return payload.get("results", [])

    async def _crossref(self, query: ScholarlyQueryConfig, since: datetime) -> list[dict]:
        params = {
            "query": query.query,
            "filter": f"from-pub-date:{since.date().isoformat()}",
            "rows": query.max_results,
            "select": "DOI,title,author,published,container-title,type,URL,abstract",
        }
        headers = {"User-Agent": USER_AGENT}
        if self.config.crossref_mailto:
            headers["User-Agent"] += f" (mailto:{self.config.crossref_mailto})"
        response = await self.client.get(
            "https://api.crossref.org/works",
            params=params,
            headers=headers,
        )
        response.raise_for_status()
        return response.json().get("message", {}).get("items", [])

    async def _semantic_scholar(self, query: ScholarlyQueryConfig, since: datetime) -> list[dict]:
        headers = {"User-Agent": USER_AGENT}
        api_key = os.environ.get(self.config.semantic_scholar_api_key_env, "").strip()
        if api_key:
            headers["x-api-key"] = api_key
        url = "https://api.semanticscholar.org/graph/v1/paper/search"
        params = {
            "query": query.query,
            "limit": query.max_results,
            "fields": "title,abstract,year,publicationDate,authors,venue,url,externalIds,publicationTypes,openAccessPdf",
            "publicationDateOrYear": f"{since.date().isoformat()}:",
        }
        # Semantic Scholar applies strict limits to its public API. Respect
        # Retry-After and use a small bounded retry budget rather than
        # immediately repeating requests and amplifying HTTP 429 responses.
        for attempt in range(3):
            response = await self.client.get(url, params=params, headers=headers)
            if response.status_code != 429 or attempt == 2:
                response.raise_for_status()
                return response.json().get("data", [])
            delay = retry_delay_within_budget(
                response.headers.get("Retry-After"), budget=30
            )
            if delay is None:
                logger.warning(
                    "Semantic Scholar rate limited query; Retry-After exceeds "
                    "30-second budget, skipping retry"
                )
                response.raise_for_status()
            logger.warning(
                "Semantic Scholar HTTP 429; retrying in %.1f seconds "
                "(attempt %d/3)",
                delay, attempt + 1,
            )
            await asyncio.sleep(delay)
        return []

    def _normalize(
        self, query: ScholarlyQueryConfig, record: dict, since: datetime
    ) -> ContentItem | None:
        provider = query.provider
        if provider == "openalex":
            native_id = str(record.get("id") or "")
            doi = record.get("doi")
            published = _parse_date(record.get("publication_date"))
            title = record.get("title") or ""
            abstract = _abstract_from_inverted_index(record.get("abstract_inverted_index"))
            authors = [
                a.get("author", {}).get("display_name", "")
                for a in record.get("authorships", [])
                if a.get("author")
            ]
            location = record.get("primary_location") or {}
            source = location.get("source") or {}
            venue = source.get("display_name")
            paper_type = record.get("type")
            url = doi or native_id
        elif provider == "crossref":
            native_id = str(record.get("DOI") or "")
            doi = f"https://doi.org/{native_id}" if native_id else None
            published = _parse_date(
                (record.get("published") or record.get("published-print") or record.get("published-online") or {}).get("date-parts")
            )
            title = (record.get("title") or [""])[0]
            abstract = _clean_abstract(record.get("abstract"))
            authors = [
                " ".join(filter(None, [a.get("given"), a.get("family")]))
                for a in record.get("author", [])
            ]
            venue = (record.get("container-title") or [None])[0]
            paper_type = record.get("type")
            url = record.get("URL") or doi
        else:
            native_id = str(record.get("paperId") or "")
            doi_value = (record.get("externalIds") or {}).get("DOI")
            doi = f"https://doi.org/{doi_value}" if doi_value else None
            published = _parse_date(record.get("publicationDate"), record.get("year"))
            title = record.get("title") or ""
            abstract = _clean_abstract(record.get("abstract"))
            authors = [a.get("name", "") for a in record.get("authors", [])]
            venue = record.get("venue")
            paper_type = record.get("publicationTypes")
            url = record.get("url") or doi or (f"https://www.semanticscholar.org/paper/{native_id}" if native_id else None)

        if not title.strip() or not published or published < since or not url or not native_id:
            return None
        authors = [name for name in authors if name]
        primary_source_type = (record.get("primary_location") or {}).get("source", {}).get("type") if provider == "openalex" else None
        academic_status = _academic_status(provider, paper_type, primary_source_type)
        metadata = {
            "provider": provider,
            "scholarly_record": True,
            "doi": doi,
            "venue": venue,
            "publication_type": paper_type,
            "academic_status": academic_status,
            "authors": authors[:12],
            "category": query.category,
            "abstract_available": bool(abstract),
        }
        return ContentItem(
            id=self._generate_id("scholarly", provider, native_id),
            source_type=SourceType.SCHOLARLY,
            title=title.strip(),
            url=url,
            content=abstract or None,
            author=", ".join(authors[:5]) or provider,
            published_at=published,
            profile=query.profile,
            metadata=metadata,
        )
