#!/usr/bin/env python3
"""Fetch public sources, build the static data snapshot, and publish dist/.

Usage:
    python scripts/refresh.py --dist dist --state state --archive archive
    python scripts/refresh.py --dist dist --smoke   # no network, tiny fixture
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import os
import shutil
import sys
import time
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from ai4s.config import SITE_URL, now_utc, read_json, write_json
from ai4s.scoring import in_research_scope
from ai4s.pipeline import build_snapshot, fetch_all, is_blocked_item, load_digest_archive, save_state_and_archive
from ai4s.publish import load_previous_site, publish
from ai4s.snapshot_store import is_suspicious_shrink, load_snapshot, save_snapshot
from ai4s.translate import translate_and_attach


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dist", default=str(ROOT / "dist"), help="output directory for the Pages artifact")
    parser.add_argument("--state", default=str(ROOT / "state"), help="small persistent state directory")
    parser.add_argument("--archive", default=str(ROOT / "archive"), help="daily digest archive directory")
    parser.add_argument("--offline-fixture", action="store_true", help="use bundled sample records and do not fetch network")
    args = parser.parse_args()

    dist_dir = Path(args.dist).resolve()
    state_dir = Path(args.state).resolve()
    archive_dir = Path(args.archive).resolve()
    now = now_utc()
    t0 = time.monotonic()
    print(f"[ai4s] refresh started at {now.isoformat()}", flush=True)
    previous_seen = read_json(state_dir / "seen.json", {"items": {}})
    previous_health = read_json(state_dir / "source_health.json", {"sources": []})
    existing_digests = load_digest_archive(archive_dir)
    previous_version = None
    blocked_ids: set[str] = set()
    snapshot_items: list = []

    if args.offline_fixture:
        from tests.fixtures import sample_raw_items
        raw_items = sample_raw_items(now)
        run_info = {
            "pubmed": {"status": "ok", "fetched": 2, "error": "", "duration_ms": 1},
            "clinicaltrials": {"status": "ok", "fetched": 1, "error": "", "duration_ms": 1},
            "medrxiv": {"status": "ok", "fetched": 1, "error": "", "duration_ms": 1},
        }
        data = build_snapshot(now, raw_items=raw_items, run_info=run_info, previous_seen=previous_seen, previous_health=previous_health, digests=existing_digests, verbose=False)
    else:
        raw_items, run_info = fetch_all(now, verbose=True, previous_health=previous_health)
        carry_items: list = []
        snapshot_path = state_dir / "inventory-snapshot.json.gz"
        snapshot_items = [x for x in load_snapshot(snapshot_path) if not is_blocked_item(x)]
        if snapshot_items:
            carry_items.extend(snapshot_items)
            print(f"[ai4s] carry-forward: {len(snapshot_items)} records from durable inventory snapshot", flush=True)
        # Transient upstream failures must never make published records vanish.
        # Carry forward (a) the currently published snapshot and (b) an optional
        # local recovery seed, then let the normal merge/dedupe/retention logic
        # decide which records stay in the new snapshot.
        live_base = SITE_URL
        if live_base.startswith("http"):
            try:
                mr = requests.get(live_base + "data/meta.json", params={"t": int(time.time())}, timeout=15)
                if mr.ok:
                    lv = ((mr.json().get("site") or {}).get("data_version") or "")
                    previous_version = lv or None
                    ir = requests.get(live_base + "data/items.json", params={"v": lv, "t": int(time.time())}, timeout=20)
                    if not ir.ok:
                        print(f"[ai4s] carry-forward live skipped: HTTP {ir.status_code}; using durable snapshot", flush=True)
                    elif isinstance(raw_live := ir.json(), list):
                        blocked_ids.update(str(x.get("id")) for x in raw_live if is_blocked_item(x))
                        old = [x for x in raw_live if not is_blocked_item(x)]
                        carry_items.extend(old)
                        print(f"[ai4s] carry-forward: {len(old)} records from published snapshot", flush=True)
                    else:
                        print("[ai4s] carry-forward live skipped: response was not an item list; using durable snapshot", flush=True)
                else:
                    print(f"[ai4s] carry-forward live meta unavailable: HTTP {mr.status_code}", flush=True)
            except Exception as exc:
                print(f"[ai4s] carry-forward live unavailable: {type(exc).__name__}", flush=True)
        seed = state_dir / "recovery-seed-items.json.gz"
        if seed.exists():
            try:
                with gzip.open(seed, "rt", encoding="utf-8") as fh:
                    old = json.load(fh)
                if isinstance(old, list) and old:
                    blocked_ids.update(str(x.get("id")) for x in old if is_blocked_item(x))
                    carry_items.extend(x for x in old if not is_blocked_item(x))
                    print(f"[ai4s] carry-forward: {len(old)} records from recovery seed", flush=True)
            except Exception as exc:
                print(f"[ai4s] recovery seed unreadable: {type(exc).__name__}", flush=True)
        if carry_items:
            raw_items = raw_items + carry_items
        blocked_ids.update(str(x.get("id")) for x in raw_items if is_blocked_item(x))
        raw_items = [x for x in raw_items if not is_blocked_item(x)]
        if blocked_ids:
            # Purge blocked publishers from every public/history layer so an
            # old snapshot or archive cannot reintroduce them later.
            seen_items = previous_seen.get("items") if isinstance(previous_seen, dict) else None
            if isinstance(seen_items, dict):
                for iid in blocked_ids:
                    seen_items.pop(iid, None)
            hist_path = archive_dir / "research_history.json"
            hist_doc = read_json(hist_path, {"version": 1, "items": {}})
            hist_items = hist_doc.get("items") if isinstance(hist_doc, dict) else {}
            if isinstance(hist_items, dict):
                more = {k for k, v in hist_items.items() if k in blocked_ids or is_blocked_item(v)}
                blocked_ids.update(str(x) for x in more)
                for iid in blocked_ids:
                    hist_items.pop(iid, None)
                hist_doc["items"] = hist_items
                write_json(hist_path, hist_doc)
            trans_path = archive_dir / "translations.json"
            trans_doc = read_json(trans_path, {"version": 1, "items": {}})
            trans_items = trans_doc.get("items") if isinstance(trans_doc, dict) else {}
            if isinstance(trans_items, dict) and any(iid in trans_items for iid in blocked_ids):
                for iid in blocked_ids:
                    trans_items.pop(iid, None)
                trans_doc["items"] = trans_items
                write_json(trans_path, trans_doc)
            def strip_blocked(obj):
                if isinstance(obj, dict):
                    if str(obj.get("id") or "") in blocked_ids or is_blocked_item(obj):
                        return None
                    return {k: strip_blocked(v) for k, v in obj.items()}
                if isinstance(obj, list):
                    return [clean for x in obj for clean in [strip_blocked(x)] if clean is not None]
                return obj
            existing_digests = {day: strip_blocked(doc) for day, doc in existing_digests.items()}
            for day, doc in existing_digests.items():
                if isinstance(doc, dict) and "items" in doc and isinstance(doc["items"], list):
                    doc["selected_count"] = len(doc["items"])
                    doc["covered_topics"] = len({x.get("topic_id") for x in doc["items"] if isinstance(x, dict) and x.get("topic_id")})
                write_json(archive_dir / "digests" / f"{day}.json", doc)
            print(f"[ai4s] publisher blocklist: purged {len(blocked_ids)} MDPI/Frontiers records from current and archived data", flush=True)
        data = build_snapshot(now, raw_items=raw_items, run_info=run_info, previous_seen=previous_seen, previous_health=previous_health, digests=existing_digests, verbose=False)
        # If every upstream source failed on a later run, keep the last
        # published snapshot rather than replacing a good site with an empty
        # one. The degraded status is still recorded in heartbeat/health.
        if data["run"]["status"] == "failed":
            stale_items, stale_archive = load_previous_site(dist_dir)
            if stale_items:
                print(f"[ai4s] all sources failed; preserving {len(stale_items)} previously published records", flush=True)
                old_archive = {**existing_digests, **stale_archive}
                data = build_snapshot(now, raw_items=stale_items, run_info=data["run"]["adapters"], previous_seen=previous_seen, previous_health=previous_health, digests=old_archive, verbose=False)
                data["run"]["status"] = "failed"
                data["meta"]["latest_run"]["status"] = "failed"
                data["meta"]["stale_fallback"] = True

        # Compare like with like when migrating old, general-purpose arXiv feeds.
        eligible_count = sum(in_research_scope(x) for x in snapshot_items)
        if eligible_count < len(snapshot_items):
            print(f"[ai4s] existing out-of-scope arXiv records: {len(snapshot_items) - eligible_count}")
        if is_suspicious_shrink(eligible_count, len(data["items"])):
            min_expected = max(1, int(eligible_count * 0.85))
            raise RuntimeError(
                f"[ai4s] inventory shrink guard: candidate={len(data['items'])} previous eligible={eligible_count} "
                f"(min_expected={min_expected}); refusing to publish a partial snapshot"
            )

    try:
        translate_and_attach(data, archive_dir)
    except Exception as exc:
        print(f"[ai4s] translation skipped: {type(exc).__name__}", flush=True)
    # Include material availability changes in the public version, even when
    # an index returns a valid empty window and no paper IDs have changed.
    availability = [(row["id"], row["status"], (row.get("fallback") or {}).get("status"))
                    for row in data.get("health", [])]
    signature = hashlib.sha1(json.dumps(availability).encode("utf-8")).hexdigest()[:8]
    data["meta"]["site"]["data_version"] += "-" + signature
    publish(data, dist_dir, archive_dir=archive_dir)
    if not args.offline_fixture:
        snapshot_path = state_dir / "inventory-snapshot.json.gz"
        old_snapshot_hash = hashlib.sha1(snapshot_path.read_bytes()).hexdigest() if snapshot_path.exists() else ""
        save_snapshot(snapshot_path, data["items"])
        snapshot_changed = hashlib.sha1(snapshot_path.read_bytes()).hexdigest() != old_snapshot_hash
    else:
        snapshot_changed = False
    save_state_and_archive(data, state_dir=state_dir, archive_dir=archive_dir, dist_dir=dist_dir, previous_seen=previous_seen)
    history_file = archive_dir / "research_history.json"
    if history_file.exists():
        shutil.copyfile(history_file, dist_dir / "data" / "research-history.json")
    new_version = str(data["meta"]["site"].get("data_version") or "")
    data_changed = bool(new_version and new_version != previous_version)
    def health_signature(sources):
        out = {}
        for s in (sources or []):
            if not isinstance(s, dict):
                continue
            raw_status = s.get("status")
            # pending -> ok during staggered catalog warm-up is routine health
            # bookkeeping; only degraded / error transitions need a state commit.
            state = "degraded" if raw_status in ("degraded", "error") else "healthy"
            out[str(s.get("id"))] = [state, (s.get("fallback") or {}).get("status"), int(s.get("consecutive_failures") or 0), s.get("quarantine_until") or ""]
        return out
    previous_sources = previous_health.get("sources", []) if isinstance(previous_health, dict) else []
    health_changed = health_signature(data.get("health")) != health_signature(previous_sources)
    print(f"[ai4s] data_changed={'true' if data_changed else 'false'} health_changed={'true' if health_changed else 'false'} previous_version={previous_version or ''} version={new_version}", flush=True)
    github_output = os.environ.get("GITHUB_OUTPUT")
    if github_output:
        try:
            with open(github_output, "a", encoding="utf-8") as fh:
                fh.write(f"data_changed={'true' if data_changed else 'false'}\n")
                fh.write(f"health_changed={'true' if health_changed else 'false'}\n")
                fh.write(f"version={new_version}\n")
                fh.write(f"previous_version={previous_version or ''}\n")
                fh.write(f"snapshot_changed={'true' if snapshot_changed else 'false'}\n")
        except OSError:
            pass
    if not args.offline_fixture:
        print(f"[ai4s] inventory snapshot: {len(data['items'])} records, changed={'true' if snapshot_changed else 'false'}", flush=True)
    print(
        f"[ai4s] done in {time.monotonic() - t0:.1f}s: status={data['run']['status']} "
        f"items={len(data['items'])} featured={data['meta']['stats']['featured']} "
        f"digest={data['digest']['date']} new_today={data['digest']['new_count']}",
        flush=True,
    )
    if data["run"]["errors"]:
        for err in data["run"]["errors"]:
            print(f"[ai4s] source issue {err['source']}: {err['error']}", flush=True)
    # Exit non-zero only when nothing at all could be published. A partial
    # collection is useful and must not block the Pages deployment.
    return 0 if data["run"]["status"] in ("ok", "partial") else (0 if data["items"] else 1)


if __name__ == "__main__":
    raise SystemExit(main())
