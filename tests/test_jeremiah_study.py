import unittest
from streamlit.testing.v1 import AppTest
from jeremiah_study import DURATIONS, SECTIONS, CUP_GROUPS


class JeremiahStudyTests(unittest.TestCase):
    def test_canonical_data(self):
        self.assertEqual([n for n, *_ in DURATIONS], [23, 70, 2])
        self.assertEqual(set(SECTIONS), {"warnings", "babylon", "cup", "prophets"})
        self.assertEqual(SECTIONS["prophets"][-1], (23, 28))
        self.assertEqual(len(CUP_GROUPS), 9)
        self.assertEqual(CUP_GROUPS[0][0], "Jerusalem and Judah")
        self.assertEqual(CUP_GROUPS[-1][0], "Sheshach")
        self.assertEqual(len({row[0] for row in CUP_GROUPS}), len(CUP_GROUPS))

    def test_jeremiah_book_study_and_selection(self):
        app = AppTest.from_string(
            "import pandas as pd\nfrom book_study import book_study\n"
            "book_study(pd.read_csv('bible_books_combined.csv').fillna(''), key='book', default='Jeremiah')",
            default_timeout=60,
        ).run()
        self.assertFalse(list(app.exception), str(app.exception))
        self.assertEqual(app.selectbox(key="book_jeremiah_topic").value, "cup")
        for i in range(len(CUP_GROUPS)):
            app.selectbox(key="book_jeremiah_cup_group").select(i).run()
            self.assertFalse(list(app.exception), str(app.exception))
            self.assertEqual(app.selectbox(key="book_jeremiah_cup_group").value, i)
        for topic in SECTIONS:
            app.selectbox(key="book_jeremiah_topic").select(topic).run()
            self.assertFalse(list(app.exception), str(app.exception))
            self.assertTrue(any(SECTIONS[topic][2] in str(el.value) for el in app.markdown))
        app.selectbox(key="book").select("Ruth").run()
        self.assertFalse(list(app.exception), str(app.exception))
        self.assertFalse(any(el.key == "book_jeremiah_topic" for el in app.selectbox))

    def test_babylon_prophecy_integration(self):
        app = AppTest.from_string(
            "import streamlit as st\nst.session_state['prophecy_topic'] = 'Babylon'\n"
            "from prophecy import prophecy_panel\nprophecy_panel()",
            default_timeout=60,
        ).run()
        self.assertFalse(list(app.exception), str(app.exception))
        self.assertEqual(app.selectbox(key="prophecy_babylon_jeremiah_topic").value, "cup")
        app.selectbox(key="prophecy_babylon_jeremiah_topic").select("prophets").run()
        self.assertFalse(list(app.exception), str(app.exception))
        self.assertEqual(app.selectbox(key="prophecy_babylon_jeremiah_topic").value, "prophets")


if __name__ == "__main__":
    unittest.main()
