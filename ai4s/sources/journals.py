from __future__ import annotations

import re
from html import unescape
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from typing import Any

from ..config import iso
from ..scoring import has_ai, is_medical, is_research_context
from .base import BaseAdapter, clean_multiline, clean_text


class NatureAdapter(BaseAdapter):
    """Generic RSS/RDF/Atom adapter used for journal and institution feeds."""

    source_kind = "journal_feed"
    item_type = "paper"

    def __init__(self, source_id: str, display_name: str, feed_url: str, *, item_type: str | None = None, kind: str | None = None, homepage: str | None = None,
                 require_ai: bool = True, require_medical: bool = False, keyword_pattern: str | None = None,
                 exclude_pattern: str | None = None, max_age_days: int = 60, max_items: int | None = None,
                 user_agent: str | None = None):
        self.source_id = source_id
        self.source_name = display_name
        self.feed_url = feed_url
        self.homepage = homepage or feed_url.removesuffix(".rss")
        if item_type:
            self.item_type = item_type
        if kind:
            self.source_kind = kind
        self.require_ai = require_ai
        self.require_medical = require_medical
        self.keyword_pattern = re.compile(keyword_pattern, re.I) if keyword_pattern else None
        self.exclude_pattern = re.compile(exclude_pattern, re.I) if exclude_pattern else None
        self.max_age_days = max_age_days
        self.max_items = max_items
        self.user_agent = user_agent

    def collect(self, session, now: datetime) -> list[dict[str, Any]]:
        # Some publishers (e.g. Endpoints News via Cloudflare) reject a
        # self-identifying bot UA even for their public RSS feed. Use a
        # standard reader UA for public feed retrieval only.
        old_ua = session.headers.get("User-Agent")
        old_accept = session.headers.get("Accept")
        # Several public feeds (Ars Technica, NVIDIA, The Scientist, Harvard HMS)
        # reject the default bot UA or return an HTML challenge when Accept is */*.
        # Request the RSS/Atom media types explicitly and use a reader UA for feed retrieval only.
        session.headers["User-Agent"] = self.user_agent or "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
        session.headers["Accept"] = "application/rss+xml, application/atom+xml, application/xml, text/xml, */*"
        try:
            xml = self.get_text(session, self.feed_url, timeout=(8, 25))
        finally:
            if old_ua is not None:
                session.headers["User-Agent"] = old_ua
            if old_accept is not None:
                session.headers["Accept"] = old_accept
        # Strip control characters that are not legal in XML 1.0 before parsing.
        xml = "".join(ch for ch in xml if ch in "\t\n\r" or ord(ch) >= 32)
        root = ET.fromstring(xml)
        if local(root.tag) not in {"rss", "rdf", "feed"}:
            raise ValueError("订阅端点没有返回 RSS 或 Atom")
        results: list[dict[str, Any]] = []
        for el in root.iter():
            if local(el.tag) not in ("item", "entry"):
                continue
            fields: dict[str, list[str]] = {}
            for child in list(el):
                name = local(child.tag)
                value = "".join(child.itertext()).strip()
                if value:
                    fields.setdefault(name, []).append(value)
            title = clean_text((fields.get("title") or [""])[0])
            link = clean_text((fields.get("link") or [""])[0])
            if not link:
                for child in list(el):
                    if local(child.tag) == "link" and child.attrib.get("href"):
                        link = child.attrib["href"]
                        break
            if not title or not link:
                continue
            raw_content = next((v for k, vals in fields.items() if k == "encoded" for v in vals), "")
            summary = clean_text(unescape(" ".join(fields.get("description", []) + fields.get("summary", []) + fields.get("content", []))))
            content_text = clean_text(raw_content)
            if "Published online:" in content_text[:220]:
                # Drop the leading journal/date/DOI boilerplate paragraph.
                content_text = re.sub(r"^.*?doi:\s*10\.\d{4,9}/[^\s]+\s*", "", content_text, count=1)
            abstract = clean_multiline(summary or content_text)
            if summary and content_text and summary != content_text:
                # Usually identical; use the richer text once.
                abstract = clean_multiline(content_text if len(content_text) > len(summary) else summary)
            if not abstract:
                abstract = clean_multiline(title)
            if len(abstract) > 5000:
                cut = abstract[:5000]
                abstract = cut[: cut.rfind(" ")].rstrip(",;: ") + "…"
            text = f"{title}\n{abstract}"
            if self.require_ai:
                relevant_context = is_medical(text) or (self.item_type == "news" and is_research_context(text))
                if not (has_ai(text) and relevant_context):
                    continue
            elif self.require_medical and not is_medical(text):
                continue
            if self.keyword_pattern and not self.keyword_pattern.search(text):
                continue
            if self.exclude_pattern and self.exclude_pattern.search(title):
                continue
            date_raw = first(fields, ["pubdate", "date", "published", "updated"])
            published = parse_feed_date(date_raw)
            if not published:
                continue
            if (now - published).days > self.max_age_days or (published - now).days >= 2:
                continue
            doi = first(fields, ["doi"]) or ""
            if not doi and self.item_type != "news":
                m = re.search(r"10\.\d{4,9}/[-._;()/:A-Za-z0-9]+", raw_content)
                doi = m.group(0).rstrip(".,)") if m else ""
            authors = [clean_text(a) for a in fields.get("creator", []) + fields.get("author", []) if clean_text(a)]
            if not authors:
                for child in el:
                    if local(child.tag) in ("author", "creator"):
                        name = clean_text("".join(child.itertext()))
                        if name:
                            authors.append(name)
            image_url = ""
            for node in el.iter():
                if local(node.tag) not in ("content", "thumbnail", "enclosure"):
                    continue
                cand = str(node.attrib.get("url") or node.attrib.get("href") or "").strip()
                mime = str(node.attrib.get("type") or "").lower()
                medium = str(node.attrib.get("medium") or "").lower()
                if cand.startswith("https://") and ("image" in mime or medium == "image" or cand.lower().split("?")[0].endswith((".jpg", ".jpeg", ".png", ".webp", ".gif"))):
                    image_url = cand
                    break
            item = {
                "source": self.source_id, "source_name": self.source_name, "source_kind": self.source_kind,
                "external_id": doi or link, "item_type": self.item_type, "title": title, "abstract": abstract,
                "authors": authors[:24], "venue": self.source_name, "published_at": iso(published), "url": link,
                "doi": doi.lower() or None, "meta": {"journal": self.source_name, "publication_types": [], "feed_url": self.feed_url},
            }
            if image_url:
                item["image_url"] = image_url
                item["image_credit"] = self.source_name
                item["image_source"] = "rss-feed-media"
            results.append(item)
            if self.max_items and len(results) >= self.max_items:
                break
        return results


def local(tag: str) -> str:
    return tag.rsplit("}", 1)[-1].lower()


def first(fields: dict[str, list[str]], names: list[str]) -> str:
    for name in names:
        vals = fields.get(name)
        if vals:
            return clean_text(vals[0])
    return ""


def parse_feed_date(raw: str) -> datetime | None:
    if not raw:
        return None
    value = raw.strip()
    try:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt.astimezone(timezone.utc)
    except ValueError:
        pass
    try:
        dt = parsedate_to_datetime(value)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt.astimezone(timezone.utc)
    except (TypeError, ValueError):
        return None
