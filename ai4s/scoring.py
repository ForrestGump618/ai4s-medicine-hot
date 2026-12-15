from __future__ import annotations

import re
from datetime import datetime
from typing import Any

from .config import clamp, hours_since, iso
from .taxonomy import TRACK_BY_ID, classify

AI_STRONG: list[re.Pattern[str]] = [
    re.compile(rx, re.IGNORECASE)
    for rx in [
        r"(?<![a-z])ai(?![a-z])", r"artificial[- ]intelligence", r"machine[- ]learning", r"deep[- ]learning",
        r"large[- ]language[- ]models?", r"\bllms?\b", r"foundation[- ]models?", r"generative[- ](?:ai|artificial[- ]intelligence)",
        r"neural[- ]networks?", r"\btransformers?\b", r"\bchatgpt\b", r"\bgpt[- ]?[45]\w*\b", r"vision[- ]language[- ]models?",
        r"multimodal[- ](?:large[- ])?(?:language[- ])?models?", r"alphafold\w*", r"alphamissense", r"rfdiffusion\w*", r"esmfold",
        r"protein[- ]language[- ]models?", r"\bradiomics?\b", r"\bradiomic\b", r"digital[- ]twins?", r"predictive[- ](?:model|modelling|modeling|algorithm)s?",
        r"prediction[- ](?:model|models|algorithm)s?", r"\bgraph[- ]neural\b", r"reinforcement[- ]learning", r"federated[- ]learning",
        r"generative[- ]models?", r"\bchatbots?\b", r"\bcomputational[- ](?:pathology|model|biology|approach)\b", r"\bdata[- ]driven\b",
        r"automatic(?:ally)?[- ](?:detect|diagnos|segment|classif|predict)\w*", r"automated[- ](?:detection|diagnosis|segmentation|classification|prediction)",
    ]
]

MEDICAL_CONTEXT = re.compile(
    r"\b(?:medicine|medical|clinical|clinician|patient|patients|disease|diseases|diagnosis|diagnostic|therapy|therapeutic|treatment|treatments|"
    r"hospital|healthcare|health|screening|cancer|tumou?rs?|oncology|cardiolog\w*|cardiac|heart|brain|neurolog\w*|stroke|dementia|"
    r"radiology|pathology|histopatholog\w*|protein|proteins|gene|genes|genetic|genomic|genomics|variant|variants|single-cell|"
    r"cellular|cell line|cell lines|cell state|cell states|cell type|cell types|cell atlas|virtual cell|cell-free|cell therapy|"
    r"drug|drugs|pharmac\w*|vaccine|vaccines|cohort|trial|trials|clinic|prognosis|survival|mortality|infection|diabetes|copd|sepsis|"
    r"alzheimer\w*|parkinson\w*|colorectal|liver|kidney|lung|breast|prostate|ophthalm\w*|retina|ehr|radiotherapy|immunotherapy)\b",
    re.IGNORECASE,
)

CLINICAL_ANCHOR = re.compile(
    r"\b(?:patients?|clinicians?|clinical|clinics?|medicine|medical|diagnosis|diagnostic|prognosis|disease|diseases|disorders?|"
    r"syndromes?|cancer|tumou?rs?|oncology|cardiology|cardiac|neurolog\w*|stroke|dementia|alzheimer\w*|parkinson\w*|"
    r"ophthalm\w*|retina|radiology|pathology|histopatholog\w*|screening|therapy|treatments?|therapeutic|hospital|healthcare|"
    r"cohorts?|trials?|mortality|survival|infection|infections|diabetes|copd|sepsis|liver|kidney|lung|breast|prostate|"
    r"colorectal|radiotherapy|immunotherapy|chemotherapy|vaccines?|drugs?|antibod(?:y|ies)|pharmacolog\w*|rehabilitation|nursing|epidemiolog\w*)\b",
    re.IGNORECASE,
)

COMMENTARY_TYPES = {"editorial", "comment", "letter", "news", "published erratum", "expression of concern", "retraction of publication"}

