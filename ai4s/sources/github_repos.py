"""Curated high-value biomedical AI open-source repositories on GitHub.

Unlike generic GitHub trending or keyword search, this list is intentionally
curated for mature, widely used biomedical AI infrastructure, foundation models,
benchmarks and research code. Metadata refreshes on every run; new projects can
be added by extending CURATED_REPOS.
"""
from __future__ import annotations

import os
import time
from datetime import datetime, timezone
from typing import Any

from ..config import iso
from ..scoring import has_ai, is_medical
from .base import BaseAdapter, clean_text

API = "https://api.github.com/repos/"


class GitHubReposAdapter(BaseAdapter):
    source_id = "github_repos"
    source_name = "GitHub 精选生物医学 AI 项目"
    source_kind = "code_repository"
    homepage = "https://github.com/"
    item_type = "repository"

    CURATED_REPOS = {
        # Single-cell / spatial / virtual-cell ecosystems
        "scverse/scanpy": "single-cell RNA-seq machine learning analysis",
        "scverse/anndata": "single-cell data structure machine learning",
        "scverse/scvi-tools": "single-cell Perturb-seq virtual cell probabilistic deep learning",
        "Boom5426/Awesome-Virtual-Cell": "virtual cell Perturb-seq perturbation prediction benchmark AI",
        "OmicsML/awesome-foundation-model-single-cell-papers": "single-cell foundation models benchmark AI",
        # Protein / genomics foundation models and structural biology
        "facebookresearch/esm": "protein language model protein structure prediction",
        "google-deepmind/alphafold": "protein structure prediction deep learning AlphaFold",
        "aqlaboratory/openfold": "protein structure prediction deep learning AlphaFold",
        "google/deepvariant": "genomic variant calling deep learning",
        "InstaDeepAI/nucleotide-transformer": "genomics foundation model DNA language model",
        "google-deepmind/alphagenome": "genome variant effect prediction deep learning",
        "westlake-repl/SaprotHub": "protein language model protein engineering",
        # Drug discovery / biomedical foundation models
        "NVIDIA-BioNeMo/bionemo-framework": "biomedical foundation model drug discovery",
        "deepchem/deepchem": "deep learning drug discovery molecular machine learning",
        "taokz/BiomedGPT": "biomedical vision-language foundation model",
        "microsoft/biogpt": "biomedical large language model",
        "BiomedSciAI/biomed-multi-alignment": "biomedical foundation model multi-omics",
        "JerrryNie/ConceptCLIP": "biomedical foundation model pathology",
        # Medical imaging open infrastructure
        "Project-MONAI/MONAI": "medical imaging deep learning AI",
        "MIC-DKFZ/nnUNet": "medical imaging segmentation deep learning",
        "ANTsX/ANTsPyNet": "medical imaging deep learning",
    }

    def collect(self, session, now: datetime) -> list[dict[str, Any]]:
        token = (os.getenv("GITHUB_TOKEN") or os.getenv("GH_TOKEN") or "").strip()
        headers = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"}
        if token:
            headers["Authorization"] = "Bearer " + token
        out: list[dict[str, Any]] = []
        failures = 0
        for full_name, focus in self.CURATED_REPOS.items():
            try:
                resp = session.get(API + full_name, headers=headers, timeout=(8, 22))
                if resp.status_code in (403, 429) and "rate limit" in resp.text.lower():
                    break
                resp.raise_for_status()
                raw = resp.json()
            except Exception:
                failures += 1
                continue
            stars = int(raw.get("stargazers_count") or 0)
            if raw.get("disabled") or raw.get("fork"):
                continue
            if raw.get("archived") and stars < 500:
                continue
            description = clean_text(raw.get("description") or "") or focus
            topics = [clean_text(t) for t in raw.get("topics") or [] if clean_text(t)]
            language = clean_text(raw.get("language") or "")
            license_info = raw.get("license") or {}
            license_name = clean_text(license_info.get("spdx_id") or license_info.get("name") or "")
            # Some mature infrastructure repos have terse descriptions. Their
            # repository topics and owner/name remain part of the match text.
            text = " ".join([full_name.replace("/", " ").replace("-", " "), description, " ".join(topics), focus])
            if not (has_ai(text) and is_medical(text)):
                continue
            pushed_raw = raw.get("pushed_at") or raw.get("updated_at") or ""
            try:
                pushed = datetime.fromisoformat(pushed_raw.replace("Z", "+00:00")).astimezone(timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0)
            except (ValueError, TypeError):
                continue
            created_raw = raw.get("created_at") or ""
            try:
                created = iso(datetime.fromisoformat(created_raw.replace("Z", "+00:00")).astimezone(timezone.utc))
            except (ValueError, TypeError):
                created = ""
            forks = int(raw.get("forks_count") or 0)
            meta_topics = topics[:10]
            abstract = " ".join(x for x in [description, ("Focus: " + focus) if focus else "", ("Topics: " + ", ".join(meta_topics)) if meta_topics else ""] if x)
            rid = raw.get("id")
            out.append({
                "source": self.source_id, "source_name": self.source_name, "source_kind": self.source_kind,
                "external_id": f"gh:{rid}", "item_type": "repository", "title": full_name, "abstract": abstract,
                "authors": [full_name.split("/")[0]], "venue": "GitHub",
                "published_at": iso(pushed), "url": raw.get("html_url") or f"https://github.com/{full_name}",
                "doi": None,
                "meta": {
                    "journal": "GitHub", "publication_types": [], "github_id": rid, "stars": stars, "forks": forks,
                    "language": language, "license": license_name, "topics": meta_topics, "homepage": raw.get("homepage") or "",
                    "created_at": created, "pushed_at": raw.get("pushed_at"), "archived": bool(raw.get("archived")),
                    "code_repository": True,
                },
            })
        if not out and failures:
            raise RuntimeError(f"GitHub API unavailable for {failures} curated repositories")
        return out
