from __future__ import annotations

import shutil
from datetime import datetime
from email.utils import format_datetime
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape

from .config import SITE_NAME, SITE_URL, TAGLINE, WEB_DIR, iso, parse_iso, read_json, write_json
from .hotscore import build_hot_ranking
from .protocol_v2 import enrich_items
from .publisher_extras import publish_extras
from .sources import SOURCE_CATALOG
from .taxonomy import TRACK_BY_ID, TRACKS


def cdata(value: Any) -> str:
    return "<![CDATA[" + str(value or "").replace("]]>", "]]]]><![CDATA[>") + "]]>"


def _rfc2822(value: str | None) -> str:
    dt = parse_iso(value)
    return format_datetime(dt) if dt else ""


def rss_feed(items: list[dict[str, Any]], now: datetime, *, title: str, link: str, description: str, limit: int = 50) -> str:
    ordered = sorted(items, key=lambda x: (x.get("published_at") or "", x.get("editorial_score") or 0), reverse=True)[:limit]
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel>',
        f"<title>{escape(title)}</title>",
        f"<link>{escape(link)}</link>",
        f"<description>{escape(description)}</description>",
        "<language>zh-CN</language>",
        f"<lastBuildDate>{format_datetime(now)}</lastBuildDate>",
        "<generator>AI4S Medicine static radar</generator>",
        f'<atom:link href="{escape(link.rstrip("/") + "/feed.xml")}" rel="self" type="application/rss+xml"/>',
        f"<ttl>180</ttl>",
    ]
    for item in ordered:
        track = TRACK_BY_ID.get(item.get("topic_id", ""), {})
        pub = _rfc2822(item.get("published_at"))
        desc_parts = [
            f"{track.get('num', '')} {track.get('name', '')} · {item.get('study_type', '')}",
            str(item.get("summary_cn") or ""),
        ]
        if item.get("key_finding"):
            desc_parts.append("原文结论句摘录：" + item["key_finding"])
        desc_parts.append(f"来源：{item.get('venue') or item.get('source_name') or ''} · 发表/更新：{(item.get('published_at') or '')[:10]}")
        desc_parts.append("请以原文为准；本条为公开元数据聚合，不构成医疗建议。")
        lines += [
            "<item>",
            f"<title>{escape(str(item.get('title') or ''))}</title>",
            f"<link>{escape(str(item.get('url') or ''))}</link>",
            f'<guid isPermaLink="false">ai4s-med:{escape(str(item.get("id") or ""))}</guid>',
        ]
        if pub:
            lines.append(f"<pubDate>{pub}</pubDate>")
        lines += [
            f"<category>{escape(str(track.get('name', '')))}</category>",
            f"<source url=\"{escape(str(item.get('url') or ''))}\">{escape(str(item.get('source_name') or ''))}</source>",
            f"<description>{cdata(chr(10).join(desc_parts))}</description>",
            "</item>",
        ]
    lines.append("</channel></rss>")
    return "\n".join(lines) + "\n"