METHODS: list[tuple[str, re.Pattern[str]]] = [
    ("蛋白质语言模型", re.compile(r"\bprotein language models?\b|\besm[- ]?[23]?\b", re.I)),
    ("大语言模型", re.compile(r"\blarge language models?\b|\bllms?\b|\bchatgpt\b|\bgpt[- ]?[45]\w*\b|\bclaude\b|\bgemini\b|\bdeepseek\b|\bqwen\b", re.I)),
    ("基础模型", re.compile(r"\bfoundation models?\b", re.I)),
    ("多模态模型", re.compile(r"\b(?:multimodal|vision[- ]language) (?:large )?(?:language )?models?\b", re.I)),
    ("图神经网络", re.compile(r"\bgraph neural networks?\b|\bgnns?\b", re.I)),
    ("生成式模型", re.compile(r"\b(?:generative (?:ai|artificial intelligence)|diffusion models?|generative adversarial networks?|variational autoencoders?|generative models?)\b", re.I)),
    ("深度学习", re.compile(r"\bdeep learning\b|\bconvolutional neural networks?\b|\bcnns?\b|\bresnet\b|\bu[- ]?net\b", re.I)),
    ("机器学习", re.compile(r"\bmachine learning\b|\brandom forests?\b|\bxgboost\b|\bgradient boosting\b|\bsupport vector machines?\b|\bsupervised learning\b", re.I)),
    ("神经网络", re.compile(r"\bneural networks?\b|\btransformers?\b|\bself[- ]attention\b", re.I)),
    ("数字孪生", re.compile(r"\bdigital twins?\b", re.I)),
    ("联邦学习", re.compile(r"\bfederated learning\b", re.I)),
    ("放射组学", re.compile(r"\bradiomi(?:cs|x)\b", re.I)),
    ("强化学习", re.compile(r"\breinforcement learning\b", re.I)),
    ("计算机视觉", re.compile(r"\bcomputer vision\b", re.I)),
    ("迁移学习", re.compile(r"\btransfer learning\b", re.I)),
    ("自然语言处理", re.compile(r"\bnatural language processing\b|\bnlp\b", re.I)),
    ("自动机器学习", re.compile(r"\bdeep learning\b|\bmachine learning\b", re.I)),
    ("虚拟细胞", re.compile(r"\bvirtual cells?\b", re.I)),
    ("单细胞组学", re.compile(r"\bsingle[- ]cell\b|\bscrna[- ]?seq\b", re.I)),
    ("扰动预测", re.compile(r"\bperturb[- ]?seq\b|\bcellular perturb\w*\b|\bperturbation prediction\b", re.I)),
    ("蛋白质设计", re.compile(r"\b(?:protein|antibody|enzyme) (?:design|engineering)\b|\bde novo protein\b", re.I)),
    ("科研智能体", re.compile(r"\b(?:ai|llm|scientific) (?:co-?scientist|scientist|agent|agents)\b|\bself[- ]driving lab\w*\b", re.I)),
    ("空间组学", re.compile(r"\bspatial (?:transcriptomics|proteomics|omics)\b", re.I)),
]

LANDMARK_JOURNALS = [
    "n engl j med", "new england journal of medicine", "lancet", "jama", "british medical journal", "bmj",
    "nature medicine", "nature biotechnology", "nature methods", "nature biomedical engineering", "nature",
    "science", "cell", "science translational medicine", "cancer cell", "immunity", "neuron", "nature genetics",
    "nature cancer", "nature immunology", "nature medicine", "lancet oncology", "the lancet",
]
HIGH_SPECIALTY_JOURNALS = [
    "lancet digital health", "the lancet digital health", "npj digital medicine", "npj digital health",
    "radiology", "circulation", "european heart journal", "jacc", "gut", "gastroenterology", "hepatology",
    "journal of clinical oncology", "annals of oncology", "jama oncology", "jama internal medicine",
    "jama network open", "clinical cancer research", "cancer discovery", "genome medicine", "genome biology",
    "nature communications", "science advances", "cell reports medicine", "med", "chest", "thorax",
    "journal of hepatology", "nature reviews", "signal transduction and targeted therapy", "molecular cancer",
    "american journal of respiratory and critical care medicine", "intensive care medicine", "critical care",
    "european urology", "journal of the national cancer institute", "jacc", "european radiology", "jmir",
]

