from __future__ import annotations

from .crossref import CrossrefAdapter, JOURNALS
from .arxiv import ArxivAdapter
from .clinicaltrials import ClinicalTrialsAdapter
from .europepmc import EuropePMCAdapter
from .github_repos import GitHubReposAdapter
from .journals import NatureAdapter
from .openalex import OpenAlexAdapter
from .openalex_conferences import OpenAlexConferencesAdapter
from .preprints import PreprintAdapter
from .pubmed import PubMedAdapter
from .wechat_rss import WeChatRSSAdapter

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
    NatureAdapter("latent_space", "Latent Space", "https://www.latent.space/feed", item_type="news", kind="independent_blog", homepage="https://www.latent.space/"),
]

# aiphas.ai public RSS register, direct upstream (Cell and FierceBiotech return
# 403 to this collector and remain covered indirectly through PubMed/OpenAlex).
# Duplicate records merge through DOI/title; each direct feed keeps provenance.
_AIPHAS_EXTRA_FEEDS = [
    ("nature_main", "Nature", "https://www.nature.com/nature.rss", "paper", "journal_feed", "顶级期刊", "https://www.nature.com/"),
    ("nature_methods", "Nature Methods", "https://www.nature.com/nmeth.rss", "paper", "journal_feed", "顶级期刊", "https://www.nature.com/nmeth/"),
    ("nature_genetics", "Nature Genetics", "https://www.nature.com/ng.rss", "paper", "journal_feed", "顶级期刊", "https://www.nature.com/ng/"),
    ("nature_neuroscience", "Nature Neuroscience", "https://www.nature.com/neuro.rss", "paper", "journal_feed", "顶级期刊", "https://www.nature.com/neuro/"),
    ("nature_chemical_biology", "Nature Chemical Biology", "https://www.nature.com/nchembio.rss", "paper", "journal_feed", "高影响力专科期刊", "https://www.nature.com/nchembio/"),
    ("science_main", "Science", "https://www.science.org/action/showFeed?type=etoc&feed=rss&jc=science", "paper", "journal_feed", "顶级期刊", "https://www.science.org/"),
    ("nejm", "New England Journal of Medicine", "https://www.nejm.org/action/showFeed?jc=nejm&type=etoc&feed=rss", "paper", "journal_feed", "顶级期刊", "https://www.nejm.org/"),
    ("lancet_digital_health", "Lancet Digital Health", "https://www.thelancet.com/rssfeed/landig_current.xml", "paper", "journal_feed", "高影响力专科期刊", "https://www.thelancet.com/journals/landig/"),
    ("nature_communications", "Nature Communications", "https://www.nature.com/ncomms.rss", "paper", "journal_feed", "高影响力期刊", "https://www.nature.com/ncomms/"),
    ("nature_computational_science", "Nature Computational Science", "https://www.nature.com/natcomputsci.rss", "paper", "journal_feed", "高影响力专科期刊", "https://www.nature.com/natcomputsci/"),
    ("communications_biology", "Communications Biology", "https://www.nature.com/commsbio.rss", "paper", "journal_feed", "高影响力期刊", "https://www.nature.com/commsbio/"),
    ("plos_computational_biology", "PLOS Computational Biology", "https://journals.plos.org/ploscompbiol/feed/atom", "paper", "journal_feed", "开放获取高水平期刊", "https://journals.plos.org/ploscompbiol/"),
    ("plos_biology", "PLOS Biology", "https://journals.plos.org/plosbiology/feed/atom", "paper", "journal_feed", "开放获取高水平期刊", "https://journals.plos.org/plosbiology/"),
    ("biorxiv_bioinformatics", "bioRxiv · Bioinformatics", "https://connect.biorxiv.org/biorxiv_xml.php?subject=bioinformatics", "preprint", "preprint_feed", "预印本", "https://www.biorxiv.org/"),
    ("biorxiv_synthetic_biology", "bioRxiv · Synthetic Biology", "https://connect.biorxiv.org/biorxiv_xml.php?subject=synthetic_biology", "preprint", "preprint_feed", "预印本", "https://www.biorxiv.org/"),
    ("biorxiv_neuroscience", "bioRxiv · Neuroscience", "https://connect.biorxiv.org/biorxiv_xml.php?subject=neuroscience", "preprint", "preprint_feed", "预印本", "https://www.biorxiv.org/"),
    ("biorxiv_genomics", "bioRxiv · Genomics", "https://connect.biorxiv.org/biorxiv_xml.php?subject=genomics", "preprint", "preprint_feed", "预印本", "https://www.biorxiv.org/"),
    ("biorxiv_systems_biology", "bioRxiv · Systems Biology", "https://connect.biorxiv.org/biorxiv_xml.php?subject=systems_biology", "preprint", "preprint_feed", "预印本", "https://www.biorxiv.org/"),
    ("biorxiv_cell_biology", "bioRxiv · Cell Biology", "https://connect.biorxiv.org/biorxiv_xml.php?subject=cell_biology", "preprint", "preprint_feed", "预印本", "https://www.biorxiv.org/"),
    ("biorxiv_immunology", "bioRxiv · Immunology", "https://connect.biorxiv.org/biorxiv_xml.php?subject=immunology", "preprint", "preprint_feed", "预印本", "https://www.biorxiv.org/"),
    ("biorxiv_cancer_biology", "bioRxiv · Cancer Biology", "https://connect.biorxiv.org/biorxiv_xml.php?subject=cancer_biology", "preprint", "preprint_feed", "预印本", "https://www.biorxiv.org/"),
    ("medrxiv_health_informatics", "medRxiv · Health Informatics", "https://connect.medrxiv.org/medrxiv_xml.php?subject=health_informatics", "preprint", "preprint_feed", "预印本", "https://www.medrxiv.org/"),
    ("sciencedaily_biochemistry", "ScienceDaily · Biochemistry", "https://www.sciencedaily.com/rss/matter_energy/biochemistry.xml", "news", "science_news", "科学资讯", "https://www.sciencedaily.com/news/matter_energy/biochemistry/"),
    ("endpoints_news", "Endpoints News", "https://endpts.com/feed/", "news", "health_media", "生物医药资讯", "https://endpts.com/"),
    ("gen_news", "GEN · Genetic Engineering & Biotechnology News", "https://www.genengnews.com/feed/", "news", "health_media", "生物技术媒体", "https://www.genengnews.com/"),
    ("biopharma_dive", "BioPharma Dive", "https://www.biopharmadive.com/feeds/news/", "news", "health_media", "生物医药资讯", "https://www.biopharmadive.com/"),
    ("the_scientist", "The Scientist", "https://www.the-scientist.com/atom/latest", "news", "science_news", "科学资讯", "https://www.the-scientist.com/"),
    ("mit_tech_review_biotech", "MIT Technology Review · Biotechnology", "https://www.technologyreview.com/topic/biotechnology/feed", "news", "tech_media", "科技媒体", "https://www.technologyreview.com/topic/biotechnology/"),
]
for _id, _name, _url, _type, _kind, _level, _home in _AIPHAS_EXTRA_FEEDS:
    ADAPTERS.append(NatureAdapter(_id, _name, _url, item_type=_type, kind=_kind, homepage=_home))

