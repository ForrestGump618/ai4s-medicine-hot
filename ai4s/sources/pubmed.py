from __future__ import annotations

import time
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from typing import Any

import requests

from ..config import iso
from ..scoring import has_ai, is_medical
from ..taxonomy import TRACKS
from .base import BaseAdapter, clean_multiline, clean_text, make_session

ESEARCH = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
EFETCH = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"

AI_QUERY = (
    '("artificial intelligence"[tiab] OR "machine learning"[tiab] OR "deep learning"[tiab] OR '
    '"large language model"[tiab] OR "large language models"[tiab] OR "foundation model"[tiab] OR '
    '"foundation models"[tiab] OR "neural network"[tiab] OR "neural networks"[tiab] OR '
    '"generative AI"[tiab] OR "generative artificial intelligence"[tiab] OR LLM[tiab] OR LLMs[tiab] OR '
    'AlphaFold[tiab] OR AlphaMissense[tiab] OR RFdiffusion[tiab] OR radiomics[tiab] OR '
    '"digital twin"[tiab] OR "digital twins"[tiab] OR "protein language model"[tiab] OR '
    '"graph neural network"[tiab] OR "reinforcement learning"[tiab] OR "federated learning"[tiab] OR '
    '"AI agent"[tiab] OR "AI agents"[tiab] OR "AI-based"[tiab] OR "AI-driven"[tiab] OR "multi-agent"[tiab] OR '
    '"LLM agent"[tiab] OR "LLM agents"[tiab] OR "self-driving lab"[tiab] OR "autonomous laboratory"[tiab] OR '
    '"laboratory automation"[tiab] OR "closed-loop experimentation"[tiab] OR "PROBAST"[tiab])'
)

BROAD_CONTEXT = (
    "(medicine[tiab] OR medical[tiab] OR clinical[tiab] OR patient[tiab] OR patients[tiab] OR "
    "disease[tiab] OR diagnosis[tiab] OR diagnostic[tiab] OR therapy[tiab] OR treatment[tiab] OR "
    "health[tiab] OR hospital[tiab] OR protein[tiab] OR genomic[tiab] OR genomics[tiab] OR "
    "cell[tiab] OR drug[tiab] OR screening[tiab] OR radiology[tiab] OR pathology[tiab] OR "
    "electrocardiogram[tiab] OR CT[tiab] OR MRI[tiab])"
)

CORE_JOURNALS = (
    '("N Engl J Med"[ta] OR Lancet[ta] OR JAMA[ta] OR BMJ[ta] OR "Nat Med"[ta] OR "Nat Biotechnol"[ta] OR '
    '"Nat Methods"[ta] OR "Nat Biomed Eng"[ta] OR "Lancet Digit Health"[ta] OR "NPJ Digit Med"[ta] OR '
    'Radiology[ta] OR "Sci Transl Med"[ta] OR Cell[ta] OR Nature[ta] OR Science[ta] OR '
    '"J Clin Oncol"[ta] OR Circulation[ta] OR Gut[ta] OR "Ann Oncol"[ta] OR "JAMA Oncol"[ta] OR '
    '"JAMA Intern Med"[ta] OR "Nat Cancer"[ta] OR "Nat Genet"[ta] OR "Cancer Cell"[ta] OR '
    '"Nat Commun"[ta] OR "Sci Adv"[ta] OR "Cell Rep Med"[ta] OR "Clin Cancer Res"[ta] OR '
    '"J Hepatol"[ta] OR "Eur Heart J"[ta] OR "JACC"[ta] OR "Nat Comput Sci"[ta] OR '
    '"Nat Mach Intell"[ta] OR "Genome Med"[ta] OR "Nat Genet"[ta] OR "Am J Respir Crit Care Med"[ta] OR '
    '"Intensive Care Med"[ta] OR "Nature"[ta] OR "N Engl J Med"[ta] OR "Ann Intern Med"[ta] OR '
    '"Lancet Neurol"[ta] OR "Lancet Infect Dis"[ta] OR "Lancet Respir Med"[ta] OR '
    '"Lancet Diabetes Endocrinol"[ta] OR "Lancet Glob Health"[ta] OR "Nat Cell Biol"[ta] OR '
    '"Nat Immunol"[ta] OR "Nat Neurosci"[ta] OR "Sci Robot"[ta] OR "Cancer Discov"[ta] OR '
    '"Cell Metab"[ta] OR "Cell Stem Cell"[ta] OR "Cell Res"[ta] OR "Hepatology"[ta] OR '
    '"Immunity"[ta] OR "Neuron"[ta] OR "Genome Biol"[ta] OR "Nat Rev Cancer"[ta] OR '
    '"Nat Rev Immunol"[ta] OR "Nat Rev Drug Discov"[ta] OR "Sci Robot"[ta])'
)

