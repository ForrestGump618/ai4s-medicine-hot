"""Maintained high-level venue watchlist for AI4S Medicine.

Cross-checked against:
* Tsinghua CS recommended conferences/journals (TH-CPL)
* Tsinghua 2023 important international conferences catalogue
* Nanjing Medical University 2024 high-level journal catalogue (B list)

The list is deliberately curated for biomedical AI relevance. It is updated
manually instead of ingesting every venue from the large reference PDFs.
"""
from __future__ import annotations

import re

CANONICAL_CONFERENCES = {
    # Machine learning / AI
    "international conference on machine learning",
    "neural information processing systems",
    "international conference on learning representations",
    "aaai conference on artificial intelligence",
    "international joint conference on artificial intelligence",
    "conference on uncertainty in artificial intelligence",
    "international conference on artificial intelligence and statistics",
    "conference on learning theory",
    # Vision / medical imaging
    "conference on computer vision and pattern recognition",
    "international conference on computer vision",
    "european conference on computer vision",
    "medical image computing and computer assisted intervention",
    "information processing in medical imaging",
    "international symposium on biomedical imaging",
    # NLP / data mining / multimedia / information retrieval
    "annual meeting of the association for computational linguistics",
    "conference on empirical methods in natural language processing",
    "conference on knowledge discovery and data mining",
    "international conference on multimedia",
    "the web conference",
    "conference on information and knowledge management",
    "international conference on data mining",
    "international conference on web search and data mining",
    # Computational biology / biomedical informatics
    "international conference on research in computational molecular biology",
    "international conference on intelligent systems for molecular biology",
    "european conference on computational biology",
    "pacific symposium on biocomputing",
    "international conference on bioinformatics",
}

_ACRONYMS = re.compile(
    r"(?<![a-z])(?:neurips|nips|icml|iclr|cvpr|iccv|eccv|miccai|ipmi|isbi|aaai|ijcai|acl|emnlp|kdd|cikm|wsdm|icdm|recomb|ismb|ecCB)(?![a-z])",
    re.IGNORECASE,
)


def normalise_conference(value: str) -> str:
    text = (value or "").lower()
    text = re.sub(r"\([^)]*\)", " ", text)
    text = re.sub(r"\b(?:19|20)\d{2}\b", " ", text)
    text = re.sub(r"^(?:proceedings of (?:the )?|annual |the )+", " ", text.strip())
    text = re.sub(r"^(?:advances in )", " ", text.strip())
    text = re.sub(r"^(?:ieee/?cvf|ieee|acm|usenix)\s+", " ", text.strip())
    text = re.sub(r"^(?:international conference on medical image computing and computer assisted intervention)$", "medical image computing and computer assisted intervention", text.strip())
    text = re.sub(r"[^a-z0-9]+", " ", text).strip()
    return text


_NORMALISED = {normalise_conference(x) for x in CANONICAL_CONFERENCES}


def is_high_level_conference(venue: str) -> bool:
    if normalise_conference(venue) in _NORMALISED:
        return True
    # Accept shorthand venue names such as "NeurIPS 2025" or "MICCAI 2026".
    return bool(_ACRONYMS.search(venue or ""))
