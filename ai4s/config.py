from __future__ import annotations

import json
import hashlib
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
WEB_DIR = ROOT / "web"

SITE_NAME = "AI4S Medicine"
SITE_SHORT = "AI4S Medicine"
TAGLINE = "整理公开文献、预印本、在研试验与机构动态，追踪医学与临床研究中的 AI 进展。"
GITHUB_REPO = "ForrestGump618/ai4s-medicine-hot"
SITE_URL = os.environ.get(
    "AI4S_SITE_URL", "https://forrestgump618.github.io/ai4s-medicine-hot/"
).rstrip("/") + "/"
VERSION = "1.0.0"
USER_AGENT = (
    "AI4S-Medicine-Radar/1.0 (static academic metadata monitor; "
    f"{SITE_URL})"
)

# Beijing has no daylight-saving transitions, so a fixed offset keeps the build
# independent of the IANA tzdata package on Windows and minimal Linux containers.
BEIJING = timezone(timedelta(hours=8))
UTC = timezone.utc

DEFAULT_GITHUB_PAGES = SITE_URL


def now_utc() -> datetime:
    return datetime.now(UTC).replace(microsecond=0)


def iso(dt: datetime | None) -> str | None:
    if dt is None:
        return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=UTC)
    return dt.astimezone(UTC).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def parse_iso(value: str | None) -> datetime | None:
    if not value:
        return None
    try:
        return datetime.fromisoformat(str(value).replace("Z", "+00:00")).astimezone(UTC)
    except (ValueError, TypeError):
        return None


def local_dt(dt: datetime) -> datetime:
    return dt.astimezone(BEIJING)


def content_version(items: list[dict[str, Any]], digest: dict[str, Any] | None = None) -> str:
    """Stable content-addressed data version (no date prefix).

    The version changes only when public records, scores, translations or the
    daily digest actually change, so quiet refreshes never trigger a redeploy.
    """
    digest = digest or {}
    material = json.dumps({
        "items": [
            [
                x.get("id"), x.get("title"), x.get("title_zh") or "",
                hashlib.sha1((x.get("summary_zh") or "").encode("utf-8")).hexdigest()[:8],
                x.get("published_at"), x.get("first_seen_at"), bool(x.get("featured")),
                x.get("editorial_score"), x.get("topic_id"), x.get("source_count"),
                x.get("doi"), x.get("pmid"), x.get("url"), x.get("related_versions"),
                [(ref.get("source"), ref.get("url")) for ref in x.get("sources") or []],
                hashlib.sha1((x.get("abstract") or "").encode("utf-8")).hexdigest()[:8],
            ]
            for x in items
        ],
        "digest_ids": [x.get("id") for x in digest.get("items") or []],
        "digest_headline": digest.get("headline"),
        "digest_overview": digest.get("overview"),
    }, ensure_ascii=False, sort_keys=True)
    return "v2-" + hashlib.sha1(material.encode("utf-8")).hexdigest()[:12]


def day_str(dt: datetime) -> str:
    return local_dt(dt).strftime("%Y-%m-%d")


def compact_time(dt: datetime) -> str:
    return local_dt(dt).strftime("%Y%m%dT%H%M%S")


def display_date(dt: datetime) -> str:
    return local_dt(dt).strftime("%Y-%m-%d")


def hours_since(dt: datetime | str | None, now: datetime) -> float:
    if isinstance(dt, str):
        dt = parse_iso(dt)
    if dt is None:
        return 24 * 30.0
    return (now - dt.astimezone(UTC)).total_seconds() / 3600.0


def read_json(path: Path, default: Any = None) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError, OSError):
        return default


def write_json(path: Path, data: Any, *, indent: int | None = None) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(data, ensure_ascii=False, indent=indent, separators=None if indent else (",", ":"))
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(text + "\n", encoding="utf-8")
    os.replace(tmp, path)


def clamp(value: float, lo: float = 0.0, hi: float = 100.0) -> float:
    return max(lo, min(hi, value))
