import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

class ReviewedVisualTests(unittest.TestCase):
    def test_local_image_and_audit(self):
        image = ROOT / "assets/study/matsya-and-manu-1840.jpg"
        self.assertTrue(image.is_file())
        self.assertEqual(image.read_bytes()[:3], b"\xff\xd8\xff")
        audit = (ROOT / "ORIGINAL_VISUAL_AUDIT.md").read_text(encoding="utf-8")
        self.assertEqual(audit.count("Topic addressed; original withheld"), 9)
        self.assertIn("The nine original files were **not** published", audit)
        self.assertIn("commons.wikimedia.org/wiki/File:Matsya_and_Manu.jpg",audit)

    def test_figure_and_melchizedek_controls(self):
        from streamlit.testing.v1 import AppTest
        from reviewed_visual_studies import LIFESPANS, OVERLAP, shem_figure
        self.assertEqual(LIFESPANS, (("Shem",2468,1868),("Abraham",2018,1843)))
        self.assertEqual(OVERLAP, 150)
        fig = shem_figure()
        self.assertEqual(list(fig.data[0].x), [-2468,-1868])
        self.assertEqual(list(fig.data[1].x), [-2018,-1843])
        app = AppTest.from_string("from reviewed_visual_studies import melchizedek_study\nmelchizedek_study('review')").run()
        self.assertFalse(list(app.exception),str(app.exception))
        app.selectbox(key="review_melchizedek_evidence").select("Shem and Abraham").run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertTrue(any("2468 BCE" in str(el.value) for el in app.markdown))

    def test_bilingual_comparison_and_reviewed_studies(self):
        from streamlit.testing.v1 import AppTest
        app = AppTest.from_string("from reviewed_visual_studies import reviewed_visual_panel\nreviewed_visual_panel('review',('abraham','history','testimony','ransom'))").run()
        self.assertFalse(list(app.exception),str(app.exception))
        app.radio(key="review_abraham_abraham_lang").set_value("Español").run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertTrue(any("Génesis describe" in str(el.value) for el in app.markdown))
        app.selectbox(key="review_testimony_testimony_pick").select("lds").run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertTrue(any("four firsthand accounts" in str(el.value) for el in app.markdown))
        app.selectbox(key="review_ransom_ransom_pick").select("Roman archaeological evidence").run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertTrue(any("Fenstanton discovery" in str(el.value) for el in app.markdown))

if __name__ == "__main__":
    unittest.main()
