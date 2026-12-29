"""Fail over degraded journal subscriptions to independent, bounded ISSN searches."""
from __future__ import annotations

import json
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timedelta
from pathlib import Path

import requests

from ..config import USER_AGENT, iso, parse_iso
from .europepmc import API, EuropePMCAdapter

# Matched to journalInfo.journal (print/electronic ISSN). Never use a
# publisher name, substring or publisher-level domain to attribute a row.
JOURNAL_IDS = json.loads(Path(__file__).with_name("journal_issn.json").read_text(encoding="utf-8"))
TERMS = ("artificial intelligence", "machine learning", "deep learning", "large language model",
         "foundation model", "neural network", "radiomics", "generative AI", "digital twin", "LLM")
BATCH_SIZE = 9


def _query(ids: list[str], now: datetime):
    start = now.date() - timedelta(days=21)
    issns = " OR ".join(f'ISSN:"{JOURNAL_IDS[key]}"' for key in ids)
    terms = " OR ".join(f'TITLE_ABS:"{term}"' for term in TERMS)
    query = f"({issns}) AND FIRST_PDATE:[{start} TO {now.date()}] AND ({terms})"
    # A bounded secondary path: no nested retries when the index is unavailable.
    response = requests.get(API, params={"query": query, "format": "json", "pageSize": 200, "resultType": "core"},
                            timeout=(4, 14), headers={"User-Agent": USER_AGENT})
    response.raise_for_status()
    data = response.json()
    items = EuropePMCAdapter().records(data, now)
    complete = data["hitCount"] == len(data["resultList"]["result"])
    grouped = {key: [] for key in ids}
    by_issn = {JOURNAL_IDS[key]: key for key in ids}
    for item in items:
        key = next((by_issn[i] for i in item["meta"]["issn"] if i in by_issn), None)
        if not key or item["item_type"] != "paper":
            continue
        item.update(source=key, source_name=f"{item['venue']} · Europe PMC", retrieved_via="europepmc")
        grouped[key].append(item)
    return grouped, complete


def recover_journals(now, run_info, previous):
    """Track secondary checks separately. Never reset the primary retry clock."""
    due = []
    for key in JOURNAL_IDS:
        info = run_info.get(key)
        if not info or info["status"] != "degraded":
            continue
        prev = previous.get(key, {}).get("fallback") or {}
        last = parse_iso(prev.get("checked_at"))
        interval = 45 if prev.get("status") == "error" else 120
        if last and now - last < timedelta(minutes=interval):
            info["fallback"] = prev
        else:
            due.append(key)
    rows = []
    if not due:
        return rows
    with ThreadPoolExecutor(max_workers=2, thread_name_prefix="journal-index") as pool:
        batches = [due[i:i + BATCH_SIZE] for i in range(0, len(due), BATCH_SIZE)]
        tasks = {pool.submit(_query, batch, now): batch for batch in batches}
        for task in as_completed(tasks):
            try:
                grouped, complete = task.result()
                error = None
            except Exception as exc:
                grouped, complete, error = {}, False, type(exc).__name__
            for key in tasks[task]:
                matches = grouped.get(key, [])
                status = "error" if error else "partial" if not complete else "ok" if matches else "empty"
                run_info[key]["fallback"] = {
                    "provider": "Europe PMC", "issn": JOURNAL_IDS[key], "status": status,
                    "checked_at": iso(now), "fetched": len(matches), "error": error,
                }
                rows.extend(matches)
    return rows
