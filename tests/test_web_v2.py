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

    def test_archive_calendar_and_adaptive_topic_grid_are_wired(self):
        root = Path(__file__).resolve().parents[1]
        js = (root / "web" / "assets" / "app.js").read_text(encoding="utf-8")
        css = (root / "web" / "assets" / "app.css").read_text(encoding="utf-8")
        for token in ("calendarHtml", "calendar-month", "date-scroller-recent", "archive-row", "archive-calendar", "cal-cell has-brief", "calendar-pop", "popovertarget=\"daily-calendar-pop\"", "positionCalendarPopover", "<span>往日</span>"):
            self.assertIn(token, js)
        self.assertIn("justify-content: center", css)
        self.assertIn(".archive-calendar", css)
        self.assertIn(".calendar-pop:popover-open", css)
        self.assertIn(".calendar-pop .archive-calendar", css)
        self.assertIn("max-width: 356px", css)
        self.assertIn(".topics-page .track-grid { grid-template-columns: repeat(4, minmax(0, 1fr))", css)
        self.assertIn("@media (max-width: 1180px)", css)


if __name__ == "__main__":
    unittest.main()
