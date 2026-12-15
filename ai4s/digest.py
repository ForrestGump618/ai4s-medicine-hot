from __future__ import annotations

from datetime import datetime, timedelta
from typing import Any

from .config import BEIJING, day_str, iso, local_dt, parse_iso
from .taxonomy import LAYERS, TRACK_BY_ID, TRACKS

SNAPSHOT_FIELDS = [
    "id", "title", "venue", "item_type", "source", "source_name", "url", "doi", "published_at",
    "first_seen_at", "topic_id", "study_type", "ai_methods", "featured", "editorial_score", "heat",
    "summary_cn", "key_finding", "authors", "tags", "openness", "data_scale", "diseases", "research_status",
    "review_type", "topic_confidence",
]


def snapshot(item: dict[str, Any]) -> dict[str, Any]:
    out = {k: item.get(k) for k in SNAPSHOT_FIELDS}
    out["authors"] = (item.get("authors") or [])[:6]
    out["topic"] = TRACK_BY_ID.get(item.get("topic_id", ""), {})
    out["topic"] = {k: out["topic"].get(k) for k in ("id", "num", "name", "short", "layer")}
    return out


def _rank(item: dict[str, Any]) -> tuple:
    return (
        1 if item.get("featured") else 0,
        float(item.get("editorial_score") or 0),
        float(item.get("heat") or 0),
        str(item.get("published_at") or ""),
    )


def _local_day_bounds(now: datetime) -> tuple[datetime, datetime, str]:
    local = local_dt(now)
    start_local = local.replace(hour=0, minute=0, second=0, microsecond=0)
    end_local = start_local + timedelta(days=1)
    return start_local.astimezone(BEIJING), end_local.astimezone(BEIJING), local.strftime("%Y-%m-%d")