# Public Wechat2RSS mirror feeds for selected AI / AI-for-research accounts.
_WECHAT_FEEDS = [
    ("wechat_jiqizhixin", "微信公众号 · 机器之心", "https://wechat2rss.xlab.app/feed/51e92aad2728acdd1fda7314be32b16639353001.xml", "机器之心", True),
    ("wechat_qbitai", "微信公众号 · 量子位", "https://wechat2rss.xlab.app/feed/7131b577c61365cb47e81000738c10d872685908.xml", "量子位", True),
    ("wechat_aiera", "微信公众号 · 新智元", "https://wechat2rss.xlab.app/feed/ede30346413ea70dbef5d485ea5cbb95cca446e7.xml", "新智元", True),
    ("wechat_paperweekly", "微信公众号 · PaperWeekly", "https://wechat2rss.xlab.app/feed/3be891c2f4e526629ab055a297cc2cd6c1f0a563.xml", "PaperWeekly", True),
    ("wechat_swarma", "微信公众号 · 集智俱乐部", "https://wechat2rss.xlab.app/feed/8540570d27c0bfe0a219173cf1ace83ae79445cb.xml", "集智俱乐部", True),
    ("wechat_cv", "微信公众号 · 我爱计算机视觉", "https://wechat2rss.xlab.app/feed/b81ffcfff1107b5265cd7e39de610dc7ca72caf4.xml", "我爱计算机视觉", True),
    ("wechat_xiaoyao", "微信公众号 · 夕小瑶科技说", "https://wechat2rss.xlab.app/feed/a1cd365aa14ed7d64cabfc8aa086da40ecaba34d.xml", "夕小瑶科技说", True),
    ("wechat_tencent_tech", "微信公众号 · 腾讯技术工程", "https://wechat2rss.xlab.app/feed/9685937b45fe9c7a526dbc32e4f24ba879a65b9a.xml", "腾讯技术工程", True),
    ("wechat_bytedance_tech", "微信公众号 · 字节跳动技术团队", "https://wechat2rss.xlab.app/feed/4025ea55575daf8bfd8227e68b28d9638b073267.xml", "字节跳动技术团队", True),
    ("wechat_alibaba_tech", "微信公众号 · 阿里技术", "https://wechat2rss.xlab.app/feed/6e1f9b775f7a5841ac1a94310f0478b45a02ec01.xml", "阿里技术", True),
    ("wechat_xiaomi_tech", "微信公众号 · 小米技术", "https://wechat2rss.xlab.app/feed/20bc9c3251b3c4f73d3b53aa1f1ab853d05d4cbc.xml", "小米技术", True),
    ("wechat_datawhale", "微信公众号 · Datawhale", "https://wechat2rss.xlab.app/feed/4d620d988cb21cfeefd2263207221f0dc70df9ff.xml", "Datawhale", True),
    ("wechat_shanghai_device", "微信公众号 · 上海器审", "https://wechat2rss.xlab.app/feed/7a292852e873eabf64cc2b76e0d883bae4306517.xml", "上海器审", False),
    ("wechat_aspirin", "微信公众号 · 阿司匹林42195米", "https://wechat2rss.xlab.app/feed/644f104d713e906e00ad1c5a0f91db5374cb5fb1.xml", "阿司匹林42195米", False),
    ("wechat_cardio", "微信公众号 · 胡大一大夫", "https://wechat2rss.xlab.app/feed/711dd0c42a7a940c7438223ed2ee42131f6d555a.xml", "胡大一谈医说病", False),
]
for _id, _name, _url, _account, _require_ai in _WECHAT_FEEDS:
    ADAPTERS.append(WeChatRSSAdapter(_id, _name, _url, account=_account, require_ai=_require_ai))

