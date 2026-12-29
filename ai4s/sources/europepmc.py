from __future__ import annotations

from datetime import datetime, timedelta, timezone
from typing import Any

from ..config import iso
from ..scoring import has_ai, is_medical
from .base import BaseAdapter, clean_multiline, clean_text

API = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
QUERY = (
    '( "artificial intelligence" OR "machine learning" OR "deep learning" OR "large language model" OR '
    '"foundation model" OR AlphaFold OR radiomics OR "digital twin" ) AND '
    '( medicine OR clinical OR patients OR diagnosis OR therapy OR disease OR cancer OR genomics OR protein )'
)


class EuropePMCAdapter(BaseAdapter):
    source_id = "europepmc"
    source_name = "Europe PMC 文献索引"
    source_kind = "literature_index"
    homepage = "https://europepmc.org/"
    item_type = "paper"

    def collect(self, session, now: datetime) -> list[dict[str, Any]]:
        today = now.astimezone(timezone.utc).date()
        start = today - timedelta(days=28)
        query = f"{QUERY} AND FIRST_PDATE:[{start.isoformat()} TO {today.isoformat()}]"
        params = {"query": query, "format": "json", "pageSize": 35, "sort": "P_PDATE_D desc", "resultType": "core"}
        # make_session handles transport/HTTP retries once for all adapters.
        data = self.get_json(session, API, params=params, timeout=(8, 25))
        return self.records(data, now)[:32]

    def records(self, data: dict[str, Any], now: datetime) -> list[dict[str, Any]]:
        if not isinstance(data.get("hitCount"), int) or not isinstance((data.get("resultList") or {}).get("result"), list):
            raise ValueError("Europe PMC 文献响应格式异常")
        out: list[dict[str, Any]] = []
        for raw in (data.get("resultList") or {}).get("result") or []:
            title = clean_text(raw.get("title")).rstrip(".")
            abstract = clean_multiline(clean_text(raw.get("abstractText")))
            if not title:
                continue
            text = f"{title}\n{abstract}"
            if not (has_ai(text) and is_medical(text)):
                continue
            date_raw = raw.get("firstPublicationDate") or raw.get("electronicPublicationDate") or raw.get("firstIndexDate")
            try:
                published = datetime.strptime(str(date_raw)[:10], "%Y-%m-%d").replace(tzinfo=timezone.utc)
            except ValueError:
                continue
            if published > now + timedelta(days=2) or published < now - timedelta(days=60):
                continue
            source = clean_text(raw.get("source") or "MED")
            pmid = clean_text(raw.get("pmid")) or None
            pmcid = clean_text(raw.get("pmcid")) or None
            epmc_id = clean_text(raw.get("id"))
            doi = clean_text(raw.get("doi")).lower() or None
            pubtypes_raw = ((raw.get("pubTypeList") or {}).get("pubType") or [])
            pubtypes = [clean_text(p.get("name") if isinstance(p, dict) else p) for p in pubtypes_raw]
            pubtypes = [p for p in pubtypes if p]
            is_preprint = source.upper() == "PPR" or any("preprint" in p.lower() for p in pubtypes)
            journal_info = (raw.get("journalInfo") or {}).get("journal") or {}
            journal = journal_info.get("title") or (raw.get("bookOrReportDetails") or {}).get("publisher") or ""
            journal = clean_text(journal)
            authors = [clean_text(a.strip().rstrip(".")) for a in str(raw.get("authorString") or "").split(",") if clean_text(a)]
            if source.upper() == "PPR":
                url = f"https://europepmc.org/article/PPR/{epmc_id}"
                venue = journal or "Europe PMC 预印本"
            elif pmid:
                url = f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/"
                venue = journal or "Europe PMC"
            else:
                url = f"https://europepmc.org/article/{source}/{epmc_id}"
                venue = journal or "Europe PMC"
            out.append({
                "source": self.source_id, "source_name": self.source_name, "source_kind": self.source_kind,
                "external_id": f"{source}:{epmc_id or pmid or doi}", "item_type": "preprint" if is_preprint else "paper",
                "title": title, "abstract": abstract, "authors": authors[:24], "venue": venue,
                "published_at": iso(published), "url": url, "doi": doi, "pmid": pmid,
                "meta": {k: v for k, v in {
                    "journal": journal, "issn": [i for i in (journal_info.get("essn"), journal_info.get("issn")) if i], "publication_types": pubtypes[:4], "pmid": pmid, "pmcid": pmcid,
                    "europepmc_source": source, "europepmc_id": epmc_id,
                }.items() if v not in (None, "", [])},
            })
        return out
