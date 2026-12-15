"""WeChat official-account articles via the public Wechat2RSS mirror feeds.

Wechat2RSS (https://wechat2rss.xlab.app) exposes public RSS for a limited set
of accounts. We read only those public feeds, never mp.weixin.qq.com directly,
and keep provenance pointing at each original article URL.
"""
from __future__ import annotations

import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from typing import Any

from ..config import iso
from ..scoring import has_ai, is_medical, is_research_context
from .base import BaseAdapter, clean_multiline, clean_text
from .journals import local, parse_feed_date


class WeChatRSSAdapter(BaseAdapter):
    source_kind = "wechat_mp"
    item_type = "news"

    def __init__(self, source_id: str, display_name: str, feed_url: str, *, account: str, max_items: int = 6, require_ai: bool = True):
        self.source_id = source_id
        self.source_name = display_name
        self.feed_url = feed_url
        self.account = account
        self.max_items = max_items
        self.require_ai = require_ai
        self.homepage = "https://wechat2rss.xlab.app/list/all/"

    def collect(self, session, now: datetime) -> list[dict[str, Any]]:
        response = session.get(
            self.feed_url, timeout=(8, 25),
            headers={"User-Agent": "Mozilla/5.0 (compatible; AI4SMedicine/1.0)", "Accept": "application/rss+xml, application/xml, text/xml, */*"},
        )
        response.raise_for_status()
        try:
            root = ET.fromstring(response.content)
        except ET.ParseError:
            text = response.content.decode("utf-8", errors="replace")
            root = ET.fromstring(text)
        rows: list[dict[str, Any]] = []
        for node in root.iter():
            if local(node.tag) not in ("item", "entry"):
                continue
            fields: dict[str, list[str]] = {}
            for child in list(node):
                name = local(child.tag)
                value = "".join(child.itertext()).strip()
                if value:
                    fields.setdefault(name, []).append(value)
            title = clean_text((fields.get("title") or [""])[0])
            link = clean_text((fields.get("link") or [""])[0])
            if not link:
                for child in list(node):
                    if local(child.tag) == "link" and child.attrib.get("href"):
                        link = child.attrib["href"]
                        break
            if not link:
                link = clean_text((fields.get("guid") or [""])[0])
            if not title or not link.startswith(("http://", "https://")):
                continue
            raw_content = next((v for k, vals in fields.items() if k == "encoded" for v in vals), "")
            if not raw_content:
                raw_content = (fields.get("description") or fields.get("summary") or [""])[0]
            abstract = clean_multiline(clean_text(raw_content))
            if not abstract:
                abstract = clean_multiline(title)
            if len(abstract) > 5000:
                cut = abstract[:5000]
                abstract = cut[: cut.rfind(" ")].rstrip(",;: ") + "…"
            text = f"{title}\n{abstract}"
            if self.require_ai:
                if not has_ai(text) or not (is_medical(text) or is_research_context(text)):
                    continue
            elif not is_medical(text):
                continue
            date_raw = next((clean_text((fields.get(k) or [""])[0]) for k in ("pubdate", "date", "published", "updated") if fields.get(k)), "")
            published = parse_feed_date(date_raw)
            if not published:
                continue
            if published > now + timedelta(days=2) or now - published > timedelta(days=21):
                continue
            rows.append({
                "source": self.source_id, "source_name": self.source_name, "source_kind": self.source_kind,
                "external_id": f"wx:{link}", "item_type": "news", "title": title, "abstract": abstract,
                "authors": [self.account], "venue": self.source_name, "published_at": iso(published), "url": link,
                "doi": None,
                "meta": {"journal": self.source_name, "publication_types": [], "wechat": True, "wechat_account": self.account, "feed_url": self.feed_url},
            })
        rows.sort(key=lambda x: x["published_at"], reverse=True)
        seen: set[str] = set()
        out: list[dict[str, Any]] = []
        for row in rows:
            if row["external_id"] in seen:
                continue
            seen.add(row["external_id"])
            out.append(row)
            if len(out) >= self.max_items:
                break
        return out
