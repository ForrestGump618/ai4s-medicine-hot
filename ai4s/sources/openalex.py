from __future__ import annotations

from datetime import datetime, timedelta, timezone
from typing import Any

from ..config import iso
from ..scoring import has_ai, is_medical
from .base import BaseAdapter, clean_multiline, clean_text

API = "https://api.openalex.org/works"
QUERIES = [
    "artificial intelligence medicine clinical",
    "machine learning healthcare diagnosis treatment",
]


def reconstruct_abstract(inverted: dict[str, list[int]] | None) -> str:
    if not inverted or not isinstance(inverted, dict):
        return ""
    positions: list[tuple[int, str]] = []
    for word, places in inverted.items():
        if not isinstance(places, list):
            continue
        for pos in places:
            if isinstance(pos, int):
                positions.append((pos, word))
    if not positions:
        return ""
    positions.sort(key=lambda x: x[0])
    return " ".join(word for _, word in positions[:900])


class OpenAlexAdapter(BaseAdapter):
    source_id = "openalex"
    source_name = "OpenAlex 学术索引"
    source_kind = "literature_index"
    homepage = "https://openalex.org/"
    item_type = "paper"

    def collect(self, session, now: datetime) -> list[dict[str, Any]]:
        today = now.astimezone(timezone.utc).date()
        start = today - timedelta(days=45)
        found: dict[str, dict[str, Any]] = {}
        for query in QUERIES:
            params = {
                "search": query,
                "filter": f"from_publication_date:{start.isoformat()},to_publication_date:{today.isoformat()},type:article",
                "per-page": 30, "sort": "relevance_score:desc",
                "select": "id,doi,title,display_name,publication_date,primary_location,authorships,abstract_inverted_index",
            }
            data = self.get_json(session, API, params=params, timeout=(10, 35))
            for raw in data.get("results") or []:
                title = clean_text(raw.get("title") or raw.get("display_name"))
                if not title:
                    continue
                abstract = clean_multiline(reconstruct_abstract(raw.get("abstract_inverted_index")))
                text = f"{title}\n{abstract}"
                if not (has_ai(text) and is_medical(text)):
                    continue
                date_raw = str(raw.get("publication_date") or "")[:10]
                try:
                    published = datetime.strptime(date_raw, "%Y-%m-%d").replace(tzinfo=timezone.utc)
                except ValueError:
                    continue
                if published > now + timedelta(days=2):
                    continue
                doi_raw = str(raw.get("doi") or "").strip()
                doi = doi_raw.removeprefix("https://doi.org/").removeprefix("http://doi.org/").lower() or None
                loc = raw.get("primary_location") or {}
                source_info = loc.get("source") or {}
                venue = clean_text(source_info.get("display_name")) or "OpenAlex"
                authors = [clean_text((a.get("author") or {}).get("display_name")) for a in raw.get("authorships") or []]
                authors = [a for a in authors if a]
                oa_id = str(raw.get("id") or "").rsplit("/", 1)[-1]
                url = loc.get("landing_page_url") or (f"https://doi.org/{doi}" if doi else f"https://openalex.org/{oa_id}")
                external_id = oa_id or doi or title.lower()
                if external_id in found:
                    continue
                found[external_id] = {
                    "source": self.source_id, "source_name": self.source_name, "source_kind": self.source_kind,
                    "external_id": external_id, "item_type": "paper", "title": title, "abstract": abstract,
                    "authors": authors[:24], "venue": venue, "published_at": iso(published), "url": str(url),
                    "doi": doi, "meta": {"journal": venue, "publication_types": ["Journal Article"], "openalex_id": oa_id},
                }
        # Keep a bounded, relevant slice sorted by recency.
        out = sorted(found.values(), key=lambda i: i.get("published_at") or "", reverse=True)
        return out[:36]