# Industry, regulatory, and clinical-commentary feeds. These are broader than
# the AI-for-medicine research feed, so they use the adapter's relaxed path:
# medical/drug keywords instead of requiring an explicit AI term. They remain
# `news` items and never compete for the selected research papers.
_INDUSTRY_KEYWORDS = (
    r"\b(?:clinical|trial|phase|efficacy|safety|endpoint|approv\w*|authori[sz]\w*|drug|medicine|"
    r"therapy|treatment|vaccine|antibody|inhibitor|biologic|cancer|tumou?r|oncol\w*|diabetes|"
    r"obesity|cardio\w*|immune|disease|patient|FDA|EMA|MHRA|CHMP|NMPA|marketing authori[sz]ation)\b"
)
_INDUSTRY_EXCLUDE = (
    r"dividend|shareholders?|annual general meeting|appoint\w*|board of directors|sustainab\w*|"
    r"\besg\b|share repurchase|buyback|quarterly results|full[- ]year results|conference call|"
    r"webcast|award\w*|sponsor\w*ship"
)
_REGULATOR_KEYWORDS = (
    r"approv\w*|authori[sz]\w*|marketing authori[sz]ation|clinical trial|medicine|drug|vaccine|"
    r"therap\w*|treatment|cancer|safety|recall|withdraw|licen[sc]e|new active substance|new indication"
)
_REGULATOR_EXCLUDE = (
    r"business plan|corporate plan|annual report|strategy|consultation|seeks views|governance|"
    r"parliament|regulations|framework|appointments?|\bpay\b|workforce|freedom of information|"
    r"equality|data strategy|digital strategy"
)
_INDUSTRY_FEEDS = [
    ("prn_health_news", "PR Newswire · Health", "https://www.prnewswire.com/rss/health-latest-news/health-latest-news-list.rss", "https://www.prnewswire.com/news-releases/health-latest-news/", "产业资讯", 80, 6, 60, _INDUSTRY_KEYWORDS, _INDUSTRY_EXCLUDE, "industry_news"),
    ("mhra_news", "MHRA · 药品监管动态", "https://www.gov.uk/search/news-and-communications.atom?organisations%5B%5D=medicines-and-healthcare-products-regulatory-agency", "https://www.gov.uk/government/organisations/medicines-and-healthcare-products-regulatory-agency", "监管机构", 86, 6, 120, _REGULATOR_KEYWORDS, _REGULATOR_EXCLUDE, "regulatory_news"),
    ("pharmatimes_news", "PharmaTimes", "https://www.pharmatimes.com/rss", "https://www.pharmatimes.com/", "产业资讯", 79, 5, 90, _INDUSTRY_KEYWORDS, _INDUSTRY_EXCLUDE, "industry_news"),
    ("pbr_pharma_news", "Pharmaceutical Business Review", "https://www.pharmaceutical-business-review.com/feed/", "https://www.pharmaceutical-business-review.com/", "产业资讯", 78, 5, 90, _INDUSTRY_KEYWORDS, _INDUSTRY_EXCLUDE, "industry_news"),
    ("labiotech_news", "Labiotech · 生物科技", "https://www.labiotech.eu/feed/", "https://www.labiotech.eu/", "生物科技媒体", 79, 5, 90, _INDUSTRY_KEYWORDS, _INDUSTRY_EXCLUDE, "tech_media"),
    ("trialsite_news", "TrialSite News · 临床试验", "https://www.trialsitenews.com/feed/", "https://www.trialsitenews.com/", "临床试验媒体", 77, 5, 90, _INDUSTRY_KEYWORDS, _INDUSTRY_EXCLUDE, "clinical_media"),
    ("stat_first_opinion", "STAT · First Opinion", "https://www.statnews.com/category/first-opinion/feed/", "https://www.statnews.com/category/first-opinion/", "临床评论", 78, 5, 60, _INDUSTRY_KEYWORDS, _INDUSTRY_EXCLUDE, "clinical_commentary"),
]
for _id, _name, _url, _home, _level, _priority, _max_items, _max_age, _kw, _excl, _kind in _INDUSTRY_FEEDS:
    ADAPTERS.append(NatureAdapter(
        _id, _name, _url, item_type="news", kind=_kind, homepage=_home,
        require_ai=False, keyword_pattern=_kw, exclude_pattern=_excl,
        max_age_days=_max_age, max_items=_max_items,
        user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36",
    ))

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
for _row in _AIPHAS_EXTRA_FEEDS:
    SOURCE_LEVELS[_row[0]] = _row[5]