NON_RESEARCH_TITLE = re.compile(
    r"^\s*(?:author correction|publisher correction|correction(?: to)?|erratum|retraction note|retraction|retracted(?: article)?|withdraw(?:n|al)|notice of retraction|expression of concern)\b",
    re.IGNORECASE,
)

NARRATIVE_REVIEW = re.compile(
    r"\b(?:narrative|comprehensive|literature|scoping|traditional|unsystematic)\s+review\b|"
    r"\b(?:a|an|this|the|our)\s+(?:brief\s+|narrative\s+|comprehensive\s+|scoping\s+)?(?:review|overview)\b|"
    r"\b(?:we|here)\s+review\b|\bthis article reviews\b|"
    r"\b(?:current applications|applications|opportunities|challenges|future directions|future perspectives)\b.{0,80}\b(?:review|overview|perspectives?)\b|"
    r"\b(?:review|overview)\b.{0,50}\b(?:applications|challenges|future directions|perspectives?)\b|"
    r"\bcomprehensive review\b|\bmachine learning and deep learning: emerging techniques\b",
    re.IGNORECASE,
)

DATA_REPOSITORY_HOSTS = ("zenodo", "figshare", "dryad", "osf.io", "dataverse", "mendeley data", "kaggle datasets")
PREPRINT_HOSTS = ("arxiv", "medrxiv", "biorxiv", "research square", "ssrn", "preprints.org", "techrxiv", "chemrxiv")
RESOURCE_URL = re.compile(r"https?://[^\s<>\"')]+", re.I)


def detect_research_status(title: str, meta: dict[str, Any]) -> str:
    """Detect corrections/retractions/concerns from metadata and title."""
    low = (title or "").lower()
    pubtypes = " ".join(str(p) for p in (meta.get("publication_types") or [])).lower()
    if "retract" in low or "retraction" in pubtypes or "retracted publication" in pubtypes:
        return "retracted"
    if "expression of concern" in low or "expression of concern" in pubtypes:
        return "concern"
    if re.search(r"\b(?:erratum|correction|corrected|corrigendum)\b", low) or "published erratum" in pubtypes or "correction" in pubtypes:
        return "correction"
    return ""


def is_non_research_item(raw: dict[str, Any]) -> bool:
    title = raw.get("title") or ""
    meta = raw.get("meta") or {}
    if is_non_research_title(title) or detect_research_status(title, meta):
        return True
    if raw.get("item_type") != "paper":
        return False
    pubtypes = " ".join(str(p) for p in (meta.get("publication_types") or [])).lower()
    return any(t in pubtypes for t in ("editorial", "comment", "letter", "news", "published erratum", "expression of concern", "retraction of publication"))


def is_narrative_review(title: str, abstract: str, meta: dict[str, Any]) -> bool:
    text = f"{title}\n{abstract}".lower()
    pubtypes = " ".join(str(p) for p in (meta.get("publication_types") or [])).lower()
    if "meta-analysis" in pubtypes or "meta-analysis" in text or "systematic review" in pubtypes or "systematic review" in text:
        return False
    return bool(NARRATIVE_REVIEW.search(title or "") or re.search(r"\breview\b|\boverview\b", pubtypes))


def is_broad_low_value_review(title: str, abstract: str, meta: dict[str, Any], venue_tier: str) -> bool:
    if venue_tier in ("landmark", "specialty"):
        return False
    text = f"{title}\n{abstract}".lower()
    return bool(NARRATIVE_REVIEW.search(title or "") or re.search(r"\breview\b|\boverview\b", " ".join(meta.get("publication_types") or []).lower()))