def llms_txt(data: dict[str, Any]) -> str:
    meta = data["meta"]
    stats = meta["stats"]
    digest = data["digest"]
    lines = [
        f"# {SITE_NAME}",
        "",
        f"> {TAGLINE}",
        "",
        "AI4S Medicine 是一个面向 AI for Science · 医学与临床研究的中文资讯雷达：从 PubMed、ClinicalTrials.gov、medRxiv、bioRxiv、arXiv 与 Nature 系列期刊公开 RSS 采集元数据，按 12 个研究方向归类，用透明规则筛选、评分并生成每日简报。",
        "",
        "本站不冒用任何其他网站的名称、内容或接口；所有条目均链接到原始论文、预印本或临床试验注册页。不存在付费墙绕过或全文转载。",
        "",
        "## 机器可读入口",
        "",
        f"- 全部条目（JSON）：{SITE_URL}data/items.json",
        f"- 站点元数据、12 个方向、统计与信源健康状态：{SITE_URL}data/meta.json",
        f"- 最新简报：{SITE_URL}data/digest.json",
        f"- 简报索引：{SITE_URL}data/digests.json",
        f"- 长期研究目录（紧凑元数据）：{SITE_URL}data/research-history.json",
        f"- RSS：{SITE_URL}feed.xml",
        f"- 分方向 RSS：{SITE_URL}feeds/<topic-id>.xml",
        f"- 最近一期：{digest['date_label']} · {digest['headline']}",
        f"- 数据生成时间（北京时间）：{meta['site']['generated_at_local']}",
        f"- 当前快照：{stats['total']} 条记录，其中 {stats['featured']} 条精选，{stats['topics_covered']}/12 个方向有记录。",
        "",
        "## 如何正确引用",
        "",
        "- 标题、作者、期刊与摘要的版权属于原作者与出版方；请点击条目原始链接核对原文。",
        "- “热度指数”仅由证据线索、主题相关性与时效性的规则排序决定，数据库/索引重复不计入；不是引用量、影响因子或临床结论。",
        "- 结论摘录直接取自公开摘要，可能有抽取误差；以原文为准。本站不生成泛化阅读提示或新的事实。",
        "- 预印本未经同行评议；在研试验登记没有提供疗效结论；期刊新闻/观点不等同于原始研究。",
        "- 简报由计数与规则模板生成，未调用大模型；若用于学术综述，请自行完成系统检索、质量评价与证据分级。",
        "",
        "## 12 个方向",
        "",
    ]
    for t in meta["tracks"]:
        lines.append(f"- [{t['num']} {t['name']}]({SITE_URL}#/topic/{t['id']})：{t['description']}（当前 {t['count']} 条）")
    lines += ["", "## 最新简报速览", "", digest["overview"], ""]
    for i, item in enumerate(digest.get("items", [])[:10], 1):
        track = TRACK_BY_ID.get(item.get("topic_id", ""), {})
        lines.append(f"{i}. **{track.get('short', '')}** · [{item.get('title')}]({item.get('url')}) — {item.get('venue', '')}")
    lines += ["", "## 更新与局限", "", "- 后台约每 5 分钟尝试拉取公开来源；浏览器每分钟检查版本，仅在内容变化时静默更新。", "- 采集的是公开索引/订阅源的最新有界窗口，不是系统综述或全量检索；各源可用性见 data/meta.json 的 source_health。", "- 所有记录均保留原始链接；标题、摘要与元数据版权属于原作者与出版方。", ""]
    return "\n".join(lines)


def sitemap_xml(now: datetime) -> str:
    entries = [
        (SITE_URL, "daily", "1.0"),
        (SITE_URL + "llms.txt", "weekly", "0.8"),
        (SITE_URL + "feed.xml", "daily", "0.8"),
    ]
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for loc, freq, prio in entries:
        lines += ["<url>", f"<loc>{escape(loc)}</loc>", f"<lastmod>{iso(now)}</lastmod>", f"<changefreq>{freq}</changefreq>", f"<priority>{prio}</priority>", "</url>"]
    lines.append("</urlset>")
    return "\n".join(lines) + "\n"