for _row in _WECHAT_FEEDS:
    SOURCE_LEVELS[_row[0]] = "科技公司公众号" if _row[4] else "医学健康 / 监管公众号"
for _row in _INDUSTRY_FEEDS:
    SOURCE_LEVELS[_row[0]] = _row[4]
# JMIR first-party feeds and independent DOI-index coverage. The scheduler
# staggers requests. A failed journal feed still has its own health entry.
for _host, _title in {
    "www": "Journal of Medical Internet Research", "ai": "JMIR AI",
    "medinform": "JMIR Medical Informatics", "mhealth": "JMIR mHealth and uHealth",
    "mental": "JMIR Mental Health", "cancer": "JMIR Cancer",
    "humanfactors": "JMIR Human Factors", "publichealth": "JMIR Public Health and Surveillance",
}.items():
    _home = f"https://{_host}.jmir.org/"
    _feed = NatureAdapter("jmir_" + _host, _title, _home + "feed/rss", homepage=_home)
    _feed.interval_minutes = 120
    ADAPTERS.append(_feed)
    SOURCE_LEVELS[_feed.source_id] = "数字医学期刊"
for _group in JOURNALS:
    _feed = CrossrefAdapter(_group)
    ADAPTERS.append(_feed)
    SOURCE_LEVELS[_feed.source_id] = "期刊元数据索引"