def venue_tier(meta: dict[str, Any]) -> str:
    venue = " ".join(str(meta.get(k) or "") for k in ("journal", "venue", "journal_abbrev")).lower().strip()
    venue = re.sub(r"\s+", " ", venue)
    if any(j in venue for j in LANDMARK_JOURNALS):
        return "landmark"
    if any(j in venue for j in HIGH_SPECIALTY_JOURNALS):
        return "specialty"
    return "standard"


def is_non_research_title(title: str) -> bool:
    """Corrections/retraction notices are metadata, not new evidence."""
    return bool(NON_RESEARCH_TITLE.search(title or ""))


def is_medical(text: str) -> bool:
    return bool(MEDICAL_CONTEXT.search(text or ""))


def ai_hits(text: str) -> int:
    return sum(1 for rx in AI_STRONG if rx.search(text or ""))


def has_ai(text: str) -> bool:
    return ai_hits(text) > 0


def is_relevant(text: str) -> bool:
    return has_ai(text) and is_medical(text)


def has_clinical_anchor(text: str) -> bool:
    return bool(CLINICAL_ANCHOR.search(text or ""))


def extract_methods(text: str, *, max_n: int = 5) -> list[str]:
    out: list[str] = []
    for name, rx in METHODS:
        if rx.search(text or "") and name not in out:
            if name == "自动机器学习":
                # Avoid a redundant label when a more specific method already matched.
                continue
            out.append(name)
        if len(out) >= max_n:
            break
    if not out and has_ai(text):
        out.append("人工智能")
    return out


def detect_study_type(title: str, abstract: str, meta: dict[str, Any], item_type: str) -> str:
    text = f"{title}\n{abstract}"
    low = text.lower()
    pubtypes = " ".join(meta.get("publication_types") or []).lower()
    if item_type == "trial":
        phase = str(meta.get("phase") or "").strip()
        if phase and phase.upper() not in ("NA", "N/A"):
            return f"{phase} 期在研临床试验"
        return "在研临床试验登记"
    if item_type == "preprint":
        return "预印本（未经同行评议）"
    if item_type == "news":
        return "公开新闻 / 机构动态"
    if is_narrative_review(title, abstract, meta):
        return "叙述性综述"
    if "randomized controlled trial" in pubtypes or "randomised controlled trial" in pubtypes or "randomized controlled trial" in low or "randomised controlled trial" in low:
        return "随机对照试验"
    if "meta-analysis" in low:
        return "荟萃分析"
    if "systematic review" in pubtypes or "systematic review" in low:
        return "系统综述"
    if "phase 3" in low or "phase iii" in low:
        return "3 期临床试验"
    if "phase 2" in low or "phase ii" in low:
        return "2 期临床试验"
    if "phase 1" in low or "phase i" in low:
        return "1 期临床试验"
    if "external validation" in low or "externally validated" in low or "external cohort" in low:
        return "外部验证研究"
    if "multicenter" in low or "multicentre" in low or "multi-center" in low or "multi-centre" in low:
        if "prospective" in low:
            return "前瞻性多中心研究"
        return "多中心研究"
    if "prospective" in low and "cohort" in low:
        return "前瞻性队列研究"
    if "retrospective" in low or "retrospective cohort" in low:
        return "回顾性研究"
    if "case-control" in low or "case control" in low:
        return "病例对照研究"
    if "cross-sectional" in low:
        return "横断面研究"
    if "cohort" in low:
        return "队列研究"
    if "validation" in low and ("model" in low):
        return "模型验证研究"
    if "randomized" in low or "randomised" in low or "randomly assigned" in low:
        return "随机试验"
    return "同行评议研究"


def detect_publication_boost(meta: dict[str, Any], title: str, abstract: str, item_type: str) -> float:
    if item_type in ("trial", "preprint", "news"):
        return 0.0
    pubtypes = " ".join(meta.get("publication_types") or []).lower()
    low = f"{title}\n{abstract}".lower()
    if "randomized controlled trial" in pubtypes or "randomised controlled trial" in pubtypes or "randomized controlled trial" in low or "randomised controlled trial" in low:
        return 10.0
    if "meta-analysis" in pubtypes or "meta-analysis" in low:
        return 9.0
    if "systematic review" in pubtypes or "systematic review" in low:
        return 6.0
    if "clinical trial, phase iii" in pubtypes or "phase 3" in low or "phase iii" in low:
        return 8.0
    if "external validation" in low or "externally validated" in low:
        return 5.0
    if "prospective" in low or "multicenter" in low or "multicentre" in low:
        return 3.0
    return 0.0


