import unittest
from streamlit.testing.v1 import AppTest
from jewish_roots import CANON_COUNTS, WRITERS, ADDITIONS, MILESTONES, MANUSCRIPTS, SECTIONS

class JewishRootsTests(unittest.TestCase):
    def test_data_and_evidence(self):
        self.assertEqual(sum(CANON_COUNTS.values()), 24)
        self.assertEqual(39+27,66)
        self.assertEqual(set(WRITERS), {"Matthew","Mark","Luke","John","Paul","James","Peter","Jude"})
        self.assertIn("uncertain", WRITERS["Luke"][1])
        self.assertIn("not Judas Iscariot", WRITERS["Jude"][1])
        self.assertEqual(len(ADDITIONS),4)
        self.assertIn("Nicaea",MILESTONES["325 CE"][0])
        self.assertIn("do not establish",MILESTONES["325 CE"][1])
        self.assertIn("modern translation",MANUSCRIPTS["Emphatic Diaglott"][1])

    def test_context_integration(self):
        app = AppTest.from_string("from context_research import authorship_panel\nauthorship_panel()",default_timeout=60).run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertEqual(app.selectbox(key="context_authorship_roots_section").value, SECTIONS[1])
        for name in ("Luke","Jude"):
            app.selectbox(key="context_authorship_roots_writer").select(name).run()
            self.assertFalse(list(app.exception),str(app.exception))
            self.assertTrue(any(WRITERS[name][1] in str(el.value) for el in app.markdown))

    def test_canon_departments(self):
        app = AppTest.from_string("from canon import canon_panel\ncanon_panel()",default_timeout=60).run()
        for department in ("Jewish","Christendom"):
            app.button(key="department_"+department).click().run()
            self.assertFalse(list(app.exception),str(app.exception))
            key="canon_"+department.lower()
            for section in SECTIONS:
                app.selectbox(key=key+"_roots_section").select(section).run()
                self.assertFalse(list(app.exception),str(app.exception))
            app.selectbox(key=key+"_roots_manuscript").select("Papyrus Fouad 266").run()
            self.assertFalse(list(app.exception),str(app.exception))
            self.assertTrue(any("Hebrew tetragrammaton" in str(el.value) for el in app.markdown))
            app.button(key="department_return").click().run()
            self.assertFalse(list(app.exception),str(app.exception))

if __name__ == "__main__":
    unittest.main()
