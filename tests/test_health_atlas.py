"""Responsive Health atlas and evidence-preserving interactive payload."""
import unittest
from pathlib import Path
from health_study import visual_studio_content, OPTIONS, OLD, NEW, DPA_HISTORY, HLC_HISTORY, HEALTH_LOCALES

ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / "health_visuals_component/index.html").read_text(encoding="utf-8")

class HealthAtlasTests(unittest.TestCase):
    def test_atlas_order_and_responsive_layout(self):
        positions = [HTML.index('class="atlas-card '+name) for name in
                     ("atlas-parts", "atlas-medical", "atlas-center", "atlas-old", "atlas-new")]
        self.assertEqual(positions, sorted(positions))
        self.assertIn('grid-template-areas:"center center" "parts medical" "old new"', HTML)
        self.assertIn('repeat(4,minmax(0,1fr))', HTML)
        self.assertIn('prefers-reduced-motion', HTML)
        self.assertIn("symbol:'blood',blood:'alcohol',alcohol:'symbol'", HTML)
        self.assertIn('id="dpa-strip"', HTML)
        self.assertIn('id="hlc-strip"', HTML)
        self.assertLess(HTML.index('id="hlc-strip"'), HTML.index('aria-labelledby="care-title"'))

    def test_visual_first_markup(self):
        from html.parser import HTMLParser
        class Inventory(HTMLParser):
            def __init__(self):
                super().__init__()
                self.ids = []
                self.parts = set()
                self.hidden = set()
            def handle_starttag(self, tag, attrs):
                attrs = dict(attrs)
                if "id" in attrs:
                    self.ids.append(attrs["id"])
                    if "hidden" in attrs:
                        self.hidden.add(attrs["id"])
                if "data-part" in attrs:
                    self.parts.add(attrs["data-part"])
        parser = Inventory()
        parser.feed(HTML)
        self.assertEqual(len(parser.ids), len(set(parser.ids)))
        self.assertEqual(parser.parts, {"plasma", "white", "platelets", "red"})
        self.assertTrue({"part-detail", "medical-readout"} <= parser.hidden)
        for name in ("ecg-trace", "heartHalo", "cinemaPan", "medical-tile", "medical-name",
                     "cinematicScriptures", "art/ancient-food.webp", "art/ancient-wash.webp",
                     "art/peter-vision.webp"):
            self.assertIn(name, HTML)
        self.assertIn("demo.innerHTML=sketches[item.id]", HTML)
        self.assertIn("b.append(title,demo)", HTML)
        # An image preview must exist in every medical title without a click.
        for key in ("pbm", "iron", "epo", "salvage", "loss"):
            self.assertIn(key+":'", HTML)
        self.assertIn("prefers-reduced-motion", HTML)
        self.assertIn("animation-play-state:paused", HTML)
        self.assertIn('class="ecg-trace" aria-hidden="true"', HTML)
        self.assertIn('.film-stage[data-scene="blood"] .ecg-trace', HTML)
        self.assertIn('.film-stage[data-scene="alcohol"] .ecg-trace', HTML)
        self.assertIn("salvage-loop", HTML)
        self.assertIn("returnSignal", HTML)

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