def relevance_score(text: str, title: str, topic_conf: float, item_type: str) -> float:
    hits = ai_hits(text)
    head_hits = ai_hits(title)
    trial_bonus = 10 if item_type == "trial" else 0
    return round(clamp(30 + 8.5 * min(hits, 5) + 9 * min(head_hits, 2) + 20 * topic_conf + trial_bonus, 25, 100), 1)


def evidence_score(item_type: str, source: str, meta: dict[str, Any], title: str, abstract: str) -> float:
    tier = venue_tier(meta)
    narrative = is_narrative_review(title, abstract, meta)
    if item_type == "paper":
        score = 64.0
        if tier == "landmark":
            score += 18.0
        elif tier == "specialty":
            score += 10.0
        if narrative:
            score -= 12.0
        commentary = any(p.lower() in COMMENTARY_TYPES for p in (meta.get("publication_types") or []))
        if commentary:
            score -= 28.0
        else:
            score += detect_publication_boost(meta, title, abstract, item_type)
    elif item_type == "news":
        score = 60.0
        if tier in ("landmark", "specialty"):
            score += 8.0
    elif item_type == "trial":
        score = 50.0
    elif item_type == "preprint":
        score = {"medrxiv": 54.0, "biorxiv": 50.0, "arxiv": 43.0}.get(source, 48.0)
    else:
        score = 55.0
    return round(clamp(score), 1)


def type_label(item_type: str) -> str:
    return {"paper": "同行评议论文", "preprint": "预印本", "trial": "在研试验登记", "news": "新闻动态"}.get(item_type, "研究记录")


def extract_openness(title: str, abstract: str, meta: dict[str, Any]) -> list[str]:
    text = f"{title}\n{abstract}"
    low = text.lower()
    labels: list[str] = []
    explicit = " ".join(str(meta.get(k) or "") for k in ("code_url", "data_url", "github", "data_availability", "code_availability")).lower()
    probe = low + "\n" + explicit
    urls = RESOURCE_URL.findall(f"{text}\n{explicit}")
    joined = " ".join(urls).lower()
    if "github" in probe or "gitlab" in probe or "huggingface" in probe or "hugging face" in probe:
        labels.append("代码/模型：GitHub / Hugging Face 等公开链接")
    elif re.search(r"\b(?:code|source code|software)\b.{0,40}\b(?:available|released|open[- ]source)\b|\bopen[- ]source\b", low):
        labels.append("摘要提及代码开源")
    if "zenodo" in joined or "figshare" in joined or "dryad" in joined or "osf.io" in joined or re.search(r"\bdata\b.{0,40}\b(?:available|released|publicly)\b|\bdata availability\b", low):
        labels.append("数据：Zenodo / Figshare 等公开数据")
    if re.search(r"\bbenchmarks?\b|\bbenchmarking\b", low):
        labels.append("含基准评测")
    if re.search(r"\bexternal (?:validation|cohort)\b|\bexternally validated\b", low):
        labels.append("外部验证")
    return labels[:4]


def extract_data_scale(title: str, abstract: str) -> str:
    text = f"{title}\n{abstract}"
    m = re.search(r"\b(\d[\d,]{1,})\s*(patients|participants|subjects|individuals|scans|images|slides|cells|samples|records|hospitals|centers|sites|pairs)\b", text, re.I)
    if m:
        return f"{m.group(1)} {m.group(2).lower()}"
    m = re.search(r"\b[nN]\s*=\s*(\d[\d,]{1,})\b", text)
    return f"n={m.group(1)}" if m else ""


