from __future__ import annotations

import hashlib
from collections import Counter, defaultdict
import json
import re
import time
import traceback
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timedelta
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any

from .config import (
    BEIJING, SITE_NAME, SITE_SHORT, SITE_URL, TAGLINE, VERSION, compact_time, content_version, day_str, hours_since, iso,
    local_dt, now_utc, parse_iso, read_json, write_json,
)
from .hotscore import _identifiers, _normalize_doi
from .digest import build_digest, digest_index
from .scoring import (
    DATA_REPOSITORY_HOSTS, PREPRINT_HOSTS, enrich_item, has_ai, has_clinical_anchor, has_frontier_ai, is_broad_low_value_review,
    has_primary_research_signal, is_low_value_title, is_medical, is_non_research_item, is_non_research_title, in_research_scope, venue_tier,
)
from .sources import ADAPTERS, SOURCE_CATALOG
from .sources.journal_recovery import recover_journals
from .taxonomy import LAYERS, TRACK_BY_ID, TRACKS

SOURCE_PRIORITY = {
    "crossref_clinical": 85, "crossref_informatics": 85, "crossref_nature": 85,
    "pubmed": 100, "nature_medicine": 96, "nature_biotech": 95, "npj_digital_medicine": 94,
    "nature_biomedical_engineering": 95, "nature_machine_intelligence": 95,
    "europepmc": 92, "openalex": 86, "fda_press": 91, "who_news": 88, "statnews": 80, "medicalxpress": 76,
    "github_repos": 78, "microsoft_research_blog": 84, "huggingface_blog": 82, "openai_news": 81,
    "openalex_conferences": 90, "deepmind_blog": 85, "google_research_blog": 83,
    "qbitai": 82, "bair_blog": 84, "ars_ai": 78, "verge_ai": 77,
    "techcrunch_ai": 76, "the_decoder": 75, "science_news": 86,
    "nvidia_blog": 78, "aws_ml": 78, "github_ai": 78, "mistral_news": 82,
    "mit_tech_review_ai": 80, "simon_willison": 78, "import_ai": 80, "latent_space": 79,
    "nature_main": 90, "nature_methods": 89, "nature_genetics": 89, "nature_neuroscience": 88,
    "nature_chemical_biology": 86, "science_main": 90, "nejm": 91, "lancet_digital_health": 88,
    "nature_communications": 84, "nature_computational_science": 86, "communications_biology": 83,
    "elife": 85, "plos_computational_biology": 82, "plos_biology": 82,
    "biorxiv_bioinformatics": 80, "biorxiv_synthetic_biology": 79, "biorxiv_neuroscience": 78,
    "biorxiv_genomics": 80, "biorxiv_systems_biology": 79, "biorxiv_cell_biology": 79,
    "biorxiv_immunology": 78, "biorxiv_cancer_biology": 79, "medrxiv_health_informatics": 80,
    "sciencedaily_biochemistry": 82, "endpoints_news": 82, "gen_news": 80, "biopharma_dive": 80,
    "the_scientist": 82, "mit_tech_review_biotech": 82,
    "wechat_jiqizhixin": 84, "wechat_qbitai": 83, "wechat_aiera": 82, "wechat_paperweekly": 83,
    "wechat_swarma": 82, "wechat_cv": 82, "wechat_xiaoyao": 80,
    "wechat_tencent_tech": 82, "wechat_bytedance_tech": 82, "wechat_alibaba_tech": 81,
    "wechat_xiaomi_tech": 81, "wechat_datawhale": 80, "wechat_shanghai_device": 84,
    "wechat_aspirin": 80, "wechat_cardio": 80,
    "astrazeneca_news": 84, "prn_health_news": 80, "mhra_news": 86,
    "pharmatimes_news": 79, "pbr_pharma_news": 78, "labiotech_news": 79,
    "trialsite_news": 77, "stat_first_opinion": 78,
    "clinicaltrials": 84, "medrxiv": 74, "biorxiv": 70, "arxiv": 60,
}
TRUSTED_NEWS_SOURCES = {
    "who_news", "fda_press", "statnews", "medicalxpress", "microsoft_research_blog", "huggingface_blog", "openai_news",
    "deepmind_blog", "google_research_blog",
    "qbitai", "bair_blog", "ars_ai", "verge_ai", "techcrunch_ai", "the_decoder", "science_news",
    "nvidia_blog", "aws_ml", "github_ai", "mistral_news", "mit_tech_review_ai", "simon_willison", "import_ai", "latent_space",
    "sciencedaily_biochemistry", "endpoints_news", "gen_news", "biopharma_dive", "the_scientist", "mit_tech_review_biotech",
    "wechat_jiqizhixin", "wechat_qbitai", "wechat_aiera", "wechat_paperweekly", "wechat_swarma", "wechat_cv", "wechat_xiaoyao",
    "wechat_tencent_tech", "wechat_bytedance_tech", "wechat_alibaba_tech", "wechat_xiaomi_tech", "wechat_datawhale",
    "wechat_shanghai_device", "wechat_aspirin", "wechat_cardio",
    "astrazeneca_news", "prn_health_news", "mhra_news", "pharmatimes_news",
    "pbr_pharma_news", "labiotech_news", "trialsite_news", "stat_first_opinion",
}
INDUSTRY_NEWS_SOURCES = {
    "astrazeneca_news", "prn_health_news", "mhra_news", "pharmatimes_news",
    "pbr_pharma_news", "labiotech_news", "trialsite_news", "stat_first_opinion",
}
WECHAT_MEDICAL_SOURCES = {"wechat_shanghai_device", "wechat_aspirin", "wechat_cardio"}
NEWS_NOISE_TITLE = re.compile(
    r"\b(?:acquires?|acquisition|subscriptions?|pricing|funding|raises?|valuation|marketing|sales|retail|e-?commerce|advertis\w*)\b",
    re.IGNORECASE,
)