def home_snapshot(meta: dict[str, Any], items: list[dict[str, Any]], digest: dict[str, Any]) -> dict[str, Any]:
    """Only the cards needed for both home modes, plus local watch counters."""
    featured = [i for i in items if i.get("featured")]
    eligible = [i for i in items if i.get("item_type") not in ("news", "repository") and
                (i.get("featured") or (i.get("ai_relevance", 0) >= 68 and i.get("editorial_score", 0) >= 68))]
    hot = sorted(eligible, key=lambda x: (x.get("heat", 0), x.get("editorial_score", 0)), reverse=True)[:5]
    needed = {i["id"] for i in items[:6] + featured + hot}
    recent: dict[str, list[str]] = {}
    for row in items:
        if row.get("item_type") in ("paper", "preprint", "trial") and row.get("first_seen_at"):
            recent.setdefault(row["topic_id"], []).append(row["first_seen_at"])
    health = sorted(meta.get("source_health", []), key=lambda x: x.get("count", 0), reverse=True)
    # The home route never renders detail identifiers or long descriptions.
    # Keep timestamps intact for the local watch checkpoint and offline cache.
    def project(row: dict[str, Any], keys: tuple[str, ...]) -> dict[str, Any]:
        return {key: row[key] for key in keys if key in row}

    summary = project(meta, ("site", "stats", "storage"))
    summary["latest_run"] = {"status": meta["latest_run"]["status"]}
    track_keys = ("id", "num", "name", "short", "icon", "accent", "accent2", "count", "today_count")
    summary["tracks"] = [project(track, track_keys) for track in meta["tracks"]]
    source_keys = ("name", "status", "count", "fallback", "last_result_count")
    summary["source_health"] = [project(source, source_keys) for source in health[:6]]
    # 原文地址已在公开目录内，首屏卡片可直接复用，无需等待详情分片。
    card_keys = ("id", "title", "title_zh", "summary_zh", "item_type", "authors", "venue", "source_name", "url",
                 "topic_id", "first_seen_at", "published_at", "trend", "source_count", "study_type",
                 "featured", "heat", "editorial_score", "ai_relevance", "key_finding")
    cards = []
    for item in items:
        if item["id"] not in needed:
            continue
        card = project(item, card_keys)
        if card.get("title_zh") and card.get("summary_zh"):
            card.pop("key_finding", None)
        cards.append(card)
    return {"meta": summary, "digest": project(digest, ("headline", "date_label")),
            "items": cards, "recent": recent, "preview": True}


