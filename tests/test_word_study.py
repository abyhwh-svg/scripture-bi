import unittest
from streamlit.testing.v1 import AppTest
from word_study import RECORDS, SECTIONS, BOOKS, GRAPHS, graph, bible_url
from flood_traditions import COMPARE

class WordStudyTests(unittest.TestCase):
    def test_catalog_and_graphs(self):
        self.assertEqual(len(SECTIONS),5)
        self.assertEqual(len(RECORDS),17)
        self.assertEqual({row[0] for row in RECORDS.values()},set(range(5)))
        for id,(section,title,refs,direct,interpretation) in RECORDS.items():
            self.assertTrue(all(len(v)==2 and all(v) for v in (title,direct,interpretation)))
            self.assertTrue(all(book in BOOKS for book,_,_ in refs))
            self.assertTrue(any(id in edge[:2] for edge in GRAPHS[section]))
            for lang in (0,1):
                self.assertIn(title[lang],graph(section,id,lang))
                self.assertIn("wol.jw.org",bible_url(refs[0],lang))
        self.assertEqual(len(COMPARE),5)

    def test_interactions_and_japanese(self):
        app=AppTest.from_string("from word_study import word_study\nword_study('study')",default_timeout=60).run()
        self.assertFalse(list(app.exception),str(app.exception))
        app.selectbox(key="study_word_section").select(2).run()
        app.selectbox(key="study_word_record").select("voice").run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertTrue(any("Jude identifies Michael" in str(el.value) for el in app.markdown))
        app.radio(key="study_word_language_0").set_value("日本語").run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertTrue(any("み使いの頭" in str(el.value) for el in app.markdown))
        app.selectbox(key="study_word_section").select(3).run()
        app.selectbox(key="study_word_record").select("last_adam").run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertEqual(app.selectbox(key="study_word_record").value,"last_adam")

    def test_book_integration(self):
        app=AppTest.from_string("import pandas as pd\nfrom book_study import book_study\nbook_study(pd.read_csv('bible_books_combined.csv').fillna(''),key='book',default='John')",default_timeout=60).run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertEqual(app.selectbox(key="book_John_word_section").value,0)

    def test_flood_comparison(self):
        app=AppTest.from_string("from flood_traditions import flood_traditions\nflood_traditions('study')",default_timeout=60).run()
        self.assertFalse(list(app.exception),str(app.exception))
        app.selectbox(key="study_flood_aspect").select("Survivors").run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertTrue(any("Manu alone survives" in str(el.value) for el in app.markdown))

if __name__=="__main__":
    unittest.main()
