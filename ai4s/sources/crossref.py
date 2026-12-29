"""Crossref journal coverage by online publication date and confirmed ISSN."""
from __future__ import annotations

from datetime import datetime, timedelta, timezone
from html import unescape
from typing import Any

from ..config import iso
from ..hotscore import _normalize_doi
from ..scoring import is_relevant
from .base import BaseAdapter, clean_text

# Filter on electronic publication, not indexing date or a future print issue.
# Repeated ISSNs in Crossref's works filter are ORed within each group.
JOURNALS = {
    "nature": ("Nature 医学与技术", ("1546-170X", "2398-6352", "2157-846X", "1546-1696")),
    "clinical": ("临床与数字医学", ("2589-7500", "2638-6100", "2666-6340", "2836-9386")),
    "informatics": ("医学信息学与影像", ("1532-0464", "1558-254X", "2168-2208", "1367-4811")),
}


class CrossrefAdapter(BaseAdapter):
    source_kind = "literature_index"
    homepage = "https://search.crossref.org/"
    interval_minutes = 120

    def __init__(self, group: str):
        name, self.issns = JOURNALS[group]
        self.source_id = f"crossref_{group}"
        self.source_name = f"Crossref · {name}"

    def collect(self, session, now: datetime) -> list[dict[str, Any]]:
        today = now.astimezone(timezone.utc).date()
        since = today - timedelta(days=14)
        filters = ["type:journal-article", f"from-online-pub-date:{since}",
                   f"until-online-pub-date:{today}", *("issn:" + i for i in self.issns)]
        params = {
            "filter": ",".join(filters), "sort": "published-online", "order": "desc", "rows": 100,
            "select": "DOI,title,abstract,container-title,author,published-online,relation,ISSN,update-to",
        }
        data = self.get_json(session, "https://api.crossref.org/works", params=params, timeout=(8, 20))
        if data.get("status") != "ok" or not isinstance(data.get("message", {}).get("items"), list):
            raise ValueError("Crossref 未返回有效文献列表")
        rows = []
        for raw in data["message"]["items"]:
            title = clean_text(unescape((raw.get("title") or [""])[0]))
            journal = clean_text((raw.get("container-title") or [""])[0])
            doi = _normalize_doi(raw.get("DOI"))
            abstract = clean_text(unescape(raw.get("abstract") or ""))
            if not title or not journal or not doi.startswith("10.") or not is_relevant(f"{title} {abstract}"):
                continue
            if raw.get("update-to") or not set(raw.get("ISSN") or []) & set(self.issns):
                continue
            try:
                year, month, day = raw["published-online"]["date-parts"][0]
                published = datetime(year, month, day, tzinfo=timezone.utc)
            except (KeyError, IndexError, TypeError, ValueError):
                continue
            if not since <= published.date() <= today:
                continue
            authors = [clean_text(f"{a.get('given', '')} {a.get('family', '')}") or clean_text(a.get("name"))
                       for a in (raw.get("author") or [])[:24]]
            preprints = [_normalize_doi(link.get("id")) for link in
                         (raw.get("relation") or {}).get("has-preprint", []) if link.get("id-type") == "doi"]
            rows.append({
                "source": self.source_id, "source_name": self.source_name, "source_kind": self.source_kind,
                "external_id": doi, "doi": doi, "item_type": "paper", "title": title, "abstract": abstract,
                "url": f"https://doi.org/{doi}", "venue": journal, "published_at": iso(published),
                "authors": [a for a in authors if a], "meta": {"journal": journal, "issn": raw.get("ISSN"),
                "publication_types": ["Journal Article"], "preprint_dois": preprints},
            })
        return rows
