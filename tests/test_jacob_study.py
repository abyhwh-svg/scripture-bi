import unittest
from streamlit.testing.v1 import AppTest
from jacob_study import SONS, MOTHERS, BY_NAME


class JacobStudyTests(unittest.TestCase):
    def test_family_and_references(self):
        self.assertEqual(len(SONS), 12)
        self.assertEqual(len(BY_NAME), 12)
        self.assertEqual({m: sum(row[1] == m for row in SONS) for m in MOTHERS},
                         {"Leah": 6, "Rachel": 2, "Bilhah": 2, "Zilpah": 2})
        self.assertEqual(BY_NAME["Simeon"][2], BY_NAME["Levi"][2])
        self.assertIn("1 Chronicles 5:1–2", BY_NAME["Reuben"][-1])
        self.assertIn("1 Chronicles 5:1–2", BY_NAME["Judah"][-1])
        self.assertIn("1 Chronicles 5:1–2", BY_NAME["Joseph"][-1])

    def test_every_son_can_be_selected(self):
        app = AppTest.from_string(
            "from jacob_study import jacob_study\njacob_study('test')"
        ).run()
        self.assertFalse(list(app.exception), str(app.exception))
        for son in BY_NAME:
            app.selectbox(key="test_jacob_son").select(son).run()
            self.assertFalse(list(app.exception), str(app.exception))
            self.assertEqual(app.selectbox(key="test_jacob_son").value, son)


if __name__ == "__main__":
    unittest.main()