def normalise_title(title: str) -> str:
    return re.sub(r"[^0-9a-z\u4e00-\u9fff]+", " ", (title or "").lower()).strip()


def title_digest(title: str) -> str:
    return hashlib.sha1(normalise_title(title).encode("utf-8")).hexdigest()


def make_id(key: str, prefix: str = "m") -> str:
    return prefix + hashlib.sha1(key.encode("utf-8")).hexdigest()[:12]


def source_ref(item: dict[str, Any]) -> dict[str, Any]:
    return {
        "source": item.get("source"), "source_name": item.get("source_name"),
        "external_id": item.get("external_id"), "url": item.get("url"), "type": item.get("item_type"),
        "doi": item.get("doi"), "published_at": item.get("published_at"),
        "retrieved_via": item.get("retrieved_via"),
    }


def _author(item: dict[str, Any]) -> str:
    author = str((item.get("authors") or [""])[0]).strip().lower()
    if "," in author:
        author = author.split(",")[0]
    parts = author.split()
    if not parts:
        return ""
    return parts[0] if len(parts[-1].rstrip(".")) == 1 else parts[-1]


def _versions(item: dict[str, Any]) -> list[dict[str, str]]:
    """Keep DOI relations deposited by the source, independent of hot ranking."""
    meta = item.get("meta") or {}
    links = list(item.get("related_versions") or [])
    if meta.get("published_doi"):
        links.append({"type": "paper", "doi": meta["published_doi"], "source": item.get("source")})
    for doi in meta.get("preprint_dois") or []:
        links.append({"type": "preprint", "doi": doi, "source": item.get("source")})
    unique = {}
    for link in links:
        doi = _normalize_doi(link.get("doi"))
        if re.fullmatch(r"10\.\d{4,9}/[^\s]+", doi) and doi != item.get("doi"):
            unique[doi] = {**link, "doi": doi}
    return [unique[k] for k in sorted(unique)]


