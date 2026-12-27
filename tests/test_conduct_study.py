import unittest
from streamlit.testing.v1 import AppTest
from conduct_study import RECORDS,SECTIONS,BOOKS,RUSSIA,SNAKE_STEPS,GRAPHS,graph,serpent_graph

class ConductStudyTests(unittest.TestCase):
    def test_data_and_graphs(self):
        self.assertEqual(len(SECTIONS),7)
        self.assertEqual(len(RUSSIA),3)
        self.assertEqual(len(SNAKE_STEPS),4)
        self.assertEqual({r[0] for r in RECORDS.values()},set(range(7)))
        for id,(section,title,refs,context,application) in RECORDS.items():
            self.assertTrue(all(book in BOOKS for book,_,_ in refs))
            for lang in (0,1):
                self.assertIn(title[lang],graph(section,id,lang))
                self.assertTrue(context[lang] and application[lang])
        self.assertIn("Serpent’s bite",serpent_graph(0))
        self.assertIn("Укус змеи",serpent_graph(1))

    def test_interactions(self):
        app=AppTest.from_string("from conduct_study import conduct_study\nconduct_study('study')",default_timeout=60).run()
        self.assertFalse(list(app.exception),str(app.exception))
        app.selectbox(key="study_russia").select(2).run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertTrue(any("Convention violations" in str(x.value) for x in app.markdown))
        app.selectbox(key="study_conduct_section").select(1).run()
        app.selectbox(key="study_conduct_record").select("offer").run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertTrue(any("1,100 silver pieces" in str(x.value) for x in app.markdown))
        app.selectbox(key="study_conduct_section").select(4).run()
        app.selectbox(key="study_conduct_record").select("headcover").run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertTrue(any("continually" in str(x.value) for x in app.markdown))
        app.selectbox(key="study_conduct_section").select(5).run()
        app.selectbox(key="study_conduct_record").select("overseer").run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertTrue(any("appointed role" in str(x.value) for x in app.markdown))
        app.selectbox(key="study_conduct_section").select(6).run()
        app.selectbox(key="study_conduct_record").select("sexual").run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertTrue(any("does not mention tobacco" in str(x.value) for x in app.markdown))
        app.selectbox(key="study_conduct_record").select("snake").run()
        self.assertFalse(list(app.exception),str(app.exception))
        app.radio(key="study_conduct_lang_0").set_value("Русский").run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertTrue(any("образ змеи" in str(x.value) for x in app.markdown))

    def test_book_integration(self):
        app=AppTest.from_string("import pandas as pd\nfrom book_study import book_study\nbook_study(pd.read_csv('bible_books_combined.csv').fillna(''),key='book',default='1 Timothy')",default_timeout=60).run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertEqual(app.selectbox(key="book_1 Timothy_conduct_conduct_section").value,5)

if __name__=="__main__":
    unittest.main()
