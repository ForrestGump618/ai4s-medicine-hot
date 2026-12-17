import unittest
from pathlib import Path


class WebV2Tests(unittest.TestCase):
    def test_web_renders_v2_quality_dimensions_and_event_identity_without_inventing_missing_values(self):
        root = Path(__file__).resolve().parents[1]
        js = (root / "web" / "assets" / "app.js").read_text(encoding="utf-8")
        css = (root / "web" / "assets" / "app.css").read_text(encoding="utf-8")
        for token in ("qualityDimensionsHtml", "quality_dimensions", "biomedical_relevance", "technical_innovation", "c.importance != null", "version_history", "update_count", "item.topics"):
            self.assertIn(token, js)
        self.assertIn("score === null ? '未评估'", js)
        self.assertIn(".quality-dimensions", css)
        self.assertIn(".story-importance", css)


if __name__ == "__main__":
    unittest.main()
