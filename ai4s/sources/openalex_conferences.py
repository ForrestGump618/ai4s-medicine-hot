"""High-level conference proceedings for biomedical AI, via OpenAlex."""
from __future__ import annotations

from datetime import datetime, timedelta, timezone
from typing import Any

from ..config import iso
from ..scoring import has_ai, is_medical
from ..venue_registry import is_high_level_conference
from .base import BaseAdapter, clean_multiline, clean_text
from .openalex import reconstruct_abstract

API = "https://api.openalex.org/works"
QUERIES = [
    "medical imaging foundation model",
    "digital pathology deep learning",
    "protein design generative model",
    "single-cell perturbation prediction",
    "biomedical large language model",
    "medical image segmentation",
]


class OpenAlexConferencesAdapter(BaseAdapter):
    source_id = "openalex_conferences"
    source_name = "高水平会议论文（OpenAlex）"
    source_kind = "conference_index"
    homepage = "https://openalex.org/"
    item_type = "paper"

    def collect(self, session, now: datetime) -> list[dict[str, Any]]:
        today = now.astimezone(timezone.utc).date()
        start = today - timedelta(days=90)
        found: dict[str, dict[str, Any]] = {}
        for query in QUERIES:
            params = {
                "search": query,
                "filter": f"from_publication_date:{start.isoformat()},to_publication_date:{today.isoformat()},primary_location.source.type:conference",
                "per-page": 12, "sort": "relevance_score:desc",
                "select": "id,doi,title,display_name,publication_date,primary_location,authorships,abstract_inverted_index",
            }
            try:
                data = self.get_json(session, API, params=params, timeout=(8, 24))
            except Exception:
                continue
            for raw in data.get("results") or []:
                title = clean_text(raw.get("title") or raw.get("display_name"))
                if not title:
                    continue
                loc = raw.get("primary_location") or {}
                source_info = loc.get("source") or {}
                venue = clean_text(source_info.get("display_name")) or ""
                if not is_high_level_conference(venue):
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
                doi = str(raw.get("doi") or "").removeprefix("https://doi.org/").removeprefix("http://doi.org/").lower() or None
                authors = [clean_text((a.get("author") or {}).get("display_name")) for a in raw.get("authorships") or []]
                oa_id = str(raw.get("id") or "").rsplit("/", 1)[-1]
                external_id = f"conf:{oa_id or doi or title.lower()}"
                if external_id in found:
                    continue
                url = loc.get("landing_page_url") or (f"https://doi.org/{doi}" if doi else f"https://openalex.org/{oa_id}")
                found[external_id] = {
                    "source": self.source_id, "source_name": self.source_name, "source_kind": self.source_kind,
                    "external_id": external_id, "item_type": "paper", "title": title, "abstract": abstract,
                    "authors": [a for a in authors if a][:24], "venue": venue, "published_at": iso(published),
                    "url": str(url), "doi": doi,
                    "meta": {"journal": venue, "venue": venue, "publication_types": ["Conference Paper"], "openalex_source_type": "conference", "openalex_id": oa_id},
                }
        return sorted(found.values(), key=lambda x: x.get("published_at") or "", reverse=True)[:28]
