import unittest
from streamlit.testing.v1 import AppTest
from revelation_speakers import SPEAKERS,TITLES,RESURRECTION,ROLE,channel_graph

class RevelationSpeakersTests(unittest.TestCase):
    def test_records_and_labels(self):
        self.assertEqual(len(SPEAKERS),11)
        self.assertEqual(len(TITLES),7)
        self.assertEqual(len(RESURRECTION),3)
        rev13=next(s for s in SPEAKERS if s[0]=="12–15")
        self.assertEqual(rev13[1],("god","angel"))
        self.assertEqual(rev13[2],"witness")
        rev16=next(s for s in SPEAKERS if s[0]=="16")
        self.assertEqual(rev16[1],("jesus","angel"))
        self.assertEqual(rev16[2],"explicit")
        for lang in (0,1):
            graph=channel_graph(("god","angel"),lang)
            for role in ("god","jesus","angel","john","audience"):
                self.assertIn(ROLE[role][lang],graph)
            self.assertEqual(graph.count("#ffe1a0"),2)

    def test_interactive_study(self):
        app=AppTest.from_string("from revelation_speakers import revelation_study\nrevelation_study('study')",default_timeout=60).run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertEqual(app.selectbox(key="study_rev_turn").value,5)
        self.assertTrue(any("No name explicitly" in str(x.value) for x in app.markdown))
        app.selectbox(key="study_rev_turn").select(6).run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertTrue(any("does not retroactively" in str(x.value) for x in app.markdown))
        app.selectbox(key="study_rev_mode").select(1).run()
        app.selectbox(key="study_rev_title").select(4).run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertTrue(any("resurrected Jesus" in str(x.value) for x in app.markdown))
        app.selectbox(key="study_rev_mode").select(2).run()
        app.selectbox(key="study_rev_resurrection").select(2).run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertTrue(any("last person resurrected directly" in str(x.value) for x in app.markdown))
        app.radio(key="study_rev_lang_0").set_value("日本語").run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertTrue(any("復活" in str(x.value) for x in app.markdown))

    def test_book_integration(self):
        app=AppTest.from_string("import pandas as pd\nfrom book_study import book_study\nbook_study(pd.read_csv('bible_books_combined.csv').fillna(''),key='book',default='Revelation')",default_timeout=60).run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertEqual(app.selectbox(key="book_revelation_rev_turn").value,5)

if __name__=="__main__":
    unittest.main()