def extract_diseases(title: str, abstract: str, meta: dict[str, Any]) -> list[str]:
    out: list[str] = []
    for c in meta.get("conditions") or []:
        c = str(c).strip()
        if c and c.lower() not in out:
            out.append(c)
        if len(out) >= 4:
            return out
    text = f"{title}\n{abstract}".lower()
    mapping = [
        ("肿瘤", r"\bcancer|\btumou?r|\bneoplas|\boncolog|\bcarcinoma|\bleukemia|\blymphoma|\bmetasta"),
        ("神经退行性疾病", r"\balzheimer|\bparkinson|\bdementia|\bneurodegener|\bamyotrophic"),
        ("心脑血管疾病", r"\bcardio|\bheart failure|\bstroke|\batrial fibrillation|\bhypertension|\bcoronary"),
        ("感染 / 脓毒症", r"\bsepsis|\binfection|\bpneumonia|\bcovid|\bantimicrobial|\bviral|\bhepatitis"),
        ("代谢疾病", r"\bdiabet|\bobesity|\bmetabolic|\bthyroid|\binsulin"),
        ("呼吸系统疾病", r"\bcopd|\basthma|\blung cancer|\bpulmonary|\brespiratory"),
        ("眼科疾病", r"\bretina|\bophthalm|\bglaucoma|\bmyopia|\bdiabetic retinopathy",
        ),
        ("罕见病", r"\brare disease|\brare diseases|\bgenetic disorder|\bmonogenic"),
        ("免疫与炎症", r"\bimmune|\bimmunotherapy|\bautoimmun|\binflammat|\barthritis"),
    ]
    for label, rx in mapping:
        if re.search(rx, text, re.I) and label not in out:
            out.append(label)
        if len(out) >= 5:
            break
    return out


