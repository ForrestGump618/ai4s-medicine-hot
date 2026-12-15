from __future__ import annotations

import json
import tempfile
import unittest
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from pathlib import Path

from ai4s.config import iso, now_utc
from ai4s.digest import build_digest
from ai4s.pipeline import build_snapshot, load_digest_archive, merge_items, save_state_and_archive
from ai4s.publish import publish
from ai4s.scoring import (
    extract_data_scale, extract_diseases, extract_key_finding, extract_openness, has_ai, has_primary_research_signal,
    is_low_value_title, is_non_research_title, is_relevant, venue_tier,
)
from ai4s.taxonomy import TRACK_BY_ID, classify
from tests.fixtures import sample_raw_items


class ClassificationTests(unittest.TestCase):
    def test_reference_has_twelve_tracks(self):
        self.assertEqual(len(TRACK_BY_ID), 12)

    def test_domain_tracks_do_not_collapse_to_llm(self):
        self.assertEqual(classify("A deep learning model from cell-free DNA methylation for multi-cancer early detection")[0], "molecular-diagnostics")
        self.assertEqual(classify("Single-cell RNA sequencing and Perturb-seq reveal cellular response to perturbation in a virtual cell model")[0], "multiomics-modeling")
        self.assertEqual(classify("Digital pathology whole-slide image foundation model predicts HER2 status in histopathology")[0], "visual-diagnosis")
        self.assertEqual(classify("Electrocardiogram deep learning for intraoperative hypotension and hemodynamic monitoring")[0], "physiological-devices")
        self.assertEqual(classify("Clinical trial eligibility screening with electronic health records and real-world evidence")[0], "trials-realworld")

    def test_taxonomy_covers_new_and_combined_directions(self):
        self.assertEqual(classify("AlphaFold protein structure prediction and generative antibody design")[0], "molecular-design")
        self.assertEqual(classify("QSAR and ADMET modeling for drug repurposing and virtual screening")[0], "drug-pharmacology")
        self.assertEqual(classify("AI agents autonomously plan experiments and control robotic liquid handling in a self-driving laboratory")[0], "autonomous-lab")
        self.assertEqual(classify("Algorithmic bias, patient safety and health equity: governance and regulation of clinical AI")[0], "safety-governance")
        self.assertEqual(classify("A digital twin heart model for disease progression and prognostic risk prediction")[0], "disease-therapeutics")
        self.assertEqual(classify("Individualized radiotherapy response prediction for treatment selection")[0], "disease-therapeutics")
        self.assertEqual(classify("Implementation science and cost-effectiveness for scaling AI across resource-limited health systems")[0], "health-systems")

    def test_three_sections_of_four_tracks(self):
        from ai4s.taxonomy import LAYERS, TRACKS
        self.assertEqual(len(LAYERS), 3)
        for layer in LAYERS:
            self.assertEqual(len([t for t in TRACKS if t["layer"] == layer["id"]]), 4)

    def test_relevance_gate_does_not_treat_every_ai_paper_as_medicine(self):
        self.assertTrue(is_relevant("Deep learning predicts protein structure from sequence."))
        self.assertFalse(is_relevant("A transformer for faster GPU matrix multiplication."))
        self.assertFalse(has_ai("A hospital study of nursing workload."))
        self.assertTrue(has_ai("An AI-enabled ECG screening tool."))

    def test_corrections_are_not_research_items(self):
        self.assertTrue(is_non_research_title("Author Correction: GPT-4 assistance for physicians"))
        self.assertTrue(is_non_research_title("Retraction Note: Machine learning model"))
        self.assertFalse(is_non_research_title("Large language models for rare disease diagnosis"))

    def test_battery_cells_are_not_a_medical_context(self):
        self.assertFalse(is_relevant("Machine learning for leakage-aware testing of battery cells and module conditions"))
        self.assertTrue(is_relevant("Single-cell Perturb-seq deep learning model for cellular perturbation response"))

    def test_research_attributes_are_extracted_from_text(self):
        abstract = "We evaluated 1,248 patients with breast cancer. Code is available at https://github.com/example/model. External validation data are available at https://zenodo.org/record/1"
        self.assertEqual(extract_data_scale("A cohort study", abstract), "1,248 patients")
        self.assertIn("肿瘤", extract_diseases("A cohort study", abstract, {}))
        labels = extract_openness("A cohort study", abstract, {})
        self.assertTrue(any("代码" in x for x in labels))
        self.assertTrue(any("数据" in x for x in labels))

    def test_venue_tier_does_not_match_generic_substrings(self):
        self.assertEqual(venue_tier({"journal": "Military Medical Science Letters"}), "standard")
        self.assertEqual(venue_tier({"journal": "Journal of Medical and Multidisciplinary Healthcare Research"}), "standard")
        self.assertEqual(venue_tier({"journal": "Nature Machine Intelligence"}), "landmark")
        self.assertEqual(venue_tier({"journal": "Nature Communications"}), "landmark")
        self.assertEqual(venue_tier({"journal": "BMJ Open Ophthalmology"}), "specialty")

    def test_primary_research_and_low_value_screens(self):
        self.assertFalse(has_primary_research_signal(
            "Generative Artificial Intelligence in Internal Medicine",
            "Objective: To synthesize evidence. Methodology: This systematic review was conducted following PRISMA guidelines.",
            "系统综述",
        ))
        self.assertFalse(has_primary_research_signal("Boltzmann Is All You Need", "Boltzmann defined entropy as the logarithm of physical microstates.", "预印本"))
        self.assertTrue(has_primary_research_signal("A clinical model", "We trained a model on 1,000 patients. Results: AUC 0.91.", "队列研究"))
        self.assertTrue(is_low_value_title("Artificial Intelligence in Pharmacology Education: A Narrative Review"))
        self.assertTrue(is_low_value_title("AI-Supported Patient Safety Training"))


