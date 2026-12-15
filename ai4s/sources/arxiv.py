from __future__ import annotations

import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from typing import Any

from ..config import iso
from ..scoring import ai_hits, has_ai, is_medical
from .base import BaseAdapter, clean_multiline, clean_text

API = "https://export.arxiv.org/api/query"
NS = {"a": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}
QUERY = (
    "(cat:cs.CL OR cat:cs.AI OR cat:cs.LG OR cat:stat.ML OR cat:q-bio.BM OR cat:q-bio.GN OR cat:q-bio.QM) "
    'AND (all:medical OR all:medicine OR all:clinical OR all:patient OR all:health OR all:protein OR '
    "all:genomic OR all:gene OR all:cell OR all:drug OR all:histopathology OR all:radiology OR all:ECG)"
)


class ArxivAdapter(BaseAdapter):
    source_id = "arxiv"
    source_name = "arXiv 预印本"
    source_kind = "preprint_server"
    homepage = "https://arxiv.org/"
    item_type = "preprint"

    def collect(self, session, now: datetime) -> list[dict[str, Any]]:
        params = {"search_query": QUERY, "start": 0, "max_results": 45, "sortBy": "submittedDate", "sortOrder": "descending"}
        xml = self.get_text(session, API, params=params, timeout=(10, 40))
        root = ET.fromstring(xml)
        found: list[tuple[int, str, dict[str, Any]]] = []
        for entry in root.findall("a:entry", NS):
            raw_id = clean_text(entry.findtext("a:id", default="", namespaces=NS))
            title = clean_text(entry.findtext("a:title", default="", namespaces=NS))
            abstract = clean_multiline(entry.findtext("a:summary", default="", namespaces=NS))
            if not raw_id or not title:
                continue
            text = f"{title}\n{abstract}"
            if not (has_ai(text) and is_medical(text)):
                continue
            published_raw = entry.findtext("a:published", default="", namespaces=NS)
            try:
                published = datetime.fromisoformat(published_raw.replace("Z", "+00:00")).astimezone(timezone.utc)
            except ValueError:
                continue
            arxiv_id = raw_id.rstrip("/").split("/")[-1]
            authors = [clean_text(a.findtext("a:name", default="", namespaces=NS)) for a in entry.findall("a:author", NS)]
            cats = [c.attrib.get("term", "") for c in entry.findall("a:category", NS) if c.attrib.get("term")]
            doi = clean_text(entry.findtext("arxiv:doi", default="", namespaces=NS)).lower() or None
            journal_ref = clean_text(entry.findtext("arxiv:journal_ref", default="", namespaces=NS))
            url = raw_id.replace("http://", "https://")
            item = {
                "source": self.source_id, "source_name": self.source_name, "source_kind": self.source_kind,
                "external_id": arxiv_id, "item_type": "preprint", "title": title, "abstract": abstract,
                "authors": authors[:20], "venue": "arXiv", "published_at": iso(published), "url": url,
                "doi": doi, "arxiv_id": arxiv_id,
                "meta": {"categories": cats, "primary_category": cats[0] if cats else "", "journal_ref": journal_ref},
            }
            score = ai_hits(text) * 5 + (4 if any(c.startswith("q-bio") for c in cats) else 0)
            found.append((score, iso(published) or "", item))
        # Keep a useful but bounded number of preprints; a broad arXiv dump
        # would drown the peer-reviewed literature.
        found.sort(key=lambda x: (x[1], x[0]), reverse=True)
        return [x[2] for x in found[:16]]
