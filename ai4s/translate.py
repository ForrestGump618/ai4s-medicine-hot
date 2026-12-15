"""Optional DeepSeek translation enrichment for titles and short summaries.

The API key is read only from the environment (GitHub Actions secret), never
from the repository. Translations are cached by content hash in
archive/translations.json so unchanged items are never billed twice.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import requests

from .config import read_json, write_json


def _hash(item: dict[str, Any]) -> str:
    material = f"{item.get('title') or ''}\n{item.get('abstract') or ''}"
    return hashlib.sha1(material.encode("utf-8")).hexdigest()[:16]


def _parse_json_content(text: str) -> Any:
    value = (text or "").strip()
    value = re.sub(r"^```(?:json)?\s*", "", value)
    value = re.sub(r"\s*```$", "", value)
    return json.loads(value)


def _call_deepseek(api_key: str, base_url: str, model: str, batch: list[dict[str, Any]]) -> dict[str, dict[str, str]]:
    system = (
        "你是严谨的生物医学 AI 编辑。把给定英文标题和摘要翻译成简体中文，忠实于原意，不要添加原文没有的结论。"
        "标题翻译不超过 60 个汉字；summary_zh 用 2 句中文概括研究/资讯要点，不超过 140 个汉字。"
        "只输出 JSON：{\"items\":[{\"id\":\"原样返回\",\"title_zh\":\"...\",\"summary_zh\":\"...\"}]}。"
    )
    payload_items = [
        {"id": x["id"], "title": x.get("title") or "", "abstract": (x.get("abstract") or "")[:1400]}
        for x in batch
    ]
    endpoint = base_url.rstrip("/") + "/chat/completions"
    response = requests.post(
        endpoint,
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
        json={
            "model": model, "temperature": 0.1, "max_tokens": 2400,
            "response_format": {"type": "json_object"},
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": json.dumps({"items": payload_items}, ensure_ascii=False)},
            ],
        },
        timeout=(12, 110),
    )
    if response.status_code != 200:
        raise RuntimeError(f"DeepSeek HTTP {response.status_code}")
    content = ((response.json().get("choices") or [{}])[0].get("message") or {}).get("content") or ""
    parsed = _parse_json_content(content)
    out: dict[str, dict[str, str]] = {}
    for row in parsed.get("items") or []:
        iid = str(row.get("id") or "")
        title_zh = str(row.get("title_zh") or "").strip()
        summary_zh = str(row.get("summary_zh") or "").strip()
        if iid and title_zh:
            out[iid] = {"title_zh": title_zh[:160], "summary_zh": summary_zh[:400]}
    return out


def translate_and_attach(data: dict[str, Any], archive_dir: Path) -> int:
    """Attach cached translations and translate a bounded batch of new items.

    Returns the number of items carrying a translation. Never raises on API
    failure: collection and publication must continue with English originals.
    """
    key = (os.getenv("DEEPSEEK_API_KEY") or "").strip()
    model = (os.getenv("DEEPSEEK_MODEL") or "deepseek-flash").strip()
    base_url = (os.getenv("DEEPSEEK_BASE_URL") or "https://api.deepseek.com").strip()
    try:
        limit = max(0, int(os.getenv("DEEPSEEK_TRANSLATE_LIMIT") or "12"))
    except ValueError:
        limit = 12
    cache_path = archive_dir / "translations.json"
    if not key:
        # Still attach already-cached translations even when the key is rotated.
        cached_doc = read_json(cache_path, {"items": {}}) if cache_path.exists() else {"items": {}}
    else:
        cached_doc = read_json(cache_path, {"items": {}}) if cache_path.exists() else {"items": {}}
    cache = cached_doc.get("items") if isinstance(cached_doc, dict) else {}
    if not isinstance(cache, dict):
        cache = {}
    items = data.get("items") or []
    attached = 0
    candidates: list[dict[str, Any]] = []
    for item in items:
        digest = _hash(item)
        record = cache.get(item.get("id"))
        if isinstance(record, dict) and record.get("hash") == digest and record.get("title_zh"):
            item["title_zh"] = record["title_zh"]
            item["summary_zh"] = record.get("summary_zh") or ""
            item["translation"] = {"provider": record.get("provider") or "deepseek", "model": record.get("model") or "", "lang": "zh-CN"}
            attached += 1
        else:
            candidates.append(item)
    translated_new = 0
    if key and limit > 0 and candidates:
        # Prioritise curated research and fresh records; keep batches small to
        # stay within GitHub Actions runtime and per-run cost limits.
        order = {"paper": 0, "preprint": 1, "news": 2, "trial": 3, "repository": 4}
        candidates.sort(key=lambda x: x.get("published_at") or "", reverse=True)
        candidates.sort(key=lambda x: (0 if x.get("featured") else 1, order.get(x.get("item_type"), 9)))
        chosen = candidates[:limit]
        for start in range(0, len(chosen), 5):
            batch = chosen[start:start + 5]
            try:
                result = _call_deepseek(key, base_url, model, batch)
            except Exception as exc:
                print(f"[ai4s] translation batch skipped: {type(exc).__name__}", flush=True)
                break
            for item in batch:
                row = result.get(item.get("id"))
                if not row:
                    continue
                record = {
                    "hash": _hash(item), "title_zh": row["title_zh"], "summary_zh": row.get("summary_zh") or "",
                    "provider": "deepseek", "model": model, "translated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                }
                cache[item["id"]] = record
                item["title_zh"] = record["title_zh"]
                item["summary_zh"] = record["summary_zh"]
                item["translation"] = {"provider": "deepseek", "model": model, "lang": "zh-CN"}
                attached += 1
                translated_new += 1
            write_json(cache_path, {"version": 1, "updated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "items": cache})
        if translated_new:
            print(f"[ai4s] translations: {translated_new} new, {attached} attached", flush=True)
    if attached:
        data["meta"].setdefault("stats", {})["translated"] = attached
        # Translation availability changes the public JSON, so make clients
        # notice the new snapshot without changing other scoring semantics.
        pair_hash = hashlib.sha1(json.dumps([
            [x.get("id"), x.get("title_zh") or ""] for x in items if x.get("title_zh")
        ], ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()[:10]
        old_version = str(data["meta"]["site"].get("data_version") or "")
        day_prefix = old_version.split("-")[0] if "-" in old_version else datetime.now().strftime("%Y%m%d")
        data["meta"]["site"]["data_version"] = f"{day_prefix}-{pair_hash}"
        data["meta"]["site"]["translated"] = attached
    return attached
