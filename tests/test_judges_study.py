import unittest
from streamlit.testing.v1 import AppTest
from judges_study import CHAPTERS, PLACES, BASE


class JudgesStudyTests(unittest.TestCase):
    def test_canonical_chapter_and_place_coverage(self):
        self.assertEqual(list(CHAPTERS), [19, 20, 21])
        self.assertTrue(all(set(item) == {"title", "reference", "account", "question", "principle"}
                            for item in CHAPTERS.values()))
        self.assertEqual(len({p[0] for p in PLACES}), len(PLACES))
        self.assertIn("Ephraim", {p[0] for p in PLACES if 19 in p[4]})
        self.assertIn("Bethlehem", {p[0] for p in PLACES if 19 in p[4]})
        self.assertIn("Gibeah", {p[0] for p in PLACES if 20 in p[4]})
        self.assertIn("Shiloh", {p[0] for p in PLACES if 21 in p[4]})
        self.assertTrue(all(set(p[4]) <= set(CHAPTERS) for p in PLACES))
        self.assertTrue(BASE.endswith("/judges/"))

    def test_book_study_routes_and_chapter_selection(self):
        app = AppTest.from_string(
            "import pandas as pd\nfrom book_study import book_study\n"
            "book_study(pd.read_csv('bible_books_combined.csv').fillna(''), key='book', default='Judges')",
            default_timeout=60,
        ).run()
        self.assertFalse(list(app.exception), str(app.exception))
        for number in CHAPTERS:
            app.selectbox(key="book_judges_chapter").select(number).run()
            self.assertFalse(list(app.exception), str(app.exception))
            self.assertEqual(app.selectbox(key="book_judges_chapter").value, number)
            self.assertTrue(any(CHAPTERS[number]["account"] in str(el.value) for el in app.markdown))
        app.selectbox(key="book").select("Ruth").run()
        self.assertFalse(list(app.exception), str(app.exception))
        self.assertFalse(any(el.key == "book_judges_chapter" for el in app.selectbox))


if __name__ == "__main__":
    unittest.main()
