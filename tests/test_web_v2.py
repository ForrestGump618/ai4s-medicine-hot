import unittest
from html.parser import HTMLParser
from pathlib import Path


class _NetworkLinksParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.entries = []
        self._entry = None
        self._field = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        classes = attrs.get("class", "").split()
        if tag in {"a", "div"} and "network-link" in classes:
            self._entry = {
                "tag": tag,
                "attrs": attrs,
                "classes": classes,
                "strong": "",
                "small": "",
                "icon": None,
                "svg": False,
                "arrow": False,
                "current": False,
            }
            self.entries.append(self._entry)
        elif self._entry is not None:
            if tag in {"strong", "small"}:
                self._field = tag
            elif tag == "svg":
                self._entry["svg"] = True
            elif tag == "span":
                if "network-icon" in classes:
                    self._entry["icon"] = next((c for c in classes if c != "network-icon"), None)
                elif "network-arrow" in classes:
                    self._entry["arrow"] = True
                elif "network-current" in classes:
                    self._entry["current"] = True

    def handle_endtag(self, tag):
        if self._entry is None:
            return
        if tag in {"strong", "small"}:
            self._field = None
        if tag == self._entry["tag"]:
            self._entry = None

    def handle_data(self, data):
        if self._entry is not None and self._field:
            self._entry[self._field] += data.strip()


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

    def test_network_menu_lists_all_four_sites_and_keeps_ai4s_current(self):
        root = Path(__file__).resolve().parents[1]
        html = (root / "web" / "index.html").read_text(encoding="utf-8")
        parser = _NetworkLinksParser()
        parser.feed(html)
        entries = parser.entries

        self.assertEqual(
            [(entry["strong"], entry["small"]) for entry in entries],
            [
                ("Echo · 博客", "学习、记录与思考"),
                ("AI4S 雷达", "医学 AI 研究索引"),
                ("临床证据雷达", "指南与关键临床试验"),
                ("BioLib", "形式化生物学与自动发现"),
            ],
        )
        self.assertEqual([entry["icon"] for entry in entries], ["blog", "ai4s", "clinical", "biolib"])
        self.assertEqual([entry["attrs"].get("role") for entry in entries], ["menuitem"] * 4)
        self.assertEqual([entry["svg"] for entry in entries], [False, True, True, True])
        self.assertEqual([entry["arrow"] for entry in entries], [True, False, True, True])
        self.assertEqual(
            {entry["strong"]: entry["attrs"].get("href") for entry in entries},
            {
                "Echo · 博客": "https://forrestgump618.github.io/",
                "AI4S 雷达": None,
                "临床证据雷达": "https://forrestgump618.github.io/clinical-evidence-radar/",
                "BioLib": "https://forrestgump618.github.io/BioLib/",
            },
        )

        current = [entry for entry in entries if "is-current" in entry["classes"]]
        self.assertEqual(len(current), 1)
        self.assertEqual(current[0]["tag"], "div")
        self.assertEqual(current[0]["strong"], "AI4S 雷达")
        self.assertEqual(current[0]["attrs"].get("aria-current"), "page")
        self.assertTrue(current[0]["current"])
        self.assertFalse(current[0]["arrow"])

    def test_biolib_styling_menu_footer_about_footer_and_readme_are_integrated(self):
        root = Path(__file__).resolve().parents[1]
        html = (root / "web" / "index.html").read_text(encoding="utf-8")
        css = (root / "web" / "assets" / "app.css").read_text(encoding="utf-8")
        js = (root / "web" / "assets" / "app.js").read_text(encoding="utf-8")
        readme = (root / "README.md").read_text(encoding="utf-8")

        self.assertIn(".network-icon.biolib { background: #6d4bd8; }", css)
        self.assertIn("ECHO · AI4S · CLINICAL EVIDENCE · BIOLIB", html)
        start = js.index('<footer class="about-footer">')
        footer = js[start:js.index("</footer>", start) + len("</footer>")]
        self.assertIn(
            '<a href="https://forrestgump618.github.io/BioLib/" target="_blank" rel="noopener noreferrer">BioLib</a>',
            footer,
        )
        self.assertIn("[BioLib](https://forrestgump618.github.io/BioLib/)", readme)
        self.assertIn("形式化生物学与自动发现", readme)


if __name__ == "__main__":
    unittest.main()