def build_digest(items: list[dict[str, Any]], now: datetime, sources: list[dict[str, Any]] | None = None) -> dict[str, Any]:
    """Create a deterministic daily brief from the current snapshot.

    No model is called. Every sentence in the overview is derived from counts
    and timestamps, and every selected record carries its original URL.
    """
    day = day_str(now)
    local = local_dt(now)
    start, end, _ = _local_day_bounds(now)
    weekday = "一二三四五六日"[local.weekday()]

    def first_seen(item: dict[str, Any]) -> datetime | None:
        return parse_iso(item.get("first_seen_at"))

    new_today = [i for i in items if (dt := first_seen(i)) and start <= dt < end]
    new_today.sort(key=_rank, reverse=True)
    recent_72: list[dict[str, Any]] = []
    now_utc = now.astimezone(start.tzinfo)
    cutoff = now_utc - timedelta(hours=72)
    for i in items:
        pub = parse_iso(i.get("published_at"))
        if pub and cutoff <= pub <= now_utc + timedelta(hours=2):
            recent_72.append(i)
    recent_72.sort(key=_rank, reverse=True)

    # Only records that passed the strict editorial gate enter the brief.
    # Quiet days produce a shorter brief (or no brief) instead of padding it
    # with low-signal records just to reach a fixed count.
    eligible_new = [i for i in new_today if i.get("featured")]
    eligible_recent = [i for i in recent_72 if i.get("featured")]
    if eligible_new:
        pool = eligible_new
        fallback_used = False
    else:
        pool = eligible_recent
        fallback_used = bool(pool)

    lead: list[dict[str, Any]] = []
    selected: list[dict[str, Any]] = []
    selected_ids: set[str] = set()
    # Lead with the strongest record, then surface the strongest record from
    # different directions so the front page is not ten copies of one theme.
    remaining = list(pool)
    for item in remaining:
        if len(lead) >= 3:
            break
        if all(item["topic_id"] != x["topic_id"] for x in lead):
            lead.append(item)
    for item in lead:
        selected.append(item)
        selected_ids.add(item["id"])
    # Add other distinct directions up to six. Never force additional seats.
    for item in pool:
        if len(selected) >= 6:
            break
        if item["id"] in selected_ids:
            continue
        if any(x["topic_id"] == item["topic_id"] for x in selected):
            continue
        selected.append(item)
        selected_ids.add(item["id"])
    # Avoid showing the same records twice under "今日必读" and "按方向".
    selected_set = set(selected_ids)
    lead_ids = {x["id"] for x in lead}
    rest = [x for x in selected if x["id"] not in lead_ids]
    sections: list[dict[str, Any]] = []
    for layer in LAYERS:
        layer_items = [x for x in rest if TRACK_BY_ID[x["topic_id"]]["layer"] == layer["id"]]
        if layer_items:
            sections.append(
                {
                    "layer_id": layer["id"], "layer_num": layer["num"], "layer_name": layer["name"],
                    "items": [snapshot(x) for x in layer_items],
                }
            )

    topic_counts: dict[str, int] = {}
    for item in new_today:
        topic_counts[item["topic_id"]] = topic_counts.get(item["topic_id"], 0) + 1
    top_topics = [
        {"id": tid, "num": TRACK_BY_ID[tid]["num"], "name": TRACK_BY_ID[tid]["name"], "short": TRACK_BY_ID[tid]["short"], "count": count}
        for tid, count in sorted(topic_counts.items(), key=lambda kv: (-kv[1], kv[0]))[:4]
    ]
    covered_new = len(topic_counts)
    used_tracks = sorted({x["topic_id"] for x in selected}, key=lambda tid: TRACK_BY_ID[tid]["num"])
    if new_today:
        headline = f"今日新收录 {len(new_today)} 条，覆盖 {covered_new} 个研究方向"
    elif selected:
        headline = "今日暂无新收录，回看近 72 小时"
    elif items:
        headline = "今日暂无达到推荐标准的新研究"
    else:
        headline = "等待第一批研究记录"
    overview_bits = []
    if new_today:
        overview_bits.append(f"今日新收录 {len(new_today)} 条，覆盖 {covered_new}/12 个方向。")
        if top_topics:
            top_text = "、".join(f"{t['short']}（{t['count']} 条）" for t in top_topics[:2])
            overview_bits.append(f"数量最多：{top_text}。")
    else:
        overview_bits.append("今日尚无新收录记录。")
    if fallback_used and selected:
        overview_bits.append(f"回看近 72 小时入选 {len(selected)} 条，不计入今日新增。")
    elif selected:
        overview_bits.append(f"本期入选 {len(selected)} 条，覆盖 {len(used_tracks)} 个方向。")
    else:
        overview_bits.append("本期没有达到推荐标准的记录。")
    overview = "".join(overview_bits)

    counts = {kind: sum(1 for x in selected if x.get("item_type") == kind) for kind in ("paper", "preprint", "trial", "news")}
    analysis = (
        f"本期入选 {len(selected)} 条：同行评议论文 {counts['paper']} 条，预印本 {counts['preprint']} 条，"
        f"在研试验 {counts['trial']} 条，机构/媒体动态 {counts['news']} 条。"
    ) if selected else ""
    return {
        "date": day,
        "date_label": f"{local.month}月{local.day}日 · 周{weekday}",
        "weekday": weekday,
        "generated_at": iso(now),
        "generated_at_local": local.strftime("%Y-%m-%d %H:%M"),
        "title": "AI4S Medicine · 每日简报",
        "headline": headline,
        "overview": overview,
        "analysis": analysis,
        "new_count": len(new_today),
        "covered_topics": covered_new,
        "fallback_used": fallback_used,
        "selected_count": len(selected),
        "top_topics": top_topics,
        "lead": [snapshot(x) for x in lead],
        "sections": sections,
        "items": [snapshot(x) for x in selected],
        "caveats": [
            "规则聚合公开元数据，未调用生成式模型。",
            "热度为站内排序，不代表引用量、社交媒体声量或临床疗效。",
            "预印本未经同行评议，在研登记不代表疗效；请以原文与注册平台为准。",
        ],
    }


def digest_index(digest: dict[str, Any]) -> dict[str, Any]:
    return {
        "date": digest["date"], "date_label": digest["date_label"], "generated_at": digest["generated_at"],
        "generated_at_local": digest.get("generated_at_local"), "headline": digest["headline"],
        "overview": digest["overview"], "new_count": digest["new_count"],
        "selected_count": digest["selected_count"], "covered_topics": digest["covered_topics"],
        "fallback_used": digest["fallback_used"],
    }