SOURCE_CATALOG = {}
for _adapter in ADAPTERS:
    _meta = _adapter.describe()
    _meta["level"] = SOURCE_LEVELS.get(_adapter.source_id, "公开来源")
    if getattr(_adapter, "interval_minutes", 0):
        _meta["interval_minutes"] = _adapter.interval_minutes
    SOURCE_CATALOG[_adapter.source_id] = _meta

# Large open-access journal / preprint catalog (MDPI, Frontiers, Nature
# Portfolio, PLOS, Lancet, arXiv category feeds …). These are fetched on a
# staggered schedule so hundreds of independent feeds stay healthy without
# turning every run into hundreds of simultaneous requests.
import json as _json
from pathlib import Path as _Path
_CATALOG_PATH = _Path(__file__).with_name("catalog_feeds.json")
if _CATALOG_PATH.exists():
    try:
        _catalog = _json.loads(_CATALOG_PATH.read_text(encoding="utf-8")).get("feeds") or []
    except Exception:
        _catalog = []
    _existing_urls = {str(getattr(a, "feed_url", "") or "").split("?")[0].lower() for a in ADAPTERS}
    _existing_ids = set(SOURCE_CATALOG)
    for _row in _catalog:
        _id = str(_row.get("id") or "")
        _url = str(_row.get("url") or "")
        if str(_row.get("platform") or "").lower() in ("mdpi", "frontiers") or _id.lower().startswith(("mdpi_", "frontiers_")) or "mdpi.com" in _url.lower() or "frontiersin.org" in _url.lower():
            continue
        if not _id or not _url or _id in _existing_ids or _url.split("?")[0].lower() in _existing_urls:
            continue
        _kind = str(_row.get("kind") or "journal_feed")
        _type = "preprint" if "preprint" in _kind or "arxiv" in _id else "paper"
        _adapter = NatureAdapter(
            _id, str(_row.get("name") or _id), _url, item_type=_type, kind=_kind,
            homepage=str(_row.get("homepage") or ""), max_age_days=60,
            max_items=25 if _id.startswith("arxiv_rss_") else 12,
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
        )
        _adapter.interval_minutes = 120
        ADAPTERS.append(_adapter)
        _existing_urls.add(_url.split("?")[0].lower())
        _existing_ids.add(_id)
        _meta = _adapter.describe()
        _platform = str(_row.get("platform") or "")
        _meta["level"] = "预印本" if _type == "preprint" else ("高影响力 / 专业期刊" if _platform in ("Nature Portfolio", "The Lancet", "NEJM", "PLOS", "BMJ") else "开放获取期刊")
        _meta["interval_minutes"] = 120
        _meta["platform"] = _platform
        SOURCE_CATALOG[_id] = _meta