class PipelineTests(unittest.TestCase):
    def setUp(self):
        self.now = datetime(2026, 12, 15, 7, 0, tzinfo=timezone.utc)
        self.items = sample_raw_items(self.now)
        self.raw = list(self.items)
        self.run_info = {
            "pubmed": {"status": "ok", "fetched": 3, "error": "", "duration_ms": 10},
            "clinicaltrials": {"status": "ok", "fetched": 1, "error": "", "duration_ms": 10},
            "medrxiv": {"status": "ok", "fetched": 1, "error": "", "duration_ms": 10},
            "biorxiv": {"status": "error", "fetched": 0, "error": "timeout fixture", "duration_ms": 10},
        }

    def test_cross_source_merge_keeps_primary_and_source_list(self):
        raw = list(self.raw)
        duplicate = dict(raw[0])
        duplicate.update({"source": "medrxiv", "source_name": "medRxiv 预印本", "external_id": "10.1101/duplicate", "abstract": "shorter", "url": "https://doi.org/10.1101/duplicate", "item_type": "preprint"})
        raw.append(duplicate)
        merged = merge_items(raw)
        target = next(i for i in merged if i["title"].startswith("A deep learning model for multi-cancer"))
        self.assertEqual(target["source"], "pubmed")
        self.assertEqual(target["source_count"], 2)
        self.assertEqual({s["source"] for s in target["sources"]}, {"pubmed", "medrxiv"})

    def test_repository_records_and_commentary_are_not_peer_reviewed_papers(self):
        raw = list(self.raw)
        repo = dict(raw[0]); repo.update({"external_id": "zenodo.1", "venue": "Zenodo (CERN European Organization)", "source": "openalex", "url": "https://zenodo.org/records/1", "source_name": "OpenAlex 学术索引"})
        raw.append(repo)
        raw.append({**raw[0], "external_id": "editorial-1", "title": "Editorial: AI in clinical practice", "meta": {"journal": "The Lancet", "publication_types": ["Editorial"]}})
        merged = merge_items(raw)
        self.assertEqual(len(merged), 4)
        self.assertFalse(any("Zenodo" in (i.get("venue") or "") for i in merged))

    def test_duplicate_index_records_do_not_inflate_heat(self):
        single = build_snapshot(self.now, raw_items=list(self.raw), run_info=self.run_info, previous_seen={"items": {}}, digests={}, verbose=False)
        raw = list(self.raw)
        dup = dict(raw[0]); dup.update({"source": "openalex", "source_name": "OpenAlex 学术索引", "external_id": "oa-dup", "url": "https://openalex.org/dup"})
        raw.append(dup)
        twice = build_snapshot(self.now, raw_items=raw, run_info=self.run_info, previous_seen={"items": {}}, digests={}, verbose=False)
        a = next(i for i in single["items"] if i["id"] == next(x["id"] for x in single["items"] if x["title"].startswith("A deep learning model for multi-cancer")))
        b = next(i for i in twice["items"] if i["title"].startswith("A deep learning model for multi-cancer"))
        self.assertEqual(a["heat"], b["heat"])
        self.assertEqual(b["evidence_score"], a["evidence_score"])
        self.assertEqual(b["source_count"], 2)
        self.assertIn("不计作独立证据", b["heat_reason"])

    def test_build_snapshot_enriches_and_is_deterministic(self):
        data = build_snapshot(self.now, raw_items=self.raw, run_info=self.run_info, previous_seen={"items": {}}, digests={}, verbose=False)
        self.assertEqual(data["run"]["status"], "partial")
        self.assertEqual(data["meta"]["stats"]["total"], 4)
        self.assertGreaterEqual(data["meta"]["stats"]["featured"], 1)
        trial = next(i for i in data["items"] if i["item_type"] == "trial")
        self.assertEqual(trial["topic_id"], "visual-diagnosis")
        self.assertIn("不代表疗效", trial["summary_cn"])
        self.assertFalse(trial["featured"])
        self.assertNotIn("阅读时请重点", trial["summary_cn"])
        self.assertTrue(all(i["heat"] >= 0 and i["editorial_score"] <= 100 for i in data["items"]))
        self.assertEqual(len(data["meta"]["tracks"]), 12)

    def test_key_finding_uses_labelled_conclusion(self):
        self.assertEqual(extract_key_finding("Background: x. RESULTS: y. CONCLUSIONS: Deep learning improved detection."), "Deep learning improved detection.")

    def test_key_finding_ignores_word_conclusions_in_prose(self):
        abstract = "RECENT FINDINGS: Two reviews reached opposing conclusions. Controlled data argue against nebulized heparin in inhalation injury. Machine learning models are emerging."
        finding = extract_key_finding(abstract)
        self.assertTrue(finding.startswith("Controlled data argue"))
        self.assertNotIn("RECENT FINDINGS", finding)

    def test_editorial_commentary_is_not_featured(self):
        raw = [dict(self.raw[0])]
        raw[0]["meta"] = {"journal": "The Lancet Digital Health", "publication_types": ["Editorial"]}
        raw[0]["title"] = "A commentary on AI in clinical practice"
        raw[0]["published_at"] = iso(self.now)
        data = build_snapshot(self.now, raw_items=raw, run_info=self.run_info, previous_seen={"items": {}}, digests={}, verbose=False)
        # Commentary/editorial metadata is not a research record and is excluded.
        self.assertEqual(data["items"], [])

    def test_digest_fallback_does_not_count_old_items_as_new(self):
        old = self.now - timedelta(days=2)
        data = build_snapshot(old, raw_items=self.raw, run_info=self.run_info, previous_seen={"items": {}}, digests={}, verbose=False)
        digest = build_digest(data["items"], self.now, data["health"])
        self.assertEqual(digest["new_count"], 0)
        self.assertTrue(digest["fallback_used"])
        self.assertGreater(len(digest["items"]), 0)
        self.assertIn("不计入今日新增", digest["overview"])

    def test_digest_does_not_pad_with_unfeatured_records(self):
        data = build_snapshot(self.now, raw_items=self.raw, run_info=self.run_info, previous_seen={"items": {}}, digests={}, verbose=False)
        weak = [{**i, "featured": False} for i in data["items"]]
        digest = build_digest(weak, self.now, data["health"])
        self.assertEqual(digest["selected_count"], 0)
        self.assertEqual(digest["items"], [])
        self.assertIn("没有达到推荐标准", digest["overview"])

    def test_publish_creates_parseable_rss_and_json(self):
        data = build_snapshot(self.now, raw_items=self.raw, run_info=self.run_info, previous_seen={"items": {}}, digests={}, verbose=False)
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            publish(data, out)
            meta = json.loads((out / "data" / "meta.json").read_text(encoding="utf-8"))
            self.assertEqual(meta["schema"], 1)
            items = json.loads((out / "data" / "items.json").read_text(encoding="utf-8"))
            self.assertEqual(len(items), 4)
            self.assertTrue((out / "data" / "digest.json").exists())
            self.assertTrue((out / "llms.txt").exists())
            root = ET.fromstring((out / "feed.xml").read_text(encoding="utf-8"))
            self.assertEqual(root.tag, "rss")
            self.assertGreaterEqual(len(root.findall("./channel/item")), 4)
            self.assertTrue((out / "feeds/molecular-diagnostics.xml").exists())
            self.assertTrue((out / "feeds/autonomous-lab.xml").exists())
            self.assertTrue((out / "feeds/safety-governance.xml").exists())
            self.assertTrue((out / "feeds/health-systems.xml").exists())

    def test_previous_seen_preserves_first_seen_and_trend_memory(self):
        first = build_snapshot(self.now, raw_items=self.raw, run_info=self.run_info, previous_seen={"items": {}}, digests={}, verbose=False)
        seen = {i["id"]: {"first_seen": i["first_seen_at"], "last_seen": i["last_seen_at"], "last_heat": i["heat"]} for i in first["items"]}
        later = self.now + timedelta(hours=6)
        second = build_snapshot(later, raw_items=self.raw, run_info=self.run_info, previous_seen={"items": seen}, digests={}, verbose=False)
        self.assertEqual({i["id"]: i["first_seen_at"] for i in first["items"]}, {i["id"]: i["first_seen_at"] for i in second["items"]})

    def test_noop_refresh_keeps_version_seen_and_digest_stable(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); state = root / "state"; archive = root / "archive"; dist = root / "dist"
            first = build_snapshot(self.now, raw_items=self.raw, run_info=self.run_info, previous_seen={"items": {}}, digests={}, verbose=False)
            save_state_and_archive(first, state_dir=state, archive_dir=archive, dist_dir=dist, previous_seen={"items": {}})
            self.assertTrue((archive / "research_history.json").exists())
            seen1 = json.loads((state / "seen.json").read_text(encoding="utf-8"))
            archive1 = load_digest_archive(archive)
            second = build_snapshot(self.now + timedelta(minutes=2), raw_items=self.raw, run_info=self.run_info, previous_seen=seen1, digests=archive1, verbose=False)
            self.assertEqual(first["meta"]["site"]["data_version"], second["meta"]["site"]["data_version"])
            self.assertEqual(first["digest"]["generated_at"], second["digest"]["generated_at"])
            save_state_and_archive(second, state_dir=state, archive_dir=archive, dist_dir=dist, previous_seen=seen1)
            seen2 = json.loads((state / "seen.json").read_text(encoding="utf-8"))
            self.assertEqual(seen1, seen2)


if __name__ == "__main__":
    unittest.main()
