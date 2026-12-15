from __future__ import annotations

from .arxiv import ArxivAdapter
from .clinicaltrials import ClinicalTrialsAdapter
from .europepmc import EuropePMCAdapter
from .journals import NatureAdapter
from .openalex import OpenAlexAdapter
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
    NatureAdapter("nature_biomedical_engineering", "Nature Biomedical Engineering", "https://www.nature.com/natbiomedeng.rss"),
    NatureAdapter("nature_machine_intelligence", "Nature Machine Intelligence", "https://www.nature.com/natmachintell.rss"),
    OpenAlexAdapter(),
    EuropePMCAdapter(),
    NatureAdapter("who_news", "世界卫生组织 · 新闻", "https://www.who.int/rss-feeds/news-english.xml", item_type="news", kind="news_feed", homepage="https://www.who.int/news-room"),
    NatureAdapter("fda_press", "美国 FDA · 新闻稿", "https://www.fda.gov/about-fda/contact-fda/stay-informed/rss-feeds/press-releases/rss.xml", item_type="news", kind="news_feed", homepage="https://www.fda.gov/news-events/fda-newsroom/press-announcements"),
    NatureAdapter("medicalxpress", "Medical Xpress", "https://medicalxpress.com/rss-feed/", item_type="news", kind="news_feed", homepage="https://medicalxpress.com/"),
    NatureAdapter("statnews", "STAT News", "https://www.statnews.com/feed/", item_type="news", kind="news_feed", homepage="https://www.statnews.com/"),
]

SOURCE_CATALOG = {a.source_id: a.describe() for a in ADAPTERS}