def publish(data: dict[str, Any], dist_dir: Path, archive_dir: Path | None = None) -> None:
    now: datetime = data["now"]
    meta = data["meta"]
    items = data["items"]
    digest = data["digest"]
    dist_dir.mkdir(parents=True, exist_ok=True)
    # Copy static app shell; generated files live alongside it in dist/data,
    # dist/feeds and at the dist root.
    if WEB_DIR.exists():
        shutil.copytree(WEB_DIR, dist_dir, dirs_exist_ok=True)
        # 在样式表之前应用用户上次的主题，避免同步脚本阻塞首屏。
        index = dist_dir / "index.html"
        init = (WEB_DIR / "assets/theme-init.js").read_text(encoding="utf-8")
        html = index.read_text(encoding="utf-8").replace(
            '<script src="./assets/theme-init.js?v=20270101a"></script>', f"<script>{init}</script>"
        )
        index.write_text(html, encoding="utf-8")
    data_dir = dist_dir / "data"
    # v2 lazy storage: compact list index, sharded full details, sharded original
    # abstracts (also available outside detail), and a lazy search extras file.
    version = str((meta.get("site") or {}).get("data_version") or "")
    hot = build_hot_ranking(items, now, SOURCE_CATALOG, site="ai4s")
    items = enrich_items(items, "ai4s", hot, SOURCE_CATALOG)
    detail_only = {"abstract", "sources", "meta", "dimensions", "heat_reason", "translation", "title_hash", "ai_methods", "summary_cn"}
    compact_items = [{k: v for k, v in item.items() if k not in detail_only} for item in items]
    for sub in ("details", "abstracts"):
        old_dir = data_dir / sub
        if old_dir.exists():
            shutil.rmtree(old_dir)
    detail_buckets: dict[str, dict[str, Any]] = {}
    abstract_buckets: dict[str, dict[str, str]] = {}
    search_extras: dict[str, dict[str, Any]] = {}
    for item in items:
        iid = str(item.get("id") or "")
        if not iid:
            continue
        bucket = (iid[-2:] or "00").lower()
        detail_buckets.setdefault(bucket, {})[iid] = item
        abstract_buckets.setdefault(bucket, {})[iid] = str(item.get("abstract") or "")
        search_extras[iid] = {"abstract": str(item.get("abstract") or ""), "ai_methods": item.get("ai_methods") or [], "summary_cn": item.get("summary_cn") or ""}
    for bucket, mapping in detail_buckets.items():
        write_json(data_dir / "details" / f"{bucket}.json", mapping)
    for bucket, mapping in abstract_buckets.items():
        write_json(data_dir / "abstracts" / f"{bucket}.json", mapping)
    write_json(data_dir / "index.json", {"version": version, "items": compact_items})
    # Keep v2 index.json compatible for external consumers. The UI uses only
    # list fields, fetching score explanations and provenance on demand.
    fields = ("id", "title", "title_zh", "summary_zh", "item_type", "authors", "venue", "url", "source_name",
              "topic_id", "first_seen_at", "published_at", "trend", "source_count", "study_type", "featured",
              "heat", "editorial_score", "ai_relevance", "key_finding", "tags", "diseases", "doi", "pmid",
              "nct_id", "arxiv_id", "related_versions")
    library = [{k: x[k] for k in fields if x.get(k) not in (None, "", [])} for x in items]
    write_json(data_dir / "library.json", {"version": version, "items": library})
    write_json(data_dir / "version.json", {"version": version})
    write_json(data_dir / "search.json", {"version": version, "extras": search_extras})
    write_json(data_dir / "hot.json", {"version": version, **hot})
    meta.setdefault("storage", {}).update({
        "format": "v2", "library": "./data/library.json", "index": "./data/index.json", "details_base": "./data/details",
        "abstracts_base": "./data/abstracts", "search": "./data/search.json", "hot": "./data/hot.json",
        "events": "./data/hot.json", "event_model": "research-event/v1", "protocol_version": "mednote-v2",
    })
    meta["schema_version"] = 2
    meta["protocol_version"] = "mednote-v2"
    write_json(data_dir / "meta.json", meta)
    write_json(data_dir / "items.json", items)
    write_json(data_dir / "digests.json", data["digests_index"])
    write_json(data_dir / "digest.json", digest)
    archive = data.get("archive") or {digest["date"]: digest}
    for day in sorted(archive)[-120:]:
        write_json(data_dir / "digests" / f"{day}.json", archive[day])
    (dist_dir / "feed.xml").write_text(
        rss_feed(items, now, title=f"{SITE_NAME} · 精选研究", link=SITE_URL, description=TAGLINE), encoding="utf-8"
    )
    for track in TRACKS:
        track_items = [x for x in items if x.get("topic_id") == track["id"]]
        (dist_dir / "feeds").mkdir(parents=True, exist_ok=True)
        (dist_dir / "feeds" / f"{track['id']}.xml").write_text(
            rss_feed(
                track_items, now, title=f"{SITE_NAME} · {track['num']} {track['name']}", link=SITE_URL,
                description=f"{track['name']}：{track['description']}", limit=40,
            ),
            encoding="utf-8",
        )
    (dist_dir / "llms.txt").write_text(llms_txt(data), encoding="utf-8")
    (dist_dir / "sitemap.xml").write_text(sitemap_xml(now), encoding="utf-8")
    (dist_dir / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}sitemap.xml\n", encoding="utf-8"
    )
    publish_extras(site_key="ai4s", dist_dir=dist_dir, site_url=SITE_URL, items=items, meta=meta, now=now, hot=hot, archive_dir=archive_dir, write_feed=False)
    write_json(data_dir / "meta.json", meta)
    write_json(data_dir / "home.json", home_snapshot(meta, library, digest))
    (dist_dir / ".nojekyll").write_text("", encoding="utf-8")


def load_previous_site(dist_dir: Path) -> tuple[list[dict[str, Any]], dict[str, dict[str, Any]]]:
    items = read_json(dist_dir / "data" / "items.json", [])
    archive: dict[str, dict[str, Any]] = {}
    dig_dir = dist_dir / "data" / "digests"
    if dig_dir.is_dir():
        for p in sorted(dig_dir.glob("*.json")):
            d = read_json(p)
            if isinstance(d, dict) and d.get("date"):
                archive[d["date"]] = d
    return (items if isinstance(items, list) else []), archive
