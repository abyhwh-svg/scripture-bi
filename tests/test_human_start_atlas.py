"""Cinematic Human Start visual atlas and sourced geographic boundaries."""
import unittest
from pathlib import Path
from html.parser import HTMLParser
from human_start_study import (human_atlas_payload, atlas_study, atlas_translation_complete,
    atlas_locale_catalog, locale_catalog, study, translation_complete)

ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / "human_start_atlas_component/index.html").read_text(encoding="utf-8")

class HumanStartAtlasTests(unittest.TestCase):
    def test_cinematic_layout_and_controls(self):
        areas = ["spirit-area", "rank-area", "center-area", "human-area", "restoration-area"]
        positions = [HTML.index('class="area '+area) for area in areas]
        self.assertEqual(positions, sorted(positions))
        self.assertIn("['leaves','garden','globe','map','return','space']", HTML)
        self.assertIn("['spirit','serpent','dragon']", HTML)
        self.assertIn("curtain left", HTML)
        self.assertIn("curtain right", HTML)
        self.assertIn("ctx.setLineDash([5,8])", HTML)
        self.assertIn("prefers-reduced-motion", HTML)
        # The user specified the spirit realm on the left and humanity on the
        # right. RTL keeps the physical composition while text reads RTL.
        self.assertIn('html[dir="rtl"] .visual-grid{direction:ltr}', HTML)
        self.assertIn('html[dir="rtl"] .visual-grid>.area{direction:rtl}', HTML)
        self.assertIn("requestAnimationFrame(mapLoop)", HTML)
        self.assertIn('grid-template-areas:"center center" "spirit rank" "human restoration"', HTML)
        class IDs(HTMLParser):
            def __init__(self):
                super().__init__()
                self.ids=[]
            def handle_starttag(self, tag, attrs):
                attrs=dict(attrs)
                if "id" in attrs:
                    self.ids.append(attrs["id"])
        parser=IDs()
        parser.feed(HTML)
        self.assertEqual(len(parser.ids), len(set(parser.ids)))

    def test_payload_preserves_sources_and_distinctions(self):
        data=human_atlas_payload(lambda s:s,"en")
        self.assertEqual([r["id"] for r in data["rivers"]], ["pishon","gihon","tigris","euphrates"])
        self.assertEqual([r["note"] for r in data["rivers"][:2]], ["Unidentified","Unidentified"])
        self.assertIn("exact location is unknown", data["labels"]["mapNote"])
        self.assertIn("not a kind of angel", data["heavenly"]["description"])
        self.assertIn("not an angelic class", data["labels"]["roleNote"])
        self.assertIn("not a claim", data["spiritNote"])
        self.assertIn("not all obligations", data["labels"]["covenantNote"])
        self.assertEqual([r["id"] for r in data["roles"]], [r["id"] for r in study()["roles"]])
        self.assertEqual([r["id"] for r in data["human"]], ["adam","noah","abraham","law","new"])
        self.assertEqual([r["id"] for r in data["restoration"]], ["heal","feed","life","ransom","earth"])
        self.assertEqual(data["gardenRefs"][0]["label"], "Genesis 2:8–14")
        for item in [data["heavenly"], *data["roles"], *data["human"], *data["restoration"]]:
            self.assertTrue(item["description"])
            self.assertTrue(all(ref["url"].startswith("https://www.jw.org/en/library/bible/study-bible/books/") for ref in item["refs"]))
        countries={f["id"]:f for f in data["countries"]}
        self.assertIn("TUR",countries)
        self.assertGreater(len(countries),7)
        self.assertIn(countries["TUR"]["geometry"]["type"],["Polygon","MultiPolygon"])
        self.assertIn("Tigris",data["modernRivers"])
        self.assertIn("Euphrates",data["modernRivers"])
        self.assertTrue(atlas_translation_complete("en"))
        self.assertFalse(atlas_translation_complete("nv"))

    def test_new_atlas_locales_are_complete(self):
        translated = atlas_locale_catalog()
        expected = {"es", "pt", "fr", "de", "ar", "ja", "zh", "zh-Hant", "hi", "ru", "el", "he", "hy", "uz"}
        self.assertTrue(expected.issubset(translated))
        self.assertTrue(all(set(catalog) == set(translated["es"]) for catalog in translated.values()))
        for code in expected:
            self.assertTrue(translation_complete(code), code)
            self.assertTrue(atlas_translation_complete(code), code)
            combined = {**locale_catalog()[code], **translated[code]}
            data = human_atlas_payload(lambda text: combined.get(text,text), code)
            self.assertNotEqual(data["labels"]["garden"], "The Garden of Eden")
            self.assertNotEqual(data["labels"]["mapNote"], atlas_study()["labels"]["mapNote"])
            for row in [data["heavenly"], *data["human"], *data["restoration"]]:
                self.assertTrue(row["description"] and row["refs"])
                self.assertFalse(any(ref["label"].startswith(("Exodus ", "Galatians ")) for ref in row["refs"]))
            self.assertNotEqual(data["heavenly"]["description"], atlas_study()["heavenly"]["description"])
            # Check the visible content for accidental English fallback, except
            # intentional proper names shared with the source (e.g. Natural Earth).
            for key, label in data["labels"].items():
                self.assertNotEqual(label, atlas_study()["labels"][key], (code, key))
            for key in ("human", "restoration"):
                for row, english in zip(data[key], atlas_study()[key]):
                    self.assertNotEqual(row["title"], english["title"], (code, row["id"]))
                    self.assertNotEqual(row["description"], english["description"], (code, row["id"]))
        self.assertNotEqual(translated["zh"]["The Garden of Eden"], translated["zh-Hant"]["The Garden of Eden"])
        self.assertFalse(atlas_translation_complete("nv"))

    def test_assets_and_page_placement(self):
        for name in ["creation-cinema.webp","earth-spin.webp","earth-still.webp"]:
            self.assertIn(name,HTML)
            path=ROOT/"human_start_atlas_component"/"art"/name
            self.assertTrue(path.is_file(),name)
            self.assertEqual(path.read_bytes()[8:12],b"WEBP",name)
        source=(ROOT/"human_start_study.py").read_text(encoding="utf-8")
        panel=source[source.index("def human_start_panel"):]
        self.assertLess(panel.index("human_atlas_payload(tr, locale)"),panel.index('st.subheader(tr(d["title"]))'))
        self.assertIn("human_start_atlas.json",(ROOT/"app.py").read_text(encoding="utf-8"))

if __name__=="__main__":
    unittest.main()
