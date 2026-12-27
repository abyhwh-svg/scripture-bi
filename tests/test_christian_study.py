import unittest
from streamlit.testing.v1 import AppTest
from christian_study import PETER_EVIDENCE,WOMEN,COVERING_CASES,WITNESSES,LOGIC,GLOSSARY,SECTIONS

class ChristianStudyTests(unittest.TestCase):
    def test_research_data(self):
        self.assertEqual(len(PETER_EVIDENCE),4)
        self.assertIn("1 Corinthians 9:5",PETER_EVIDENCE)
        self.assertIn("Mary Magdalene",WOMEN)
        self.assertIn("Phoebe",WOMEN)
        self.assertTrue(COVERING_CASES["Conducting a Bible study with her husband present"][0])
        self.assertFalse(COVERING_CASES["Private prayer"][0])
        self.assertFalse(COVERING_CASES["Prearranged study with an unbaptized male publisher who is not her husband"][0])
        self.assertEqual(len(WITNESSES),6)
        self.assertEqual(len(LOGIC),4)
        self.assertEqual(GLOSSARY[0][2],"κεφαλή")

    def test_corinthians_book_study(self):
        app=AppTest.from_string(
            "import pandas as pd\nfrom book_study import book_study\n"
            "book_study(pd.read_csv('bible_books_combined.csv').fillna(''),key='book',default='1 Corinthians')",
            default_timeout=60).run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertEqual(app.selectbox(key="book_christian_section").value,SECTIONS[2])
        app.selectbox(key="book_covering_case").select("Conducting a Bible study with her husband present").run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertTrue(any("called for" in str(el.value) for el in app.info))
        app.selectbox(key="book_men_counsel").select(1).run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertTrue(any("fellow heirs" in str(el.value) for el in app.markdown))
        app.selectbox(key="book_christian_section").select(SECTIONS[3]).run()
        app.selectbox(key="book_resurrection_witness").select("More than 500 brothers").run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertTrue(any("not 500 surviving independent accounts" in str(el.value) for el in app.markdown))
        app.selectbox(key="book_resurrection_step").select(3).run()
        self.assertFalse(list(app.exception),str(app.exception))
        app.selectbox(key="book_christian_section").select(SECTIONS[0]).run()
        app.selectbox(key="book_peter_passage").select("1 Corinthians 9:5").run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertTrue(any("Peter’s wife at times accompanied" in str(el.value) for el in app.markdown))
        app.selectbox(key="book").select("Ruth").run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertFalse(any(el.key=="book_christian_section" for el in app.selectbox))

    def test_people_workspace(self):
        app=AppTest.from_string("from people_research import people_panel\npeople_panel()",default_timeout=60).run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertEqual(app.selectbox(key="people_research_christian_section").value,SECTIONS[1])
        app.selectbox(key="people_research_women_group").select("Letters").run()
        app.selectbox(key="people_research_woman").select("Phoebe").run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertTrue(any("diakonos" in str(el.value) for el in app.markdown))

if __name__=="__main__":
    unittest.main()
