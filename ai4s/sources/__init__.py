from __future__ import annotations

from .arxiv import ArxivAdapter
from .clinicaltrials import ClinicalTrialsAdapter
from .journals import NatureAdapter
from .preprints import PreprintAdapter
from .pubmed import PubMedAdapter

ADAPTERS = [
    PubMedAdapter(),
    PreprintAdapter("medrxiv"),
    PreprintAdapter("biorxiv"),
    ClinicalTrialsAdapter(),
    ArxivAdapter(),
    NatureAdapter("nature_medicine", "Nature Medicine", "https://www.nature.com/nm.rss"),
    NatureAdapter("nature_biotech", "Nature Biotechnology", "https://www.nature.com/nbt.rss"),
    NatureAdapter("npj_digital_medicine", "npj Digital Medicine", "https://www.nature.com/npjdigitalmed.rss"),
]

SOURCE_CATALOG = {a.source_id: a.describe() for a in ADAPTERS}
