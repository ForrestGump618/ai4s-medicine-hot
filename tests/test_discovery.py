import json
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

from ai4s.config import content_version
from ai4s.pipeline import _source_health, build_snapshot, merge_items
from ai4s.publish import publish
from ai4s.scoring import extract_methods, in_research_scope
from ai4s.sources import ADAPTERS
from ai4s.sources.crossref import CrossrefAdapter
from ai4s.sources.journal_recovery import JOURNAL_IDS, recover_journals
from ai4s.sources.preprints import PreprintAdapter
from tests.fixtures import sample_raw_items


class DiscoveryTests(unittest.TestCase):
    def setUp(self):
        self.now = datetime(2026, 12, 28, 12, tzinfo=timezone.utc)
        self.paper, self.trial, self.preprint, *_ = sample_raw_items(self.now)

    def test_catalog_unique_and_bounded(self):
        ids = [a.source_id for a in ADAPTERS]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(sum(x.startswith("jmir_") for x in ids), 8)
        self.assertEqual(sum(x.startswith("crossref_") for x in ids), 3)

    def test_doi_wins_over_title_and_preserves_all_original_platforms(self):
        other = {**self.paper, "source": "crossref_nature", "title": "Different title",
                 "doi": "https://doi.org/" + self.paper["doi"].upper(), "pmid": None}
        first = merge_items([self.paper, other])
        self.assertEqual(first, merge_items([other, self.paper]))
        self.assertEqual(len(first), 1)
        self.assertEqual(first[0]["source_count"], 2)
        self.assertEqual(merge_items(first)[0]["sources"], first[0]["sources"])

    def test_same_title_conflicting_ids_and_news_do_not_merge(self):
        other = {**self.paper, "pmid": "23111111", "doi": "10.1000/other"}
        news = {**self.paper, "item_type": "news", "source": "statnews"}
        items = merge_items([self.paper, news, other])
        self.assertEqual(len({i["id"] for i in items}), 3)

    def test_separate_preprint_and_paper_keep_explicit_relation(self):
        pre = {**self.preprint, "title": self.paper["title"], "meta": {"published_doi": self.paper["doi"]}}
        rows = merge_items([self.paper, pre])
        self.assertEqual(len(rows), 2)
        pre = next(row for row in rows if row["item_type"] == "preprint")
        self.assertEqual(pre["related_versions"][0]["doi"], self.paper["doi"])
        self.assertNotEqual(content_version(rows), content_version([{**r, "related_versions": []} for r in rows]))

    def test_preprints_jump_to_newest_pages_and_keep_publication_doi(self):
        adapter = PreprintAdapter("medrxiv")
        row = dict(self.preprint, date="2026-12-28", published="10.1111/example")
        def fake(session, url, **kwargs):
            cursor = int(url.rsplit("/", 1)[1])
            return {"messages": [{"total": 9}], "collection": [{**row, "doi": f"10.1234/{cursor}"}]}
        with patch.object(adapter, "get_json", side_effect=fake) as request:
            out = adapter.collect(None, self.now)
        self.assertEqual(request.call_count, 6)
        self.assertIn("10.1234/8", {x["doi"] for x in out})
        self.assertEqual(out[0]["meta"]["published_doi"], "10.1111/example")

    def test_crossref_only_complete_dates_matching_issns_and_non_corrections(self):
        adapter = CrossrefAdapter("nature")
        row = {"DOI": "10.1122/Ex", "title": ["<b>Clinical machine learning</b>"], "ISSN": ["1546-170X"],
               "container-title": ["Nature Medicine"], "published-online": {"date-parts": [[2026, 12, 20]]},
               "relation": {"has-preprint": [{"id-type": "doi", "id": "10.1234/preprint"}]}}
        rows = [row, {**row, "ISSN": ["unknown"]}, {**row, "update-to": [{"type": "correction"}]},
                {**row, "published-online": {"date-parts": [[2026]]}}]
        with patch.object(adapter, "get_json", return_value={"status": "ok", "message": {"items": rows}}):
            out = adapter.collect(None, self.now)
        self.assertEqual(len(out), 1)
        self.assertEqual(out[0]["doi"], "10.1122/ex")
        self.assertEqual(out[0]["meta"]["preprint_dois"], ["10.1234/preprint"])

    def test_domain_gate_is_consistent_for_arxiv_api_and_rss(self):
        for source in ("arxiv", "arxiv_rss_cs_ai"):
            row = {"source": source, "title": "LLM sequence variants for GPU scheduling"}
            self.assertFalse(in_research_scope(row))
            self.assertTrue(in_research_scope({**row, "title": "LLM variants for clinical decision support"}))
        self.assertNotIn("自动机器学习", extract_methods("deep learning"))

    def test_skip_is_not_success(self):
        previous = {"sources": [{"id": "jmir_ai", "last_attempt_at": "2026-12-10T00:00:00Z",
                                  "last_success_at": "2026-12-09T00:00:00Z"}]}
        skipped = {"jmir_ai": {"status": "ok", "skipped": True, "fetched": 0, "duration_ms": 0}}
        row = next(x for x in _source_health(skipped, previous, self.now) if x["id"] == "jmir_ai")
        self.assertEqual(row["last_success_at"], previous["sources"][0]["last_success_at"])
        self.assertEqual(row["last_attempt_at"], previous["sources"][0]["last_attempt_at"])

    def test_home_preview_does_not_replace_full_index(self):
        data = build_snapshot(self.now, raw_items=sample_raw_items(self.now), verbose=False)
        with tempfile.TemporaryDirectory() as tmp:
            publish(data, Path(tmp))
            def read(name):
                return json.loads((Path(tmp) / "data" / f"{name}.json").read_text(encoding="utf-8"))
            preview = read("home")
            library = read("library")
            self.assertEqual(preview["meta"]["site"]["data_version"], read("version")["version"])
            self.assertEqual(len(read("items")), len(library["items"]))
            self.assertEqual(len(read("index")["items"]), len(library["items"]))
            self.assertTrue(all("abstract" not in item and "quality_dimensions" not in item for item in preview["items"]))
            self.assertEqual(sum(map(len, preview["recent"].values())), len(data["items"]))
            self.assertLessEqual(len(preview["meta"]["source_health"]), 6)
            self.assertTrue(all("description" not in t for t in preview["meta"]["tracks"]))
            full = {item["id"]: item for item in library["items"]}
            for card in preview["items"]:
                # 首屏详情应当能立即打开原文，链接必须逐一匹配同一条目录记录。
                self.assertEqual(card.get("url"), full[card["id"]].get("url"))
                self.assertNotIn("related_versions", card)
                self.assertEqual(card.get("title"), full[card["id"]]["title"])
                self.assertEqual(card.get("first_seen_at"), full[card["id"]]["first_seen_at"])
                if not card.get("summary_zh"):
                    self.assertEqual(card.get("key_finding"), full[card["id"]].get("key_finding"))

    def test_failed_feeds_keep_primary_status_and_skip_recent_fallback(self):
        info = {"nature_main": {"status": "degraded", "skipped": True},
                "science_main": {"status": "ok"}, "nature_ni": {"status": "degraded"}}
        grouped = {"nature_main": [{"id": "article"}], "nature_ni": []}
        with patch("ai4s.sources.journal_recovery._query", return_value=(grouped, True)) as fetch:
            self.assertEqual(recover_journals(self.now, info, {}), [{"id": "article"}])
            self.assertEqual(info["nature_main"]["status"], "degraded")
            self.assertEqual(info["nature_main"]["fallback"]["status"], "ok")
            self.assertEqual(info["nature_ni"]["fallback"]["status"], "empty")
            self.assertNotIn("fallback", info["science_main"])
            self.assertFalse(recover_journals(self.now, info, info))
            self.assertEqual(fetch.call_count, 1)

    def test_index_failure_is_not_zero_hits(self):
        info = {"nature_main": {"status": "degraded"}}
        with patch("ai4s.sources.journal_recovery._query", side_effect=TimeoutError):
            self.assertFalse(recover_journals(self.now, info, {}))
        self.assertEqual(info["nature_main"]["fallback"]["status"], "error")
        with patch("ai4s.sources.journal_recovery._query", return_value=({}, False)):
            self.assertFalse(recover_journals(self.now, info, {}))
        self.assertEqual(info["nature_main"]["fallback"]["status"], "partial")

    def test_issn_mapping_and_attribution_require_exact_id(self):
        self.assertEqual(len(JOURNAL_IDS), len(set(JOURNAL_IDS.values())))
        self.assertTrue(set(JOURNAL_IDS).issubset({a.source_id for a in ADAPTERS}))
        info = {"nature_medicine": {"status": "degraded"}}
        article = {"title": "Machine learning for clinical diagnosis", "id": "123", "source": "MED",
                   "firstPublicationDate": "2026-12-26",
                   "journalInfo": {"journal": {"title": "Nature medicine", "essn": "1546-170X"}}}
        other = {**article, "id": "456", "journalInfo": {"journal": {"title": "Nature medicine", "essn": "other"}}}
        with patch("ai4s.sources.journal_recovery.requests.get") as request:
            request.return_value.json.return_value = {"hitCount": 2, "resultList": {"result": [article, other]}}
            rows = recover_journals(self.now, info, {})
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["source"], "nature_medicine")
        self.assertEqual(rows[0]["retrieved_via"], "europepmc")
        self.assertEqual(rows[0]["meta"]["europepmc_id"], "123")