def enrich_item(
    item: dict[str, Any],
    *,
    now: datetime,
    first_seen: datetime,
    previous_heat: float | None = None,
) -> dict[str, Any]:
    """Compute deterministic editorial signals for a normalized source item."""
    title = item.get("title") or ""
    abstract = item.get("abstract") or ""
    meta = item.get("meta") or {}
    item_type = item.get("item_type", "paper")
    mesh = " ".join(meta.get("mesh_terms") or meta.get("keywords") or [])
    text = f"{title}\n{abstract}\n{mesh}"
    topic_id, topic_conf, _raw = classify(text, title, item_type=item_type)
    track = TRACK_BY_ID[topic_id]
    methods = extract_methods(text)
    ai_methods_text = " ".join(methods)
    relevance = relevance_score(f"{text}\n{ai_methods_text}", title, topic_conf, item_type)
    evidence = evidence_score(item_type, item.get("source", ""), meta, title, abstract)
    tier = venue_tier(meta)
    published = item.get("published_at")
    age_h = max(0.0, hours_since(published, now))
    novelty = clamp(100.0 - age_h * 1.45, 12, 100)
    study_type = detect_study_type(title, abstract, meta, item_type)
    narrative_review = item_type == "paper" and is_narrative_review(title, abstract, meta)
    research_status = detect_research_status(title, meta)
    # Selection score is independent of wall-clock time so a routine refresh
    # with unchanged records does not churn scores or retrigger client swaps.
    # Freshness still gates eligibility and drives the heat index.
    editorial = clamp(0.60 * relevance + 0.40 * evidence)
    clinical_anchor = has_clinical_anchor(f"{title}\n{abstract}")
    is_commentary = item_type == "paper" and any(p.lower() in COMMENTARY_TYPES for p in (meta.get("publication_types") or []))
    broad_review = is_broad_low_value_review(title, abstract, meta, tier)
    # Selection is deliberately conservative ("宁缺毋滥"). Peer-reviewed
    # research needs a strong topic match, evidence signal and recency;
    # preprints only qualify as clearly labeled leads; trial registrations and
    # news never compete for the selected research slots.
    fresh_featured = (
        item_type == "paper" and age_h <= 10 * 24 and relevance >= 62 and evidence >= 72
        and editorial >= 76.0 and topic_conf >= 0.55 and not is_commentary and not narrative_review
        and not broad_review and research_status == ""
    )
    if (
        item_type == "preprint" and age_h <= 5 * 24 and relevance >= 78 and evidence >= 54
        and editorial >= 72.0 and topic_conf >= 0.62 and clinical_anchor
        and not broad_review and research_status == ""
    ):
        fresh_featured = True
    source_count = int(item.get("source_count") or len(item.get("sources") or []) or 1)
    evidence_bonus = {"trial": 0.0, "preprint": -2.0, "news": 0.0}.get(item_type, 4.0)
    # Database/index duplicates are retained for provenance only. They are not
    # independent scientific evidence and must not inflate ranking heat.
    heat_base = clamp(0.56 * evidence + 0.4 * relevance + evidence_bonus, 10, 100)
    heat = round(clamp(heat_base * (0.5 ** (min(age_h, 24 * 60) / 24.0)), 0, 100), 1)
    since_first_h = max(0.0, (now - first_seen).total_seconds() / 3600.0)
    if since_first_h <= 14 and age_h <= 72:
        trend = "new"
    elif previous_heat is not None and heat - previous_heat >= 2.5:
        trend = "up"
    elif previous_heat is not None and previous_heat - heat >= 2.5 and heat >= 8:
        trend = "down"
    else:
        trend = "flat"
    finding = extract_key_finding(abstract)
    item.update(
        {
            "topic_id": topic_id,
            "topic_confidence": topic_conf,
            "ai_methods": methods,
            "ai_relevance": relevance,
            "evidence_score": evidence,
            "novelty_score": round(novelty, 1),
            "freshness_score": round(novelty, 1),
            "editorial_score": round(editorial, 1),
            "featured": bool(fresh_featured),
            "study_type": study_type,
            "heat": heat,
            "heat_base": round(heat_base, 1),
            "trend": trend,
            "key_finding": finding,
            "summary_cn": build_reading_cue(item, track, methods, study_type),
            "heat_reason": build_heat_reason(item, source_count),
            "age_hours": round(age_h, 1),
            "first_seen_at": item.get("first_seen_at") or iso(first_seen),
            "research_status": research_status,
            "review_type": "narrative" if narrative_review else ("systematic" if "systematic review" in study_type else ("meta-analysis" if "荟萃分析" in study_type else "")),
            "venue_tier": tier,
            "openness": extract_openness(title, abstract, meta),
            "data_scale": extract_data_scale(title, abstract),
            "diseases": extract_diseases(title, abstract, meta),
            "dimensions": {
                "disease": extract_diseases(title, abstract, meta),
                "methods": methods[:5],
                "research_goal": [track["short"]],
                "evidence_stage": [study_type, "同行评议" if item_type == "paper" else type_label(item_type)],
                "evidence_quality": evidence,
                "reproducibility": extract_openness(title, abstract, meta),
            },
        }
    )
    tags = [track["name"], study_type]
    tags += [p for p in (meta.get("publication_types") or [])[:1]]
    for m in methods[:4]:
        if m not in tags:
            tags.append(m)
    item["tags"] = tags[:7]
    return item
def build_heat_reason(item: dict[str, Any], source_count: int) -> str:
    item_type = item.get("item_type", "paper")
    design = item.get("study_type") or "研究记录"
    bits = []
    if item_type == "paper":
        bits.append("经同行评议的期刊记录")
    elif item_type == "preprint":
        bits.append("预印本，尚未经同行评议")
    elif item_type == "trial":
        bits.append("ClinicalTrials.gov 在研登记，不代表疗效结论")
    elif item_type == "news":
        bits.append("期刊新闻或观点")
    bits.append(f"设计线索：{design}")
    if source_count > 1:
        bits.append(f"另被 {source_count - 1} 个数据库或索引收录（仅用于溯源，不计作独立证据）")
    bits.append("指数随发表时间和证据强度衰减")
    return "；".join(bits) + "。"


def build_reading_cue(item: dict[str, Any], track: dict[str, Any], methods: list[str], study_type: str) -> str:
    item_type = item.get("item_type", "paper")
    if item_type == "trial":
        return "在研登记，不代表疗效结论。"
    return ""