MONTHS = {
    "jan": 1, "january": 1, "feb": 2, "february": 2, "mar": 3, "march": 3,
    "apr": 4, "april": 4, "may": 5, "jun": 6, "june": 6, "jul": 7, "july": 7,
    "aug": 8, "august": 8, "sep": 9, "sept": 9, "september": 9, "oct": 10, "october": 10,
    "nov": 11, "november": 11, "dec": 12, "december": 12,
}


class PubMedAdapter(BaseAdapter):
    source_id = "pubmed"
    source_name = "PubMed 期刊论文"
    source_kind = "literature_index"
    homepage = "https://pubmed.ncbi.nlm.nih.gov/"
    item_type = "paper"

    def collect(self, session: requests.Session, now: datetime) -> list[dict[str, Any]]:
        today = now.astimezone(timezone.utc).date()
        queries: list[tuple[str, str, int]] = [
            ("broad", f"{AI_QUERY} AND {BROAD_CONTEXT}", 21),
            ("core-journals", f"{AI_QUERY} AND {CORE_JOURNALS}", 45),
        ]
        for track in TRACKS:
            queries.append((track["id"], f"{AI_QUERY} AND {track['pubmed_concepts']}", 45))
        ids: list[str] = []
        seen: set[str] = set()
        for label, query, lookback in queries:
            start = today - timedelta(days=lookback)
            params = {
                "db": "pubmed", "term": query, "retmode": "json", "sort": "date",
                "retmax": 55 if label == "broad" else (45 if label == "core-journals" else 6),
                "datetype": "pdat", "mindate": start.strftime("%Y/%m/%d"),
                "maxdate": today.strftime("%Y/%m/%d"), "tool": "ai4s_medicine_radar",
            }
            data = self._ncbi_get(session, ESEARCH, params)
            for pmid in (data.get("esearchresult") or {}).get("idlist") or []:
                if pmid not in seen:
                    seen.add(pmid)
                    ids.append(pmid)
        if not ids:
            return []
        items: list[dict[str, Any]] = []
        for start in range(0, len(ids), 80):
            chunk = ids[start:start + 80]
            xml = self._ncbi_get(session, EFETCH, {"db": "pubmed", "id": ",".join(chunk), "retmode": "xml", "tool": "ai4s_medicine_radar"}, as_text=True)
            root = ET.fromstring(xml)
            for art in root.findall(".//PubmedArticle"):
                item = self.parse_article(art)
                if not item:
                    continue
                check = f"{item['title']}\n{item['abstract']}\n{' '.join(item['meta'].get('mesh_terms') or [])}"
                if has_ai(check) and is_medical(check):
                    items.append(item)
        return items

    def _ncbi_get(self, session: requests.Session, url: str, params: dict[str, Any], *, as_text: bool = False, attempts: int = 3):
        for attempt in range(attempts):
            response = session.get(url, params=params, timeout=(10, 40))
            if response.status_code == 429 and attempt + 1 < attempts:
                time.sleep(max(3.0, float(response.headers.get("Retry-After") or 3.0)))
                continue
            response.raise_for_status()
            time.sleep(0.46)  # stay politely below NCBI's 3 requests/second ceiling
            return response.text if as_text else response.json()
        raise RuntimeError("NCBI request failed after retries")

    def parse_article(self, art: ET.Element) -> dict[str, Any] | None:
        medline = art.find("MedlineCitation")
        if medline is None:
            return None
        article = medline.find("Article")
        if article is None:
            return None
        pmid = clean_text(medline.findtext("PMID"))
        title = clean_text("".join(article.find("ArticleTitle").itertext())) if article.find("ArticleTitle") is not None else ""
        if not pmid or not title:
            return None
        abstract_parts: list[str] = []
        for ab in article.findall("./Abstract/AbstractText"):
            txt = clean_text("".join(ab.itertext()))
            if not txt:
                continue
            label = ab.attrib.get("Label")
            abstract_parts.append(f"{label}: {txt}" if label and len(article.findall("./Abstract/AbstractText")) > 1 else txt)
        abstract = clean_multiline("\n".join(abstract_parts))
        authors: list[str] = []
        for au in article.findall("./AuthorList/Author"):
            collective = clean_text(au.findtext("CollectiveName"))
            if collective:
                authors.append(collective)
                continue
            given = clean_text(au.findtext("ForeName") or au.findtext("Initials"))
            family = clean_text(au.findtext("LastName"))
            name = " ".join(x for x in (given, family) if x)
            if name:
                authors.append(name)
        journal_el = article.find("Journal")
        journal_title = clean_text(journal_el.findtext("Title")) if journal_el is not None and journal_el.find("Title") is not None else ""
        journal_abbrev = clean_text(journal_el.findtext("ISOAbbreviation")) if journal_el is not None else ""
        doi = ""
        for aid in art.findall(".//PubmedData/ArticleIdList/ArticleId"):
            if (aid.attrib.get("IdType") or "").lower() == "doi":
                doi = clean_text(aid.text)
                break
        if not doi:
            for el in article.findall("ELocationID"):
                if (el.attrib.get("EIdType") or "").lower() == "doi":
                    doi = clean_text(el.text)
                    break
        pubtypes = [clean_text(x.text) for x in article.findall("./PublicationTypeList/PublicationType") if clean_text(x.text)]
        mesh_terms = [clean_text(x.findtext("DescriptorName")) for x in medline.findall("./MeshHeadingList/MeshHeading") if clean_text(x.findtext("DescriptorName"))]
        keywords = [clean_text(x.text) for x in medline.findall("./KeywordList/Keyword") if clean_text(x.text)]
        pubdate = parse_pub_date(article, art)
        meta = {
            "journal": journal_title, "journal_abbrev": journal_abbrev, "publication_types": pubtypes,
            "mesh_terms": mesh_terms[:24], "keywords": keywords[:12], "pmid": pmid,
            "volume": clean_text(journal_el.findtext("Volume")) if journal_el is not None else "",
            "issue": clean_text(journal_el.findtext("Issue")) if journal_el is not None else "",
            "pages": clean_text(article.findtext("Pagination/MedlinePgn")),
        }
        meta_out = {k: v for k, v in meta.items() if v not in ("", None, [])}
        return {
            "source": self.source_id, "source_name": self.source_name, "source_kind": self.source_kind,
            "external_id": pmid, "item_type": "paper", "title": title, "abstract": abstract,
            "authors": authors[:24], "venue": journal_abbrev or journal_title or "PubMed",
            "published_at": iso(pubdate), "url": f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/",
            "doi": doi.lower() or None, "pmid": pmid, "meta": meta_out,
        }


