import unittest

from ai4s.publish import home_snapshot


class CardLinkTests(unittest.TestCase):
    def test_home_keeps_source_without_full_record(self):
        meta = {"tracks": [], "latest_run": {"status": "ok"}}
        row = {"id": "m100", "url": "https://example.org/paper", "abstract": "long"}
        card = home_snapshot(meta, [row], {})["items"][0]
        self.assertEqual(card["url"], row["url"])
        self.assertNotIn("abstract", card)
