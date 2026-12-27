"""Regression coverage for the Daniel chapter and history research panel."""
import unittest
from streamlit.testing.v1 import AppTest
from daniel_study import VISIONS, SUCCESSORS, TIMELINE, SOURCES

class DanielStudyTests(unittest.TestCase):
    def test_daniel_research_data(self):
        self.assertEqual(list(VISIONS), [2, 7, 8])
        self.assertEqual(set(SUCCESSORS), {"Cassander", "Lysimachus", "Seleucus", "Ptolemy"})
        self.assertEqual(list(TIMELINE), ["323 BCE", "c. 301 BCE", "167 BCE", "164 BCE", "c. 100 BCE"])
        self.assertTrue(all(set(v) == {"symbol", "reference", "text", "witness", "history"} for v in VISIONS.values()))
        self.assertTrue(all(url.startswith("https://") for url in SOURCES.values()))

    def test_daniel_book_integration(self):
        app = AppTest.from_string(
            "import pandas as pd\nfrom book_study import book_study\n"
            "book_study(pd.read_csv('bible_books_combined.csv').fillna(''), key='book', default='Daniel')",
            default_timeout=60,
        ).run()
        self.assertFalse(list(app.exception), str(app.exception))
        app.selectbox(key="book_daniel_vision").select(8).run()
        self.assertFalse(list(app.exception), str(app.exception))
        self.assertTrue(any("Media and Persia" in str(x.value) for x in app.markdown))
        app.selectbox(key="book_daniel_successor").select("Seleucus").run()
        self.assertFalse(list(app.exception), str(app.exception))
        self.assertTrue(any("Seleucid dynasty" in str(x.value) for x in app.markdown))
        app.selectbox(key="book_daniel_event").select("164 BCE").run()
        self.assertFalse(list(app.exception), str(app.exception))
        self.assertTrue(any("rededicated" in str(x.value) for x in app.markdown))
        app.selectbox(key="book").select("Ruth").run()
        self.assertFalse(list(app.exception), str(app.exception))
        self.assertFalse(any(el.key == "book_daniel_vision" for el in app.selectbox))

    def test_daniel_panel_follows_globe(self):
        app = AppTest.from_string(
            "from daniel_study import daniel_study\ndaniel_study('linked', initial_vision=8, linked_successor='Ptolemy')",
            default_timeout=60,
        ).run()
        self.assertFalse(list(app.exception), str(app.exception))
        self.assertEqual(app.selectbox(key="linked_daniel_vision").value, 8)
        self.assertFalse(any(el.key == "linked_daniel_successor" for el in app.selectbox))
        self.assertTrue(any("Ptolemaic dynasty" in str(x.value) for x in app.markdown))

if __name__ == "__main__":
    unittest.main()
