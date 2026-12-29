"""Responsive Health atlas and evidence-preserving interactive payload."""
import unittest
from pathlib import Path
from health_study import visual_studio_content, OPTIONS, OLD, NEW, DPA_HISTORY, HLC_HISTORY, HEALTH_LOCALES

ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / "health_visuals_component/index.html").read_text(encoding="utf-8")

class HealthAtlasTests(unittest.TestCase):
    def test_atlas_order_and_responsive_layout(self):
        positions = [HTML.index('class="atlas-card '+name+'"') for name in
                     ("atlas-parts", "atlas-medical", "atlas-center", "atlas-old", "atlas-new")]
        self.assertEqual(positions, sorted(positions))
        self.assertIn('grid-template-areas:"center center" "parts medical" "old new"', HTML)
        self.assertIn('repeat(4,minmax(0,1fr))', HTML)
        self.assertIn('prefers-reduced-motion', HTML)
        self.assertIn("symbol:'blood',blood:'alcohol',alcohol:'symbol'", HTML)
        self.assertIn('id="dpa-strip"', HTML)
        self.assertIn('id="hlc-strip"', HTML)
        self.assertLess(HTML.index('id="hlc-strip"'), HTML.index('aria-labelledby="care-title"'))

    def test_source_and_locale_parity(self):
        en = visual_studio_content()["atlas"]
        self.assertEqual([item["url"] for item in en["options"]], [x[2] for x in OPTIONS])
        self.assertEqual([item["ref"] for item in en["old"]], [x[0] for x in OLD])
        self.assertEqual([item["ref"] for item in en["new"]], [x[0] for x in NEW])
        for key, milestones in (("dpa", DPA_HISTORY), ("hlc", HLC_HISTORY)):
            self.assertEqual([item["date"] for item in en[key]["items"]], [x[0] for x in milestones])
            self.assertEqual([item["url"] for item in en[key]["items"]], [x[2] for x in milestones])
        for locale in HEALTH_LOCALES:
            atlas = visual_studio_content(locale)["atlas"]
            self.assertEqual([x["id"] for x in atlas["options"]], [x["id"] for x in en["options"]])
            self.assertEqual([x["url"] for x in atlas["options"]], [x["url"] for x in en["options"]])
            self.assertNotEqual(atlas["medicalTitle"], en["medicalTitle"], locale)

if __name__ == "__main__":
    unittest.main()
