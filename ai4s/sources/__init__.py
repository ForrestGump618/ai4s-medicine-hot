from __future__ import annotations

from .arxiv import ArxivAdapter
from .clinicaltrials import ClinicalTrialsAdapter
from .europepmc import EuropePMCAdapter
from .github_repos import GitHubReposAdapter
from .journals import NatureAdapter
from .openalex import OpenAlexAdapter
from .openalex_conferences import OpenAlexConferencesAdapter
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
    OpenAlexConferencesAdapter(),
    EuropePMCAdapter(),
    NatureAdapter("who_news", "世界卫生组织 · 新闻", "https://www.who.int/rss-feeds/news-english.xml", item_type="news", kind="news_feed", homepage="https://www.who.int/news-room"),
    NatureAdapter("fda_press", "美国 FDA · 新闻稿", "https://www.fda.gov/about-fda/contact-fda/stay-informed/rss-feeds/press-releases/rss.xml", item_type="news", kind="news_feed", homepage="https://www.fda.gov/news-events/fda-newsroom/press-announcements"),
    NatureAdapter("medicalxpress", "Medical Xpress", "https://medicalxpress.com/rss-feed/", item_type="news", kind="news_feed", homepage="https://medicalxpress.com/"),
    NatureAdapter("statnews", "STAT News", "https://www.statnews.com/feed/", item_type="news", kind="news_feed", homepage="https://www.statnews.com/"),
    GitHubReposAdapter(),
    NatureAdapter("microsoft_research_blog", "Microsoft Research · 研究博客", "https://www.microsoft.com/en-us/research/feed/", item_type="news", kind="institution_blog", homepage="https://www.microsoft.com/en-us/research/blog/"),
    NatureAdapter("huggingface_blog", "Hugging Face · 博客", "https://huggingface.co/blog/feed.xml", item_type="news", kind="institution_blog", homepage="https://huggingface.co/blog"),
    NatureAdapter("openai_news", "OpenAI · 新闻", "https://openai.com/news/rss.xml", item_type="news", kind="institution_blog", homepage="https://openai.com/news/"),
    NatureAdapter("deepmind_blog", "Google DeepMind · 研究博客", "https://deepmind.google/blog/rss.xml", item_type="news", kind="institution_blog", homepage="https://deepmind.google/discover/blog/"),
    NatureAdapter("google_research_blog", "Google Research · 研究博客", "https://research.google/blog/rss/", item_type="news", kind="institution_blog", homepage="https://research.google/blog/"),
    NatureAdapter("qbitai", "量子位 · QbitAI", "https://www.qbitai.com/feed/", item_type="news", kind="tech_media", homepage="https://www.qbitai.com/"),
    NatureAdapter("bair_blog", "Berkeley AI Research · 博客", "https://bair.berkeley.edu/blog/feed.xml", item_type="news", kind="institution_blog", homepage="https://bair.berkeley.edu/blog/"),
    NatureAdapter("ars_ai", "Ars Technica · AI", "https://arstechnica.com/ai/feed/", item_type="news", kind="tech_media", homepage="https://arstechnica.com/ai/"),
    NatureAdapter("verge_ai", "The Verge · AI", "https://www.theverge.com/rss/ai-artificial-intelligence/index.xml", item_type="news", kind="tech_media", homepage="https://www.theverge.com/ai-artificial-intelligence"),
    NatureAdapter("techcrunch_ai", "TechCrunch · AI", "https://techcrunch.com/category/artificial-intelligence/feed/", item_type="news", kind="tech_media", homepage="https://techcrunch.com/category/artificial-intelligence/"),
    NatureAdapter("the_decoder", "The Decoder · AI", "https://the-decoder.com/feed/", item_type="news", kind="tech_media", homepage="https://the-decoder.com/"),
    NatureAdapter("science_news", "Science · News", "https://www.science.org/rss/news_current.xml", item_type="news", kind="science_news", homepage="https://www.science.org/news"),
    # AIHOT public demonstration RSS sources (remaining upstream feeds; see reference/AIHOT/industry/sources.json)
    NatureAdapter("nvidia_blog", "NVIDIA Blog", "https://blogs.nvidia.com/feed/", item_type="news", kind="institution_blog", homepage="https://blogs.nvidia.com/"),
    NatureAdapter("aws_ml", "AWS Machine Learning Blog", "https://aws.amazon.com/blogs/machine-learning/feed/", item_type="news", kind="institution_blog", homepage="https://aws.amazon.com/blogs/machine-learning/"),
    NatureAdapter("github_ai", "GitHub Blog · AI & ML", "https://github.blog/ai-and-ml/feed/", item_type="news", kind="institution_blog", homepage="https://github.blog/ai-and-ml/"),
    NatureAdapter("mistral_news", "Mistral AI · News", "https://mistral.ai/news/rss", item_type="news", kind="institution_blog", homepage="https://mistral.ai/news"),
    NatureAdapter("mit_tech_review_ai", "MIT Technology Review · AI", "https://www.technologyreview.com/topic/artificial-intelligence/feed", item_type="news", kind="tech_media", homepage="https://www.technologyreview.com/topic/artificial-intelligence/"),
    NatureAdapter("simon_willison", "Simon Willison · 博客", "https://simonwillison.net/atom/everything/", item_type="news", kind="independent_blog", homepage="https://simonwillison.net/"),
    NatureAdapter("import_ai", "Import AI · 通讯", "https://importai.substack.com/feed", item_type="news", kind="independent_blog", homepage="https://importai.substack.com/"),
    NatureAdapter("latent_space", "Latent Space", "https://www.latent.space/feed", item_type="news", kind="independent_blog", homepage="https://www.latent.space/"),
]

SOURCE_LEVELS = {
    "pubmed": "同行评议文献库", "medrxiv": "预印本", "biorxiv": "预印本", "arxiv": "预印本", "clinicaltrials": "试验注册",
    "nature_medicine": "顶级期刊", "nature_biotech": "顶级期刊", "npj_digital_medicine": "高影响力专科期刊",
    "nature_biomedical_engineering": "顶级期刊", "nature_machine_intelligence": "顶级期刊",
    "openalex": "高水平期刊", "openalex_conferences": "高水平会议", "europepmc": "高水平期刊",
    "who_news": "官方机构", "fda_press": "官方机构", "statnews": "专业医疗资讯", "medicalxpress": "医疗科技媒体",
    "github_repos": "精选开源项目", "microsoft_research_blog": "优秀研究博客", "huggingface_blog": "优秀研究博客",
    "openai_news": "优秀研究博客", "deepmind_blog": "优秀研究博客", "google_research_blog": "优秀研究博客", "bair_blog": "优秀研究博客",
    "qbitai": "国内 AI 媒体", "ars_ai": "科技媒体", "verge_ai": "科技媒体",
    "techcrunch_ai": "科技媒体", "the_decoder": "科技媒体", "science_news": "科学资讯",
    "nvidia_blog": "官方 AI 技术博客", "aws_ml": "官方 AI 技术博客", "github_ai": "官方技术博客",
    "mistral_news": "优秀研究博客", "mit_tech_review_ai": "科技媒体", "simon_willison": "优秀个人博客",
    "import_ai": "优秀研究通讯", "latent_space": "优秀独立博客",
}
SOURCE_CATALOG = {}
for _adapter in ADAPTERS:
    _meta = _adapter.describe()
    _meta["level"] = SOURCE_LEVELS.get(_adapter.source_id, "公开来源")
    SOURCE_CATALOG[_adapter.source_id] = _meta