def merge_items(raw_items: list[dict[str, Any]]) -> list[dict[str, Any]]:
    entries: dict[str, dict[str, Any]] = {}
    aliases = defaultdict(list)
    # Keep previously public IDs stable and resolve richer records first,
    # irrespective of the order in which concurrent fetches finished.
    ordered = sorted(raw_items, key=lambda x: (
        not bool(x.get("id")), -SOURCE_PRIORITY.get(x.get("source"), 50),
        x.get("source") or "", str(x.get("external_id") or x.get("url") or ""),
    ))
    for raw in ordered:
        if not raw.get("title") or not raw.get("url"):
            continue
        if is_non_research_title(raw["title"]) or is_non_research_item(raw):
            continue
        item = dict(raw)
        venue_url = f"{item.get('venue') or ''} {item['url']}".lower()
        if any(host in venue_url for host in DATA_REPOSITORY_HOSTS):
            continue
        if item.get("item_type") == "paper" and any(host in venue_url for host in PREPRINT_HOSTS):
            item["item_type"] = "preprint"
            item["meta"] = {**(item.get("meta") or {}), "publication_types": []}
        item["abstract"] = item.get("abstract") or ""
        item["authors"] = item.get("authors") or []
        item["meta"] = item.get("meta") or {}
        kind = item.get("item_type")
        ids = _identifiers(item)
        if item.get("doi"):
            item["doi"] = ids.get("doi")
        if ids.get("arxiv"):
            item["arxiv_id"] = ids["arxiv"]
        if ids.get("pmid"):
            item["pmid"] = ids["pmid"]
        if kind == "trial":
            item["nct_id"] = ids.get("nct") or str(item.get("external_id") or item["url"]).upper()
            key = "trial:" + item["nct_id"]
            candidate_keys = [key]
            item["title_hash"] = ""
        else:
            th = title_digest(item["title"])
            item["title_hash"] = th
            key = "t:" + th
            candidate_keys = []
            if kind in {"preprint", "paper"}:
                candidate_keys = [f"{k}:{ids[k]}" for k in ("doi", "pmid", "arxiv") if ids.get(k)]
            candidate_keys += [f"{kind}-url:{item['url']}", f"{kind}-{key}"]
            year = str(item.get("published_at") or "")[:4]
            author = _author(item)
            if author and year and kind in {"preprint", "paper"}:
                candidate_keys.append(f"author:{kind}:{year}:{author}")
        iid = None
        for alias in candidate_keys:
            for candidate in aliases.get(alias, []):
                other = entries[candidate]
                if any(item.get(k) and other.get(k) and item[k] != other[k]
                       for k in ("doi", "pmid", "arxiv_id", "nct_id")):
                    continue
                if alias.startswith("author:"):
                    a, b = normalise_title(item["title"]), normalise_title(other["title"])
                    if min(len(a), len(b)) < 45 or re.findall(r"\d+", a) != re.findall(r"\d+", b):
                        continue
                    if SequenceMatcher(None, a, b).ratio() < 0.96:
                        continue
                iid = candidate
                break
            if iid:
                break
        if not iid:
            iid = item.get("id") or make_id(key, "t" if kind == "trial" else "m")
            if iid in entries:
                iid = make_id(f"{kind}:{key}:{candidate_keys[0]}:{item['url']}")
        for alias in candidate_keys:
            if iid not in aliases[alias]:
                aliases[alias].append(iid)
        item["id"] = iid
        prev = entries.get(iid) or {}
        item["_priority"] = SOURCE_PRIORITY.get(item.get("source"), 50)
        # Prefer published records, then trusted indexes, then newest revisions.
        def rank(row):
            revision = str((row.get("meta") or {}).get("version") or 0)
            return (row.get("item_type") == "paper", row.get("_priority", 0),
                    row.get("published_at") or "", int(revision) if revision.isdigit() else 0,
                    len(row.get("abstract") or ""))
        primary, extra = (item, prev) if rank(item) >= rank(prev) else (prev, item)
        for field in ("doi", "pmid", "arxiv_id", "nct_id", "abstract", "authors"):
            if not primary.get(field) and extra.get(field):
                primary[field] = extra[field]
        refs = {}
        for src in [*(prev.get("sources") or []), *(raw.get("sources") or []), source_ref(item)]:
            ref_key = (src.get("source"), src.get("external_id") or src.get("url"))
            refs[ref_key] = src
        primary["sources"] = sorted(refs.values(), key=lambda r: (r.get("source") or "", str(r.get("external_id") or "")))
        primary["source_count"] = len(refs)
        primary["related_versions"] = _versions({**primary, "related_versions": [
            *_versions(prev), *_versions(item)]})
        entries[iid] = primary
    return list(entries.values())


