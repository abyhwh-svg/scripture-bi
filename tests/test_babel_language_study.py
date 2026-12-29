"""Check the original illustrations, source boundaries, and interactive study wiring."""
from pathlib import Path
import importlib.util
import unittest

from babel_language_study import (ART, ASSETS, CATALOG, REFERENCES, SOURCES, STAGES,
    chapter_url, content, stage_for_timeline)

ROOT = Path(__file__).resolve().parents[1]

class BabelLanguageStudyTests(unittest.TestCase):
    def test_all_stages_have_images_and_references(self):
        self.assertEqual(STAGES, ("babel", "promise", "pentecost", "translation", "modern"))
        self.assertEqual(len(set(ASSETS.values())), 3)
        for stage in STAGES:
            self.assertTrue((ART / ASSETS[stage]).is_file())
            self.assertEqual((ART / ASSETS[stage]).read_bytes()[8:12], b"WEBP")
            self.assertEqual(len(content()["stages"][stage]), 4)
            self.assertGreaterEqual(len(REFERENCES[stage]), 2)
            for ref in REFERENCES[stage]:
                self.assertTrue(chapter_url(ref).startswith("https://www.jw.org/"))
                self.assertTrue(chapter_url(ref).endswith(f"/{ref[1]}/"))
            self.assertTrue(all(url.startswith("https://") for _, url in SOURCES[stage]))

    def test_distinguishes_account_tradition_and_interpretation(self):
        s = content()["stages"]
        self.assertIn(("Genesis", 11, "1–9"), REFERENCES["babel"])
        self.assertIn("Josephus", s["babel"][3])
        self.assertIn("Genesis gives no exact tower shape", s["babel"][3])
        self.assertIn("not evidence that Hebrew was the original language", s["promise"][3])
        self.assertIn(("Acts", 2, "1–11"), REFERENCES["pentecost"])
        self.assertIn("does not end the existence of many languages", s["pentecost"][3])
        self.assertIn("not proof of uninterrupted", s["translation"][3])
        self.assertIn("November 4, 2019", s["modern"][2])
        self.assertIn("1,000 languages, including 100 sign languages", s["modern"][2])
        self.assertIn("not today's exact language count", s["modern"][3])

    def test_integration_without_extra_top_level_navigation(self):
        self.assertEqual(stage_for_timeline("flood"), "babel")
        self.assertEqual(stage_for_timeline("congregation"), "pentecost")
        self.assertEqual(stage_for_timeline("kingdom"), "modern")
        self.assertIn("language_study_panel(f", (ROOT/"bible_message_timeline.py").read_text())
        self.assertIn('if book in {"Genesis", "Acts"}:', (ROOT/"book_study.py").read_text())
        self.assertIn("translation for the selected language is pending", (ROOT/"babel_language_study.py").read_text())
        self.assertEqual(content("zz"), CATALOG["en"])

    def test_authored_locale_parity(self):
        for locale, row in CATALOG.items():
            self.assertEqual(set(row), set(CATALOG["en"]), locale)
            self.assertEqual(set(row["stages"]), set(STAGES), locale)
            for stage in STAGES:
                self.assertEqual(len(row["stages"][stage]), 4, (locale, stage))
                self.assertTrue(all(row["stages"][stage]), (locale, stage))

    @unittest.skipUnless(importlib.util.find_spec("streamlit"), "Streamlit not installed")
    def test_selectable_pentecost_stage(self):
        from streamlit.testing.v1 import AppTest
        app = AppTest.from_string(
            "from babel_language_study import language_study_panel\nlanguage_study_panel('language_test', expanded=True)",
            default_timeout=90,
        ).run()
        self.assertFalse(list(app.exception), str(app.exception))
        self.assertEqual(app.radio(key="language_test_stage").value, "babel")
        app.radio(key="language_test_stage").set_value("pentecost").run()
        self.assertFalse(list(app.exception), str(app.exception))
        self.assertEqual(app.radio(key="language_test_stage").value, "pentecost")
        self.assertTrue(any("does not end the existence of many languages" in info.value for info in app.info))

if __name__ == "__main__":
    unittest.main()