def _best_sentence(text: str) -> str:
    """Pick an explicit results/conclusion sentence without matching the word
    'conclusions' in the middle of ordinary prose."""
    work = " ".join(text.split())
    # Dots inside frequent abbreviations are not sentence boundaries.
    for abbr in ("e.g.", "i.e.", "et al.", "vs.", "Dr.", "Mr.", "Mrs.", "U.S.", "No.", "Fig.", "approx.", "etc."):
        work = work.replace(abbr, abbr.replace(".", "\u2024"))
    sentences = [s.strip().replace("\u2024", ".") for s in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\"“(])", work) if s.strip()]
    priority = [
        r"\bwe found\b", r"\bour (?:results|findings|study) (?:show|showed|demonstrate|demonstrated|suggest|suggested)\b",
        r"\b(?:these|the) results (?:show|showed|demonstrate|demonstrated|suggest|suggested|indicate|indicated)\b",
        r"\bthis study (?:shows|showed|demonstrates|demonstrated|found|suggests|suggested)\b",
        r"\b(?:significantly|substantially) (?:improved|increased|reduced|outperformed)\b", r"\bachieved an auc\b",
        r"\bwas associated with\b", r"\bconcluded that\b", r"\bconclusion[s]? (?:is|are|was|were)\b",
    ]
    for pat in priority:
        for sentence in sentences:
            if len(sentence) >= 35 and re.search(pat, sentence, re.IGNORECASE):
                return sentence
    # Otherwise prefer a complete, substantive sentence rather than fragments
    # such as headings or a lone abbreviation.
    return next((s for s in sentences if 60 <= len(s) <= 520), next((s for s in sentences if len(s) >= 35), sentences[0] if sentences else ""))


def extract_key_finding(abstract: str, max_len: int = 430) -> str:
    if not abstract:
        return ""
    text = abstract.replace("\r\n", "\n").strip()
    # Some feeds flatten structured headings onto one line; restore a boundary
    # only when an ALL-CAPS heading with a colon follows sentence punctuation.
    text = re.sub(r"(?<=[.!?])\s+(?=[A-Z][A-Z0-9 /&_-]{2,40}:)", "\n", text)
    blocks = [
        (m.group(1).strip().upper(), " ".join(m.group(2).split()))
        for m in re.finditer(r"(?m)^([A-Z][A-Z0-9 /&_-]{2,40}):[ \t]*(.*?)(?=^[A-Z][A-Z0-9 /&_-]{2,40}:|\Z)", text, re.S)
    ]
    candidate = ""
    # Only a label at the start of its own structured-abstract line counts.
    preferred = [
        "CONCLUSIONS AND RELEVANCE", "CONCLUSION AND RELEVANCE", "CONCLUSIONS", "CONCLUSION",
        "INTERPRETATION", "SUMMARY", "DISCUSSION AND CONCLUSION", "CONCLUSIONS AND IMPLICATIONS",
    ]
    for label in preferred:
        match = next((body for lab, body in blocks if lab == label and body), "")
        if match:
            candidate = _best_sentence(match)
            if candidate:
                break
    if not candidate:
        for label in ("RESULTS", "FINDINGS", "RECENT FINDINGS"):
            match = next((body for lab, body in blocks if lab == label and body), "")
            if match:
                candidate = _best_sentence(match)
                if candidate:
                    break
    if not candidate:
        # Unstructured abstract: drop a leading label only when it has a colon.
        flat = re.sub(r"^(?:OBJECTIVE|BACKGROUND|AIM|AIMS|PURPOSE|INTRODUCTION|METHODS|RESULTS|FINDINGS)\s*:\s*", "", text, flags=re.I)
        candidate = _best_sentence(flat)
    candidate = re.sub(r"^[\s,.;:]+", "", candidate).strip()
    if len(candidate) > max_len:
        cut = candidate[:max_len]
        cut = cut[: cut.rfind(" ")] if " " in cut else cut
        candidate = cut.rstrip(",;: ") + "…"
    return candidate
