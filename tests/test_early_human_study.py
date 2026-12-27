import unittest
from streamlit.testing.v1 import AppTest
from early_human_study import (GENEALOGY, ADAM_WITNESS_BCE, FLOOD_WITNESS_BCE,
    SAMPLE_RANGES, SITES, SECTIONS, contains_bce, radiocarbon_figure, ark_map, RESEARCH)

class EarlyHumanStudyTests(unittest.TestCase):
    def test_chronology_and_samples(self):
        self.assertEqual(sum(row[2] for row in GENEALOGY),1656)
        self.assertEqual(ADAM_WITNESS_BCE-FLOOD_WITNESS_BCE,1656)
        self.assertTrue(contains_bce(SAMPLE_RANGES["Sample 1"], FLOOD_WITNESS_BCE))
        self.assertFalse(contains_bce(SAMPLE_RANGES["Sample 2"], FLOOD_WITNESS_BCE))
        chart=radiocarbon_figure()
        self.assertEqual(list(chart.data[0].x),[-2410,-2269])
        self.assertEqual(list(chart.data[1].x),[-2349,-2193])
        self.assertEqual(chart.layout.shapes[0].x0,-2370)
        self.assertNotEqual(SITES["Durupınar formation"][:2],SITES["Mount Ararat (Ağrı Dağı)"][:2])
        chart=ark_map("Durupınar formation")
        self.assertEqual(list(chart.data[0].marker.size),[11,18])
        self.assertIn("preliminary",RESEARCH["November 24, 2026 — initial radiocarbon results"][0])

    def test_genesis_book_integration(self):
        app=AppTest.from_string(
            "import pandas as pd\nfrom book_study import book_study\n"
            "book_study(pd.read_csv('bible_books_combined.csv').fillna(''),key='book',default='Genesis')",
            default_timeout=60).run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertEqual(app.selectbox(key="book_early_human").value,SECTIONS[0])
        app.selectbox(key="book_early_ancestor").select("Noah").run()
        self.assertFalse(list(app.exception),str(app.exception))
        app.selectbox(key="book_early_human").select(SECTIONS[1]).run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertTrue(any("Quran 2:35" in str(el.value) for el in app.markdown))
        app.selectbox(key="book_early_human").select(SECTIONS[2]).run()
        self.assertFalse(list(app.exception),str(app.exception))
        app.selectbox(key="book_ark_site").select("Durupınar formation").run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertTrue(any("Does not include 2370 BCE" in str(el.value) for el in app.markdown))
        app.selectbox(key="book_ark_research").select("1996 — geological study").run()
        self.assertFalse(list(app.exception),str(app.exception))
        app.selectbox(key="book").select("Ruth").run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertFalse(any(el.key=="book_early_human" for el in app.selectbox))

    def test_ark_research_separate_from_artifacts(self):
        app=AppTest.from_string(
            "from pathlib import Path\nfrom archaeology import research_panel,load_evidence\n"
            "research_panel(load_evidence(Path('.')))",
            default_timeout=60).run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertEqual(app.selectbox(key="archaeology_ark_ark_site").value,"Mount Ararat (Ağrı Dağı)")

if __name__=="__main__":
    unittest.main()
