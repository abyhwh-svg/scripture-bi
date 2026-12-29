"""Update 160: compact evidence comparison, provenance and routing."""
import ast
from pathlib import Path
import unittest
from atlas_evidence import catalog, evidence_content, open_evidence, CHRONICLE_URL, REFS

ROOT = Path(__file__).resolve().parents[1]

class AtlasEvidenceTests(unittest.TestCase):
    def test_catalogs_are_complete_for_authored_locales(self):
        self.assertEqual(len(catalog()), 22)
        expected = set(catalog()["en"])
        for code, value in catalog().items():
            self.assertEqual(set(value), expected, code)
            self.assertTrue(all(isinstance(v, str) and v.strip() for v in value.values()), code)
        self.assertEqual(evidence_content("nv"), catalog()["en"])

    def test_distinguishes_prophecy_and_historical_attestation(self):
        row = evidence_content("en")
        self.assertIn("traditional biblical dating", row["scriptural_summary"])
        self.assertIn("Cyrus", row["scriptural_summary"])
        self.assertIn("200", row["scriptural_summary"])
        self.assertIn("539 BCE", row["academic_summary"])
        self.assertIn("other evidence", row["academic_summary"])
        self.assertIn("political perspectives", row["academic_summary"])
        self.assertIn("sixth century BCE", row["dating_note"])
        self.assertIn("traditional authorship", row["dating_note"])
        self.assertIn(("Isaiah", 44, "27–28"), REFS)
        self.assertIn(("Isaiah", 45, "1–3"), REFS)
        self.assertTrue(CHRONICLE_URL.startswith("https://artsandculture.google.com/"))

    def test_routes_do_not_reset_language_or_entrance(self):
        state = {"ns_network_language": "he", "atlas_open": True}
        open_evidence(state, "scriptural")
        self.assertEqual(state["atlas_page"], "Prophecy")
        self.assertEqual(state["prophecy_topic"], "Babylon")
        open_evidence(state, "academic")
        self.assertEqual(state["atlas_page"], "Archaeology")
        self.assertEqual(state["archaeology_photo_site"], "babylon")
        self.assertEqual(state["ns_network_language"], "he")
        self.assertTrue(state["atlas_open"])
        with self.assertRaises(ValueError):
            open_evidence(state, "unknown")

    def test_home_layout_order_and_no_homepage_images(self):
        app = (ROOT / "app.py").read_text(encoding="utf-8")
        self.assertLess(app.index('with st.container(key="atlas_top_nav"):'), app.index("evidence_panel()"))
        self.assertLess(app.index("evidence_panel()"), app.index('with st.container(key="atlas_testament_globe"):'))
        self.assertLess(app.index('with st.container(key="atlas_testament_globe"):'), app.index("message_timeline_slot ="))
        ast.parse(app)
        module = (ROOT / "atlas_evidence.py").read_text(encoding="utf-8")
        self.assertNotIn("st.image(", module)
        self.assertIn("if locale not in catalog():", module)
        self.assertIn('key="archaeology_photo_site"', (ROOT / "archaeology_photos.py").read_text(encoding="utf-8"))

if __name__ == "__main__":
    unittest.main()
