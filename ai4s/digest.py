from __future__ import annotations

from datetime import datetime, timedelta
from typing import Any

from .config import BEIJING, day_str, iso, local_dt, parse_iso
from .taxonomy import LAYERS, TRACK_BY_ID, TRACKS

SNAPSHOT_FIELDS = [
    "id", "title", "venue", "item_type", "source", "source_name", "url", "doi", "published_at",
    "first_seen_at", "topic_id", "study_type", "ai_methods", "featured", "editorial_score", "heat",
    "summary_cn", "key_finding", "authors", "tags",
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

    fallback_used = False
    if len(new_today) >= 4:
        pool = new_today
    else:
        # Weekends and holidays can be quiet. Keep the brief useful by looking
        # back over 72 hours, but never count those old records as today's new.
        fallback_used = True
        pool = sorted(new_today + [i for i in recent_72 if i not in new_today], key=_rank, reverse=True)
    if not pool:
        pool = sorted(items, key=_rank, reverse=True)
        fallback_used = bool(pool)

    lead: list[dict[str, Any]] = []
    selected: list[dict[str, Any]] = []
    selected_ids: set[str] = set()
    # Lead with the strongest three records regardless of direction.
    for item in pool:
        if len(lead) >= 3:
            break
        if item["id"] in selected_ids:
            continue
        lead.append(item)
        selected.append(item)
        selected_ids.add(item["id"])
    # Then make the brief cover as many distinct directions as possible.
    for item in pool:
        if len(selected) >= 8:
            break
        if item["id"] in selected_ids:
            continue
        if any(x["topic_id"] == item["topic_id"] for x in selected):
            continue
        selected.append(item)
        selected_ids.add(item["id"])
    # Fill remaining seats with the strongest remaining records.
    for item in pool:
        if len(selected) >= 8:
            break
        if item["id"] not in selected_ids:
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
    source_names = sorted({s.get("name") or s.get("source_name") or s.get("id", "") for s in (sources or []) if s.get("count", 0) > 0})
    source_count = len({x.get("source") for x in selected})
    if new_today:
        headline = f"捕捉到 {len(new_today)} 条新动态，覆盖 {covered_new} 个研究方向"
    elif items:
        headline = f"今日暂无新收录，回看近 72 小时值得关注的研究"
    else:
        headline = "等待第一批研究记录"
    overview_bits = []
    if new_today:
        overview_bits.append(f"截至北京时间 {local.strftime('%H:%M')}，本次更新新收录 {len(new_today)} 条记录，覆盖 {covered_new}/12 个方向。")
        if top_topics:
            top_text = "、".join(f"{t['short']}（{t['count']} 条）" for t in top_topics[:3])
            overview_bits.append(f"新增记录最活跃的方向是：{top_text}。")
    else:
        overview_bits.append(f"截至北京时间 {local.strftime('%H:%M')}，本次更新尚无新收录记录。")
    if fallback_used and selected:
        overview_bits.append(f"为避免空版，本期从近期记录中择优回看 {len(selected)} 条；回看内容不计入今日新增。")
    elif selected:
        overview_bits.append(f"本期从本次新增中择优选取 {len(selected)} 条，覆盖 {len(used_tracks)} 个方向。")
    if source_names:
        overview_bits.append(f"当前有数据的公开信源：{'、'.join(source_names)}。")
    else:
        overview_bits.append("本次未能从公开信源取到数据，日报保留上一运行时刻的快照。")
    overview = "".join(overview_bits)

    if selected:
        if new_today and not fallback_used:
            analysis = (
                f"本期共展示 {len(selected)} 条记录，其中预印本或在研试验 "
                f"{sum(1 for x in selected if x.get('item_type') in ('preprint', 'trial'))} 条。"
                "它们是待验证的线索，建议与同行评议论文分开阅读。"
            )
        else:
            analysis = (
                "回看池按编辑评分、证据强度与发表时间综合排序，"
                "预印本与在研临床试验均不作为疗效结论引用。"
            )
    else:
        analysis = "当前没有可展示的记录，待下一轮采集完成后自动生成。"
    return {
        "date": day,
        "date_label": f"{local.month}月{local.day}日 · 周{weekday}",
        "weekday": weekday,
        "generated_at": iso(now),
        "generated_at_local": local.strftime("%Y-%m-%d %H:%M"),
        "title": "AI4S 医学日报",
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
            "日报由可复核的规则根据公开元数据聚合，未调用生成式大模型。",
            "“热度”由来源类型、证据线索、跨源印证与发表时间计算，不代表社交媒体讨论量或临床疗效。",
            "预印本未经同行评议；在研临床试验登记不等同于研究结果。",
            "请以论文原文、试验注册页与期刊发布信息为准；本页不构成医疗建议。",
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
