from __future__ import annotations

from datetime import datetime, timedelta, timezone
from typing import Any

from ..config import iso
from ..scoring import ai_hits, has_ai, is_medical
from .base import BaseAdapter, clean_multiline, clean_text


class PreprintAdapter(BaseAdapter):
    source_kind = "preprint_server"

    def __init__(self, server: str):
        self.server = server
        self.source_id = server
        self.homepage = f"https://www.{server}.org/"
        self.item_type = "preprint"
        self.source_name = f"{server} 预印本"

    def collect(self, session, now: datetime) -> list[dict[str, Any]]:
        end = now.astimezone(timezone.utc).date() - timedelta(days=0)
        start = end - timedelta(days=3)
        url = f"https://api.biorxiv.org/details/{self.server}/{start.isoformat()}/{end.isoformat()}/0"
        data = self.get_json(session, url, timeout=(10, 45))
        found: list[tuple[int, str, dict[str, Any]]] = []
        for raw in data.get("collection") or []:
            title = clean_text(raw.get("title"))
            abstract = clean_multiline(raw.get("abstract"))
            doi = clean_text(raw.get("doi")).lower()
            if not title or not doi:
                continue
            text = f"{title}\n{abstract}"
            if not (has_ai(text) and is_medical(text)):
                continue
            date_raw = clean_text(raw.get("date") or raw.get("published") or "")
            published_at = None
            if date_raw and date_raw.upper() != "NA":
                try:
                    dt = datetime.strptime(date_raw[:10], "%Y-%m-%d").replace(tzinfo=timezone.utc)
                    published_at = iso(dt)
                    # A revision's date is the date of this version. Keep only
                    # versions dated within a few days of now.
                    if abs((now - dt).total_seconds()) > 5 * 86400:
                        continue
                except ValueError:
                    published_at = None
            if not published_at:
                continue
            authors = [clean_text(x) for x in str(raw.get("authors") or "").split(";") if clean_text(x)]
            version = raw.get("version") or 1
            score = ai_hits(text) * 5 + len(title.split())
            item = {
                "source": self.source_id, "source_name": self.source_name, "source_kind": self.source_kind,
                "external_id": doi, "item_type": "preprint", "title": title, "abstract": abstract,
                "authors": authors[:24], "venue": "medRxiv" if self.server == "medrxiv" else "bioRxiv",
                "published_at": published_at, "url": f"https://doi.org/{doi}",
                "doi": doi,
                "meta": {
                    "category": raw.get("category"), "version": version,
                    "corresponding_author": raw.get("author_corresponding"),
                    "corresponding_institution": raw.get("author_corresponding_institution"),
                    "license": raw.get("license"), "record_type": raw.get("type"), "server": raw.get("server"),
                },
            }
            found.append((score, date_raw, item))
        found.sort(key=lambda x: (x[1], x[0]), reverse=True)
        return [x[2] for x in found[:24]]
