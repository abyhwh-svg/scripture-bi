import unittest
from streamlit.testing.v1 import AppTest
from royal_study import RULERS, FAMILIES, family_dot
from ezekiel_study import WORKBOOK,TOPICS

class RoyalStudyTests(unittest.TestCase):
    def test_reign_data(self):
        self.assertEqual(len(RULERS["Israel"]),19)
        self.assertEqual(len(RULERS["Judah"]),20)
        self.assertEqual(RULERS["Israel"]["Ahaziah"][0],"2 years")
        self.assertEqual(RULERS["Judah"]["Ahaziah"][0],"1 year")
        self.assertEqual(RULERS["Israel"]["Jehoash"][0],"16 years")
        self.assertEqual(RULERS["Judah"]["Jehoash"][0],"40 years")
        for name,case in FAMILIES.items():
            self.assertTrue(all(a in case["nodes"] and b in case["nodes"] for a,b,_ in case["edges"]))
            self.assertIn("digraph",family_dot(name))
        case=FAMILIES["Athaliah, Jehoshabeath and Joash"]
        self.assertIn(("Zibiah","Jehoash (Judah)","parent"),case["edges"])
        self.assertNotIn(("Athaliah","Jehoash (Judah)","parent"),case["edges"])
        self.assertNotIn(("Athaliah","Jehoshabeath","parent"),case["edges"])

    def test_royal_workspace(self):
        app=AppTest.from_string("from royal_history import royal_history_panel\nroyal_history_panel()",default_timeout=60).run()
        self.assertFalse(list(app.exception),str(app.exception))
        app.selectbox(key="ruler_Israel").select("Ahaziah").run()
        self.assertFalse(list(app.exception),str(app.exception))
        app.radio(key="royal_kingdom").set_value("Judah").run()
        app.selectbox(key="ruler_Judah").select("Ahaziah").run()
        self.assertFalse(list(app.exception),str(app.exception))
        app.selectbox(key="royal_history_royal_family").select("Athaliah, Jehoshabeath and Joash").run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertTrue(any("grandmother, not his mother" in str(x.value) for x in app.markdown))

    def test_book_study_royal_and_ezekiel(self):
        app=AppTest.from_string(
            "import pandas as pd\nfrom book_study import book_study\n"
            "book_study(pd.read_csv('bible_books_combined.csv').fillna(''),key='book',default='2 Chronicles')",
            default_timeout=60).run()
        self.assertFalse(list(app.exception),str(app.exception))
        app.selectbox(key="book_royal_ruler_Judah").select("Jehoash").run()
        self.assertFalse(list(app.exception),str(app.exception))
        app.selectbox(key="book").select("Ezekiel").run()
        self.assertFalse(list(app.exception),str(app.exception))
        app.selectbox(key="book_ezekiel_theme").select("Money and security").run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertTrue(any("silver and gold" in str(el.value) for el in app.markdown))
        self.assertIn("docid=202026408",WORKBOOK)
        self.assertEqual(len(TOPICS),4)

if __name__=="__main__":
    unittest.main()
