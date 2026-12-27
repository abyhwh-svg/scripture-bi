import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

class OriginalVisualTests(unittest.TestCase):
    def test_catalog_assets_and_reference_integrity(self):
        entries = json.loads((ROOT / "source_visuals.json").read_text())
        self.assertEqual(len(entries), 64)
        self.assertEqual(len({e["id"] for e in entries}), len(entries))
        for e in entries:
            self.assertTrue(e["title"] and e["note"] and e["keywords"])
            self.assertTrue(e["chapters"])
            self.assertIn(e["language"], {"en", "de", "he", "hi", "uz"})
            self.assertTrue(all(ref["chapters"] and min(ref["chapters"]) > 0 for ref in e["chapters"]))
            f = ROOT / "assets" / "study" / "originals" / e["asset"]
            self.assertTrue(f.is_file(), f)
            self.assertEqual(f.read_bytes()[:4], b"RIFF", f)
            self.assertEqual(f.read_bytes()[8:12], b"WEBP", f)
    def test_in_context_not_separate_gallery(self):
        book = (ROOT / "book_study.py").read_text()
        canon = (ROOT / "canon.py").read_text()
        self.assertIn('visual_sources(f"{key}_{book}", book=book)', book)
        self.assertIn('melchizedek_study(f"{key}_{book}")', book)
        self.assertIn('visual_sources("canon_christendom_sources", ids=CANON_IDS)', canon)
        self.assertIn('visual_sources("canon_jewish_sources", ids=', canon)
        src = (ROOT / "source_visuals.py").read_text()
        self.assertIn("query.casefold().split()", src)
        self.assertIn("chapter_link(ref", src)
        self.assertIn("st.image",src)

if __name__ == "__main__":
    unittest.main()