def parse_pub_date(article: ET.Element, full_article: ET.Element | None = None) -> datetime:
    # Prefer the electronic publication date when available; it is the date a
    # reader usually means by "published online".
    candidates = []
    for ad in article.findall("ArticleDate"):
        candidates.append((ad.findtext("Year"), ad.findtext("Month"), ad.findtext("Day")))
    pd = article.find("./Journal/JournalIssue/PubDate")
    if pd is not None:
        candidates.append((pd.findtext("Year"), pd.findtext("Month"), pd.findtext("Day")))
        medline = pd.findtext("MedlineDate") or ""
        if medline and not pd.findtext("Year"):
            import re
            ym = re.search(r"(\d{4})\s+([A-Za-z]+)", medline)
            if ym:
                candidates.append((ym.group(1), ym.group(2), "1"))
    for year, month, day in candidates:
        try:
            y = int(str(year))
            mraw = str(month or "1").strip()
            m = MONTHS.get(mraw.lower()) if not mraw.isdigit() else int(mraw)
            if not m:
                m = 1
            d = int(str(day or "1")) if str(day or "1").isdigit() else 1
            return datetime(y, max(1, min(12, m)), max(1, min(28 if m == 2 else 31, d)), tzinfo=timezone.utc)
        except (TypeError, ValueError):
            continue
    return datetime(1970, 1, 1, tzinfo=timezone.utc)
