from __future__ import annotations

from datetime import datetime, timedelta, timezone
from typing import Any


def _at(now: datetime, hours: float) -> str:
    return (now - timedelta(hours=hours)).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def sample_raw_items(now: datetime | None = None) -> list[dict[str, Any]]:
    now = now or datetime.now(timezone.utc).replace(microsecond=0)
    return [
        {
            "source": "pubmed", "source_name": "PubMed 期刊论文", "source_kind": "literature_index",
            "external_id": "90000001", "item_type": "paper",
            "title": "A deep learning model for multi-cancer early detection from cell-free DNA",
            "abstract": "Background: Multi-cancer early detection from cell-free DNA is promising. Methods: We developed a deep learning model using cfDNA methylation and evaluated it in a prospective multicenter cohort. Results: The model achieved an AUC of 0.93 and detected cancers across 12 tissue types. Conclusions: A deep learning classifier applied to cell-free DNA methylation showed robust performance for multi-cancer early detection.",
            "authors": ["Example Author", "Second Author"], "venue": "Nature Medicine",
            "published_at": _at(now, 5), "url": "https://pubmed.ncbi.nlm.nih.gov/90000001/",
            "doi": "10.1000/example.2026.001", "pmid": "90000001",
            "meta": {"journal": "Nature Medicine", "journal_abbrev": "Nat Med", "publication_types": ["Randomized Controlled Trial", "Journal Article"], "mesh_terms": ["Liquid Biopsy", "Deep Learning"], "pmid": "90000001"},
        },
        {
            "source": "clinicaltrials", "source_name": "ClinicalTrials.gov 在研试验", "source_kind": "trial_registry",
            "external_id": "NCT09999999", "item_type": "trial",
            "title": "Artificial Intelligence-Guided Screening for Lung Cancer",
            "abstract": "This study evaluates whether a multimodal deep learning model can prioritize low-dose CT scans for lung cancer screening in a pragmatic randomized trial.",
            "authors": ["Example Hospital"], "venue": "Example Hospital",
            "published_at": _at(now, 20), "url": "https://clinicaltrials.gov/study/NCT09999999",
            "doi": None, "nct_id": "NCT09999999",
            "meta": {"nct_id": "NCT09999999", "status": "RECRUITING", "conditions": ["Lung Cancer"], "phase": "NA", "study_type": "INTERVENTIONAL", "sponsor": "Example Hospital", "primary_outcomes": ["Screening yield"]},
        },
        {
            "source": "medrxiv", "source_name": "medRxiv 预印本", "source_kind": "preprint_server",
            "external_id": "10.1101/example.002", "item_type": "preprint",
            "title": "A virtual cell foundation model predicts cellular responses to perturbation",
            "abstract": "We present a virtual cell foundation model trained on single-cell RNA sequencing and Perturb-seq data. The model predicted drug perturbation responses in unseen cell types, with a significant correlation in an external dataset. Conclusions: Foundation models can predict cellular perturbation responses across datasets.",
            "authors": ["Third Author"], "venue": "medRxiv",
            "published_at": _at(now, 8), "url": "https://doi.org/10.1101/example.002",
            "doi": "10.1101/example.002",
            "meta": {"category": "genomics", "version": "1", "server": "medRxiv"},
        },
        {
            "source": "pubmed", "source_name": "PubMed 期刊论文", "source_kind": "literature_index",
            "external_id": "90000004", "item_type": "paper",
            "title": "Large language models for rare disease diagnosis: a prospective evaluation",
            "abstract": "Background: Rare disease diagnosis is challenging. Methods: We evaluated a large language model for diagnostic reasoning in a cohort of 300 patients. Results: The model improved diagnostic accuracy compared with clinicians alone. Conclusions: Large language models improved rare disease diagnostic accuracy in this prospective evaluation.",
            "authors": ["Fourth Author"], "venue": "npj Digital Medicine",
            "published_at": _at(now, 2), "url": "https://pubmed.ncbi.nlm.nih.gov/90000004/",
            "doi": "10.1000/example.2026.004", "pmid": "90000004",
            "meta": {"journal": "npj Digital Medicine", "publication_types": ["Journal Article"], "mesh_terms": ["Rare Diseases", "Large Language Models"]},
        },
    ]
