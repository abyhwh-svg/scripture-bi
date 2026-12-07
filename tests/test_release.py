import csv
import unittest
import py_compile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

class ReleaseTests(unittest.TestCase):
    def test_python_syntax(self):
        for path in ROOT.glob("*.py"):
            with self.subTest(path=path.name):
                py_compile.compile(str(path), doraise=True)

    def test_csv_structure(self):
        for path in ROOT.glob("*.csv"):
            with self.subTest(path=path.name):
                with path.open(encoding="utf-8-sig", newline="") as f:
                    rows = list(csv.reader(f))
                self.assertTrue(rows)
                for i, row in enumerate(rows[1:], 2):
                    self.assertEqual(len(row), len(rows[0]), f"{path.name}:{i}")

    def test_required_files(self):
        for name in ["app.py","history.csv","history.py","canon.csv","canon.py","glossary.csv","writers.csv","writers.py","prophecy.csv","prophecy.py","historical_sources.csv","historical_sources.py","entrance_component/index.html","earth_texture.jpg","welcome_cavern.jpg"]:
            self.assertTrue((ROOT/name).is_file(), name)

    def test_streamlit_startup(self):
        from streamlit.testing.v1 import AppTest
        app = AppTest.from_file(str(ROOT/"app.py"), default_timeout=60).run()
        self.assertFalse(list(app.exception), str(app.exception))
        app.session_state["atlas_open"] = True
        app.run()
        self.assertFalse(list(app.exception), str(app.exception))
        for key in ["books_Hebrew Scriptures","books_Greek Scriptures","writers_Hebrew Scriptures","writers_Greek Scriptures"]:
            self.assertIsNotNone(app.multiselect(key=key))
        self.assertTrue(any("Entire Bible" in h.value for h in app.subheader))
        for label in ["BIBLE PROPHECY","ARCHAEOLOGY","ADDITIONAL WRITINGS"]:
            with self.subTest(navigation=label):
                next(b for b in app.button if b.label == label).click().run()
                self.assertFalse(list(app.exception), str(app.exception))
                next(b for b in app.button if b.label == "← Return to Bible atlas").click().run()
                self.assertFalse(list(app.exception), str(app.exception))
        for option in ["Context and authorship","Religious traditions","Kingdoms and royal history","Messianic lineage and people","Comparative canon","Prophecy","Bible writers","Historical sources","Archaeology"]:
            with self.subTest(workspace=option):
                app.session_state["atlas_page"] = option
                app.run()
                self.assertFalse(list(app.exception), str(app.exception))

if __name__ == "__main__":
    unittest.main()
