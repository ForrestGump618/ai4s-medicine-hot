from __future__ import annotations

from datetime import datetime, timedelta, timezone
from typing import Any

from ..config import iso
from ..scoring import has_ai, is_medical
from .base import BaseAdapter, clean_multiline, clean_text

API = "https://api.openalex.org/works"
# Focused queries favour high-signal AI4Science areas over generic AI-medicine
# reviews. Each query is independent: one rate-limited response does not drop
# the rest.
QUERIES = [
    ("virtual cell single-cell perturbation foundation model perturb-seq", 14),
    ("generative protein design drug discovery molecular", 12),
    ("AI scientist autonomous laboratory biomedical agent", 14),
    ("digital pathology foundation model medical imaging", 12),
    ("liquid biopsy cell-free dna methylation early detection", 10),
    ("digital twin electronic health record longitudinal precision medicine", 10),
    ("clinical decision support machine learning electronic health record", 10),
    ("wearable artificial intelligence digital health monitoring", 10),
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
        for query, limit in QUERIES:
            params = {
                "search": query,
                "filter": f"from_publication_date:{start.isoformat()},to_publication_date:{today.isoformat()},type:article",
                "per-page": limit, "sort": "relevance_score:desc",
                "select": "id,doi,title,display_name,publication_date,primary_location,authorships,abstract_inverted_index",
            }
            try:
                data = self.get_json(session, API, params=params, timeout=(8, 22))
            except Exception:
                continue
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
                venue_low = venue.lower()
                source_type = str(source_info.get("type") or "").lower()
                landing = str(loc.get("landing_page_url") or "")
                if any(h in venue_low or h in landing.lower() for h in ("zenodo", "figshare", "dryad", "osf.io", "dataverse", "mendeley data")):
                    continue
                item_type = "paper"
                if source_type == "repository" or any(h in venue_low for h in ("arxiv", "medrxiv", "biorxiv", "research square", "ssrn", "preprints.org", "techrxiv", "chemrxiv")):
                    if any(h in venue_low for h in ("arxiv", "medrxiv", "biorxiv", "research square", "ssrn", "preprints.org", "techrxiv", "chemrxiv")):
                        item_type = "preprint"
                    else:
                        continue
                elif source_type not in ("journal", "conference", "book series", "ebook platform", ""):
                    continue
                authors = [clean_text((a.get("author") or {}).get("display_name")) for a in raw.get("authorships") or []]
                authors = [a for a in authors if a]
                oa_id = str(raw.get("id") or "").rsplit("/", 1)[-1]
                url = loc.get("landing_page_url") or (f"https://doi.org/{doi}" if doi else f"https://openalex.org/{oa_id}")
                external_id = oa_id or doi or title.lower()
                if external_id in found:
                    continue
                found[external_id] = {
                    "source": self.source_id, "source_name": self.source_name, "source_kind": self.source_kind,
                    "external_id": external_id, "item_type": item_type, "title": title, "abstract": abstract,
                    "authors": authors[:24], "venue": venue, "published_at": iso(published), "url": str(url),
                    "doi": doi, "meta": {"journal": venue, "publication_types": (["Journal Article"] if item_type == "paper" else []), "openalex_id": oa_id, "openalex_source_type": source_type},
                }
        # Keep a bounded, relevant slice sorted by recency.
        out = sorted(found.values(), key=lambda i: i.get("published_at") or "", reverse=True)
        return out[:50]
