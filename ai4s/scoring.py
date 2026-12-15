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
    r"radiology|pathology|histopatholog\w*|protein|proteins|gene|genes|genetic|genomic|genomics|variant|variants|cell|cells|single-cell|"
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
    r"^\s*(?:author correction|publisher correction|correction(?: to)?|erratum|retraction note|retraction|expression of concern)\b",
    re.IGNORECASE,
)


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
    venue = " ".join(str(meta.get(k) or "") for k in ("journal", "venue", "journal_abbrev")).lower().strip()
    venue = re.sub(r"\s+", " ", venue)
    if item_type == "paper":
        score = 68.0
        if any(j in venue for j in LANDMARK_JOURNALS):
            score += 17.0
        elif any(j in venue for j in HIGH_SPECIALTY_JOURNALS):
            score += 10.0
        commentary = any(p.lower() in COMMENTARY_TYPES for p in (meta.get("publication_types") or []))
        if commentary:
            score -= 28.0
        else:
            score += detect_publication_boost(meta, title, abstract, item_type)
    elif item_type == "news":
        score = 70.0
        if any(j in venue for j in LANDMARK_JOURNALS + HIGH_SPECIALTY_JOURNALS):
            score += 8.0
    elif item_type == "trial":
        score = 50.0
    elif item_type == "preprint":
        score = {"medrxiv": 54.0, "biorxiv": 50.0, "arxiv": 43.0}.get(source, 48.0)
    else:
        score = 55.0
    return round(clamp(score), 1)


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
    published = item.get("published_at")
    age_h = max(0.0, hours_since(published, now))
    novelty = clamp(100.0 - age_h * 1.45, 12, 100)
    study_type = detect_study_type(title, abstract, meta, item_type)
    # Selection score is independent of wall-clock time so a routine refresh
    # with unchanged records does not churn scores or retrigger client swaps.
    # Freshness still gates eligibility and drives the heat index.
    editorial = clamp(0.60 * relevance + 0.40 * evidence)
    clinical_anchor = has_clinical_anchor(f"{title}\n{abstract}")
    is_commentary = item_type == "paper" and any(p.lower() in COMMENTARY_TYPES for p in (meta.get("publication_types") or []))
    fresh_featured = age_h <= 14 * 24 and relevance >= 52 and evidence >= 60 and editorial >= 71.0 and not is_commentary and (item_type != "preprint" or clinical_anchor)
    # Very recent, highly relevant preprints/trials can enter the brief without
    # pretending that they are peer-reviewed results.
    if item_type in ("preprint", "trial") and age_h <= 7 * 24 and relevance >= 68 and editorial >= 67.0 and (item_type == "trial" or clinical_anchor):
        fresh_featured = True
    source_count = int(item.get("source_count") or len(item.get("sources") or []) or 1)
    evidence_bonus = {"trial": 0.0, "preprint": -2.0, "news": 0.0}.get(item_type, 4.0)
    heat_base = clamp(0.56 * evidence + 0.4 * relevance + 7.0 * max(0, source_count - 1) + evidence_bonus, 10, 112)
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
        bits.append(f"已由 {source_count} 个来源相互印证")
    bits.append("指数随发表时间和证据强度衰减")
    return "；".join(bits) + "。"


def build_reading_cue(item: dict[str, Any], track: dict[str, Any], methods: list[str], study_type: str) -> str:
    item_type = item.get("item_type", "paper")
    methods_text = "、".join(methods[:3]) if methods else "数据驱动模型"
    date_text = (item.get("published_at") or "")[:10] or "近期"
    if item_type == "trial":
        status = {"RECRUITING": "招募中", "ACTIVE_NOT_RECRUITING": "进行中、暂不招募", "NOT_YET_RECRUITING": "尚未开始招募", "ENROLLING_BY_INVITATION": "邀请入组"}.get(
            (item.get("meta") or {}).get("status", ""), "在研"
        )
        conditions = "、".join((item.get("meta") or {}).get("conditions") or []) or "相关疾病"
        sponsor = (item.get("meta") or {}).get("sponsor") or "登记机构"
        return (
            f"这是登记在 ClinicalTrials.gov 的{status}项目，由{sponsor}发起，面向{conditions}。"
            f"登记信息把它归入「{track['name']}」；方法线索包括{methods_text}。"
            "在研登记不等于疗效证据，可继续核对研究设计、入组标准与预计完成时间。"
        )
    if item_type == "preprint":
        caveat = "本条为预印本，尚未经同行评议；阅读时请重点核对样本来源、对照设置与外部验证。"
    elif item_type == "news":
        caveat = "这是公开新闻或机构动态，适合作为线索，不等同于原始研究证据。"
    else:
        caveat = "阅读原文时可重点核对研究设计、样本来源、外部验证与适用人群。"
    return (
        f"{date_text} 收录的「{track['name']}」方向记录，设计线索为{study_type}。"
        f"研究涉及{methods_text}，可与下方摘要结论句和原文对照阅读。{caveat}"
    )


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