def fetch_all(now: datetime, *, max_workers: int = 8, verbose: bool = True, previous_health: dict[str, Any] | None = None) -> tuple[list[dict[str, Any]], dict[str, dict[str, Any]]]:
    raw: list[dict[str, Any]] = []
    run_info: dict[str, dict[str, Any]] = {}
    previous_by_id = {x.get("id"): x for x in (previous_health or {}).get("sources", []) if isinstance(x, dict)}
    pending_adapters = []
    for adapter in ADAPTERS:
        prev = previous_by_id.get(adapter.source_id, {})
        until = parse_iso(prev.get("quarantine_until"))
        if until and until > now:
            run_info[adapter.source_id] = {
                "status": "degraded", "skipped": True, "fetched": 0, "error": prev.get("error") or "temporarily degraded; auto-retry scheduled",
                "duration_ms": 0, "consecutive_failures": int(prev.get("consecutive_failures") or 1),
                "quarantine_until": iso(until),
            }
            if verbose:
                print(f"  [degraded] {adapter.source_id}: cooling down until {iso(until)} (using carried-forward records)", flush=True)
        else:
            interval = int(getattr(adapter, "interval_minutes", 0) or 0)
            due = True
            if interval > 0:
                last_attempt = parse_iso(prev.get("last_attempt_at"))
                if prev.get("status") == "degraded":
                    until_probe = parse_iso(prev.get("quarantine_until"))
                    due = True if not until_probe or until_probe <= now else False
                elif not last_attempt and adapter.source_id.startswith(("jmir_", "crossref_")):
                    # First refresh after enabling these 11 curated sources.
                    due = True
                elif last_attempt:
                    due = (now - last_attempt).total_seconds() >= max(0, interval * 60 - 300)
                else:
                    # Warm up newly added catalog feeds in staggered batches;
                    # after the first pass each feed is due at its own cadence.
                    slots = max(1, min(8, interval // 5))
                    phase = int(hashlib.sha1(adapter.source_id.encode("utf-8")).hexdigest()[:8], 16) % slots
                    due = (int(now.timestamp()) // 300) % slots == phase
            if not due:
                prev_status = prev.get("status") or "pending"
                run_info[adapter.source_id] = {
                    "status": prev_status, "fetched": 0, "error": prev.get("error") if prev_status not in ("ok", "pending") else "",
                    "duration_ms": 0, "skipped": True,
                    "consecutive_failures": int(prev.get("consecutive_failures") or 0),
                    "quarantine_until": prev.get("quarantine_until") or "",
                    "last_attempt_at": prev.get("last_attempt_at") or "",
                }
                continue
            pending_adapters.append(adapter)
    started = time.monotonic()
    with ThreadPoolExecutor(max_workers=max_workers, thread_name_prefix="ai4s-fetch") as pool:
        adapter_started = {a.source_id: time.monotonic() for a in pending_adapters}
        futures = {pool.submit(a.fetch, now): a for a in pending_adapters}
        for fut in as_completed(futures):
            adapter = futures[fut]
            # Measure from submission, not from as_completed(): otherwise every
            # healthy source reports ~0 ms and slow feeds are indistinguishable.
            duration_ms = int((time.monotonic() - adapter_started.get(adapter.source_id, started)) * 1000)
            try:
                fetched = fut.result()
                run_info[adapter.source_id] = {
                    "status": "ok", "fetched": len(fetched), "error": "", "duration_ms": duration_ms,
                    "consecutive_failures": 0, "quarantine_until": "",
                }
                raw.extend(fetched)
                if verbose:
                    print(f"  [ok] {adapter.source_id}: {len(fetched)} relevant records", flush=True)
            except Exception as exc:  # isolate failures: one bad feed never blocks the others
                detail = f"{type(exc).__name__}: {exc}"
                prev = previous_by_id.get(adapter.source_id, {})
                failures = int(prev.get("consecutive_failures") or 0) + 1
                hard_failure = bool(re.search(r"\b(?:401|403|404|410)\b", detail)) or "Forbidden" in detail
                # A failed upstream is isolated immediately: existing records
                # are kept via carry-forward, the source is marked degraded and
                # retried after a cooldown instead of failing the whole run.
                degraded = True
                quarantine_until = iso(now + timedelta(hours=24 if hard_failure else 1))
                status = "degraded"
                run_info[adapter.source_id] = {
                    "status": status, "fetched": 0, "error": detail[:360], "duration_ms": duration_ms,
                    "consecutive_failures": failures, "quarantine_until": quarantine_until,
                }
                if verbose:
                    tag = "[degraded]" if degraded else "[!!]"
                    print(f"  {tag} {adapter.source_id}: {detail[:240]}" + (f" (retry after {quarantine_until})" if degraded else ""), flush=True)
    fallback_rows = recover_journals(now, run_info, previous_by_id)
    raw.extend(fallback_rows)
    if verbose and fallback_rows:
        print(f"  [fallback] Europe PMC: {len(fallback_rows)} journal candidates", flush=True)
    return raw, run_info


def _source_health(run_info: dict[str, dict[str, Any]], previous: dict[str, Any], now: datetime) -> list[dict[str, Any]]:
    now_s = iso(now)
    previous_by_id = {x.get("id"): x for x in previous.get("sources", []) if isinstance(x, dict)} if isinstance(previous, dict) else {}
    health: list[dict[str, Any]] = []
    for meta in SOURCE_CATALOG.values():
        prev = previous_by_id.get(meta["id"], {})
        info = run_info.get(meta["id"], {"status": "error", "fetched": 0, "error": "no result", "duration_ms": 0})
        ok = info["status"] == "ok"
        health.append({
            **meta, "status": info["status"], "fetched": info["fetched"], "count": info["fetched"],
            "fallback": info.get("fallback"),
            "last_result_count": prev.get("last_result_count", prev.get("fetched")) if info.get("skipped") else info["fetched"],
            "duration_ms": info["duration_ms"], "error": "" if ok else info["error"],
            "consecutive_failures": 0 if ok else int(info.get("consecutive_failures", prev.get("consecutive_failures") or 0)),
            "quarantine_until": "" if ok else (info.get("quarantine_until") or prev.get("quarantine_until") or ""),
            "last_attempt_at": prev.get("last_attempt_at") if info.get("skipped") else now_s,
            "last_success_at": now_s if ok and not info.get("skipped") else prev.get("last_success_at"),
        })
    return health


def load_digest_archive(archive_dir: Path) -> dict[str, dict[str, Any]]:
    out: dict[str, dict[str, Any]] = {}
    digest_dir = archive_dir / "digests"
    if digest_dir.is_dir():
        for path in sorted(digest_dir.glob("*.json")):
            data = read_json(path)
            if isinstance(data, dict) and data.get("date"):
                out[data["date"]] = data
    return out


def digest_signature(d: dict[str, Any]) -> str:
    """Stable identity of a daily brief, ignoring presentation timestamps and decay."""
    return json.dumps(
        {
            "date": d.get("date"), "headline": d.get("headline"), "overview": d.get("overview"),
            "analysis": d.get("analysis"), "new_count": d.get("new_count"), "covered_topics": d.get("covered_topics"),
            "fallback_used": d.get("fallback_used"), "selected_count": d.get("selected_count"),
            "top_topics": d.get("top_topics"), "lead_ids": [x.get("id") for x in d.get("lead") or []],
            "item_ids": [x.get("id") for x in d.get("items") or []], "caveats": d.get("caveats"),
        },
        ensure_ascii=False, sort_keys=True,
    )


def is_blocked_item(item: dict[str, Any]) -> bool:
    """Hard publisher blocklist applied to feeds, carry-forward and archives."""
    source = str(item.get("source") or "").strip().lower()
    if source.startswith(("mdpi_", "frontiers_")):
        return True
    doi = str(item.get("doi") or "").strip().lower().removeprefix("https://doi.org/").removeprefix("http://doi.org/")
    if doi.startswith(("10.3390/", "10.3389/")):
        return True
    meta = item.get("meta") or {}
    parts = [item.get("source_name"), item.get("venue"), item.get("organization"), item.get("url"),
             meta.get("feed_url"), meta.get("homepage"), meta.get("platform")]
    for src in item.get("sources") or []:
        if isinstance(src, dict):
            parts.extend([src.get("source"), src.get("source_name"), src.get("url")])
    blob = " ".join(str(x or "") for x in parts).lower()
    if "mdpi.com" in blob or "frontiersin.org" in blob:
        return True
    source_name = str(item.get("source_name") or "").strip().lower()
    return source_name.startswith("frontiers") or source_name.endswith("· mdpi") or str(meta.get("platform") or "").lower() in ("mdpi", "frontiers")


def build_snapshot(
    now: datetime | None = None,
    *,
    raw_items: list[dict[str, Any]] | None = None,
    run_info: dict[str, dict[str, Any]] | None = None,
    previous_seen: dict[str, Any] | None = None,
    previous_health: dict[str, Any] | None = None,
    digests: dict[str, dict[str, Any]] | None = None,
    verbose: bool = True,
) -> dict[str, Any]:
    now = now or now_utc()
    started_mono = time.monotonic()
    previous_seen = previous_seen or {}
    previous_health = previous_health or {}
    archive = dict(digests or {})
    if raw_items is None:
        raw_items, run_info = fetch_all(now, verbose=verbose, previous_health=previous_health)
    raw_items = [x for x in raw_items if not is_blocked_item(x)]
    run_info = run_info or {}
    merge_t0 = time.monotonic()
    merged = merge_items([x for x in raw_items if in_research_scope(x)])
    seen_old: dict[str, Any] = previous_seen.get("items", {}) if isinstance(previous_seen, dict) else {}
    enriched: list[dict[str, Any]] = []
    for item in merged:
        iid = item["id"]
        old = seen_old.get(iid) or {}
        first_seen = parse_iso(old.get("first_seen")) or now
        if first_seen > now:
            first_seen = now
        item["first_seen_at"] = iso(first_seen)
        item["last_seen_at"] = iso(now)
        item["source_count"] = len(item.get("sources") or [])
        prev_heat = old.get("last_heat")
        try:
            prev_heat = float(prev_heat) if prev_heat is not None else None
        except (TypeError, ValueError):
            prev_heat = None
        enriched.append(enrich_item(item, now=now, first_seen=first_seen, previous_heat=prev_heat))
    # Put freshest publications first; the client also offers sort=heat and
    # filter=featured.
    enriched.sort(key=lambda x: (x.get("published_at") or "", x.get("editorial_score") or 0), reverse=True)
    # Bounded retention keeps carried-forward records from accumulating forever.
    def _within_retention(x: dict[str, Any]) -> bool:
        dt = parse_iso(x.get("published_at"))
        if not dt:
            return False
        if x.get("item_type") == "repository":
            days = 3650
        else:
            days = 180 if x.get("item_type") == "trial" else 75
        return (now - dt) <= timedelta(days=days) and dt <= now + timedelta(days=2)
    enriched = [x for x in enriched if _within_retention(x)]
    before_signal_filter = len(enriched)
    def _admitted(x: dict[str, Any]) -> bool:
        tc = float(x.get("topic_confidence") or 0)
        title = x.get("title") or ""
        abstract = x.get("abstract") or ""
        meta = x.get("meta") or {}
        tier = x.get("venue_tier") or "standard"
        itype = x.get("item_type")
        rel = float(x.get("ai_relevance") or 0)
        ev = float(x.get("evidence_score") or 0)
        if x.get("research_status"):
            return False
        if itype == "news":
            # High-value biomedical AI news/industry blogs only; no generic
            # headlines, opinion pieces or clickbait.
            if x.get("source") in WECHAT_MEDICAL_SOURCES:
                return (
                    x.get("source") in TRUSTED_NEWS_SOURCES and is_medical(f"{title}\n{abstract}")
                    and not is_low_value_title(title) and not NEWS_NOISE_TITLE.search(title)
                )
            if x.get("source") in INDUSTRY_NEWS_SOURCES:
                # Industry/regulatory news is admitted by medical/drug keywords
                # rather than requiring an explicit AI term; it stays `news` and
                # never enters the selected research-paper slots.
                return (
                    is_medical(f"{title}\n{abstract}")
                    and not is_low_value_title(title) and not NEWS_NOISE_TITLE.search(title)
                )
            return (
                x.get("source") in TRUSTED_NEWS_SOURCES and (has_ai(title) or has_ai(abstract)) and tc >= 0.28 and rel >= 48
                and not is_low_value_title(title) and not NEWS_NOISE_TITLE.search(title)
            )
        if itype == "repository":
            return int(meta.get("stars") or 0) >= 20 and not is_low_value_title(title)
        # Opinion, education, nursing/social surveys, mini pilot reports and
        # generic reviews are not the high-signal research this radar curates.
        if is_low_value_title(title):
            if tier == "standard" or itype in ("trial", "preprint"):
                return False
        review_like = bool(x.get("review_type"))
        if itype == "trial":
            return (
                tc >= 0.35 and rel >= 58 and has_ai(title)
                and str(meta.get("study_type") or "").upper() == "INTERVENTIONAL"
                and not is_low_value_title(title)
            )
        if itype == "paper":
            if review_like:
                # Narrative reviews stay out; systematic reviews/meta-analyses
                # qualify only with strong venue + signal + editorial score.
                if x.get("review_type") == "narrative":
                    return tier == "landmark" and rel >= 62 and float(x.get("editorial_score") or 0) >= 68
                return tier in ("landmark", "specialty") and rel >= 62 and float(x.get("editorial_score") or 0) >= 68
            if not has_primary_research_signal(title, abstract, str(x.get("study_type") or "")):
                return False
            if tier == "standard":
                if tc < 0.25 or rel < 48 or ev < 58:
                    return False
                # In ordinary journals, frontier AI methods or a strong study
                # design are required; routine retrospective ML is dropped.
                if not has_frontier_ai(f"{title}\n{abstract}") and ev < 62:
                    return False
            elif tier == "specialty":
                if tc < 0.26 or rel < 46:
                    return False
            elif tc < 0.22:
                return False
            return True
        if itype == "preprint":
            if review_like or is_low_value_title(title) or tc < 0.3:
                return False
            if x.get("source") == "arxiv":
                categories = meta.get("categories") or []
                qbio = any(str(c).startswith("q-bio") for c in categories)
                core = x.get("topic_id") in ("molecular-design", "multiomics-modeling", "autonomous-lab")
                if not core and not has_clinical_anchor(f"{title}\n{abstract}"):
                    return False
                return qbio or (core and rel >= 55 and tc >= 0.4)
            if rel < 44:
                return False
            core = x.get("topic_id") in ("molecular-design", "multiomics-modeling", "autonomous-lab")
            return (core and tc >= 0.45) or rel >= 48
        return False
    enriched = [x for x in enriched if _admitted(x)]
    excluded_low_signal = before_signal_filter - len(enriched)
    enriched = enriched[:900]
    health = _source_health(run_info, previous_health, now)
    counts = Counter()
    for x in enriched:
        counts.update({x.get("source"), *(src.get("source") for src in x.get("sources") or [])})
    for s in health:
        retained = counts[s["id"]]
        s["retained"] = retained
        s["fetched"] = s.get("fetched", s.get("count", 0))
        s["count"] = retained
    errors = [
        {"source": meta["id"], "name": meta["name"], "error": run_info.get(meta["id"], {}).get("error", "")}
        for meta in SOURCE_CATALOG.values()
        if run_info.get(meta["id"], {}).get("status") == "error"
    ]
    errors = [e for e in errors if e["error"]]
    degraded = [
        {"source": meta["id"], "name": meta["name"], "error": run_info.get(meta["id"], {}).get("error", ""),
         "retry_after": run_info.get(meta["id"], {}).get("quarantine_until", "")}
        for meta in SOURCE_CATALOG.values()
        if run_info.get(meta["id"], {}).get("status") == "degraded"
    ]
    ok_count = sum(1 for info in run_info.values() if info.get("status") == "ok" and not info.get("skipped"))
    # Per-source failures are isolated as "degraded" (retained via carry-forward
    # and retried after cooldown). The run only fails when no source succeeded.
    status = "ok" if ok_count > 0 and not errors and not degraded else ("partial" if ok_count > 0 else "failed")
    # If every source failed, preserve any already-published records in the
    # calling layer's output instead of blanking the site. build_snapshot
    # itself is pure; refresh.py enforces the publication safety check.
    digest = build_digest(enriched, now, health)
    previous_today = archive.get(day_str(now))
    if previous_today and digest_signature(previous_today) == digest_signature(digest):
        digest = previous_today
    archive[day_str(now)] = digest
    archive = {k: archive[k] for k in sorted(archive)[-400:]}

    tracks_meta: list[dict[str, Any]] = []
    for tr in TRACKS:
        its = [x for x in enriched if x["topic_id"] == tr["id"]]
        its_sorted = sorted(its, key=lambda x: (x.get("editorial_score") or 0, x.get("heat") or 0), reverse=True)
        local_start = local_dt(now).replace(hour=0, minute=0, second=0, microsecond=0).astimezone(BEIJING)
        todays = [x for x in its if (dt := parse_iso(x.get("first_seen_at"))) and dt >= local_start]
        latest = max(its, key=lambda x: (x.get("published_at") or "", x.get("editorial_score") or 0), default=None)
        tracks_meta.append({
            "id": tr["id"], "num": tr["num"], "layer": tr["layer"], "name": tr["name"], "short": tr["short"],
            "subtitle": tr["subtitle"], "description": tr["description"], "icon": tr["icon"],
            "accent": tr["accent"], "accent2": tr["accent2"],
            "count": len(its), "featured_count": sum(1 for x in its if x.get("featured")),
            "today_count": len(todays), "latest_title": latest.get("title") if latest else None,
            "latest_at": latest.get("published_at") if latest else None,
            "top_ai_method": next((m for x in its_sorted for m in x.get("ai_methods") or [] if m != "人工智能"), None),
        })
    today_items = [x for x in enriched if (parse_iso(x.get("first_seen_at")) or now).astimezone(BEIJING).date() == local_dt(now).date()]
    new_24h = [x for x in enriched if hours_since(parse_iso(x.get("first_seen_at")), now) <= 24]
    digest_index_rows = [digest_index(archive[k]) for k in sorted(archive, reverse=True)]
    stats = {
        "total": len(enriched), "featured": sum(1 for x in enriched if x.get("featured")),
        "today": len(today_items), "new_24h": len(new_24h),
        "topics": 12, "topics_covered": sum(1 for t in tracks_meta if t["count"] > 0),
        "topics_today": sum(1 for t in tracks_meta if t["today_count"] > 0),
        "sources": len(ADAPTERS), "sources_ok": sum(1 for s in health if s["status"] == "ok"),
        "sources_pending": sum(1 for s in health if s["status"] == "pending"),
        "sources_degraded": sum(1 for s in health if s["status"] == "degraded"),
        "sources_fallback": sum(1 for s in health if (s.get("fallback") or {}).get("status") in ("ok", "empty")),
        "sources_fallback_empty": sum(1 for s in health if (s.get("fallback") or {}).get("status") == "empty"),
        "sources_fallback_partial": sum(1 for s in health if (s.get("fallback") or {}).get("status") == "partial"),
        "sources_unavailable": sum(1 for s in health if s["status"] in ("degraded", "error")
                                   and (s.get("fallback") or {}).get("status") not in ("ok", "empty", "partial")),
        "sources_with_data": sum(1 for s in health if s.get("retained", 0) > 0),
        "excluded_low_signal": excluded_low_signal,
        "digests": len(archive), "trials": sum(1 for x in enriched if x.get("item_type") == "trial"),
        "preprints": sum(1 for x in enriched if x.get("item_type") == "preprint"),
        "papers": sum(1 for x in enriched if x.get("item_type") == "paper"),
    }
    data_version = content_version(enriched, digest)
    duration_ms = int((time.monotonic() - started_mono) * 1000)
    run = {
        "status": status, "errors": errors, "duration_ms": duration_ms, "started_at": iso(now),
        "degraded": degraded, "degraded_count": len(degraded),
        "merge_ms": int((time.monotonic() - merge_t0) * 1000),
        "adapters": run_info,
    }
    meta = {
        "site": {
            "name": SITE_NAME, "short_name": SITE_SHORT, "tagline": TAGLINE, "github_repo": "ForrestGump618/ai4s-medicine-hot",
            "site_url": SITE_URL, "version": VERSION, "data_version": data_version,
            "generated_at": iso(now), "generated_at_local": local_dt(now).strftime("%Y-%m-%d %H:%M"), "day": day_str(now),
        },
        "schema": 1,
        "stats": stats, "layers": LAYERS, "tracks": tracks_meta, "source_health": health,
        "latest_digest": digest_index(digest), "latest_run": {k: v for k, v in run.items() if k != "adapters"},
        "methodology": {
            "collection": "公开学术元数据源定时采集；每个来源独立失败，不互相阻塞。",
            "ranking": "规则筛选与排序，非大模型打分、非引用次数、非社交媒体热度。",
            "update_frequency": "后台约每 5 分钟尝试拉取一次；浏览器每分钟检查数据版本，仅在内容变化时静默更新且不打断阅读。",
            "disclaimer": "科研资讯工具，不构成医疗建议；预印本与在研试验不等同于已验证疗效。",
        },
    }
    data = {"meta": meta, "items": enriched, "digest": digest, "digests_index": digest_index_rows, "archive": archive, "health": health, "run": run, "seen": seen_old, "now": now}
    return data


def save_state_and_archive(data: dict[str, Any], *, state_dir: Path, archive_dir: Path, dist_dir: Path, previous_seen: dict[str, Any] | None = None) -> None:
    now: datetime = data["now"]
    now_s = iso(now)
    active_ids = {x["id"] for x in data["items"]}
    old_seen_doc: dict[str, Any] = previous_seen if isinstance(previous_seen, dict) else {}
    old_items: dict[str, Any] = old_seen_doc.get("items", {}) or {}
    new_seen: dict[str, Any] = dict(old_items)
    material_changed = False
    for item in data["items"]:
        if item["id"] not in new_seen:
            new_seen[item["id"]] = {
                "first_seen": item["first_seen_at"], "last_seen": item.get("last_seen_at") or now_s,
                "last_heat": item.get("heat"), "title": (item.get("title") or "")[:180],
            }
            material_changed = True
        # Existing entries stay byte-for-byte stable across no-op refreshes.
        # That keeps seen.json unchanged so CI does not commit every minute.
    # Keep recently disappeared records so they are not labelled "new" if they
    # reappear. Long-term history lives in archive/research_history.json; seen
    # memory is wider than before (2 years / 20k IDs) but still bounded.
    kept: list[tuple[str, str, dict[str, Any]]] = []
    for iid, entry in new_seen.items():
        last_dt = parse_iso(entry.get("last_seen"))
        if iid in active_ids or (last_dt and (now - last_dt) <= timedelta(days=730)):
            kept.append((entry.get("last_seen") or "", iid, entry))
        else:
            material_changed = True
    kept.sort(key=lambda x: x[0], reverse=True)
    new_seen = {iid: entry for _, iid, entry in kept[:20000]}
    if material_changed or old_seen_doc.get("items") != new_seen or not (state_dir / "seen.json").exists():
        write_json(state_dir / "seen.json", {"version": 1, "updated_at": now_s, "items": new_seen})
    write_json(state_dir / "source_health.json", {"updated_at": now_s, "sources": data["health"]})
    heartbeat = {
        "last_run_at": now_s, "last_run_local": local_dt(now).strftime("%Y-%m-%d %H:%M"),
        "status": data["run"]["status"], "duration_ms": data["run"]["duration_ms"],
        "total": len(data["items"]), "featured": data["meta"]["stats"]["featured"],
        "errors": data["run"]["errors"], "digest_date": data["digest"]["date"],
        "data_version": data["meta"]["site"]["data_version"],
    }
    write_json(state_dir / "heartbeat.json", heartbeat, indent=2)
    # Append-only research catalogue: compact metadata is retained even after
    # a study leaves the rolling new-record window. Existing rows stay stable,
    # so no-op refreshes produce no history diff.
    history_path = archive_dir / "research_history.json"
    history_doc = read_json(history_path, {"version": 1, "items": {}})
    history: dict[str, dict[str, Any]] = dict(history_doc.get("items") or {}) if isinstance(history_doc, dict) else {}
    history_changed = False
    for item in data["items"]:
        iid = item["id"]
        row = {
            "id": iid, "title": item.get("title"), "doi": item.get("doi"), "pmid": item.get("pmid"),
            "arxiv_id": item.get("arxiv_id"), "nct_id": item.get("nct_id"), "item_type": item.get("item_type"),
            "venue": item.get("venue"), "published_at": item.get("published_at"), "first_seen_at": item.get("first_seen_at"),
            "topic_id": item.get("topic_id"), "study_type": item.get("study_type"), "source_name": item.get("source_name"),
            "url": item.get("url"),
        }
        old_row = history.get(iid)
        if old_row is None:
            history[iid] = row
            history_changed = True
        elif any(old_row.get(k) != row.get(k) for k in ("topic_id", "study_type", "doi", "pmid", "nct_id", "arxiv_id", "title")):
            history[iid] = {**old_row, **row}
            history_changed = True
    if history_changed or not history_path.exists():
        write_json(history_path, {"version": 1, "updated_at": now_s, "items": history})
    archive = data.get("archive") or {data["digest"]["date"]: data["digest"]}
    recent = sorted(archive)[-120:]
    for day in recent:
        write_json(archive_dir / "digests" / f"{day}.json", archive[day])
        write_json(dist_dir / "data" / "digests" / f"{day}.json", archive[day])


def previous_items_from_dist(dist_dir: Path) -> list[dict[str, Any]]:
    data = read_json(dist_dir / "data" / "items.json", [])
    return data if isinstance(data, list) else []
