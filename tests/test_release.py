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
        workspace = next(w for w in app.selectbox if w.label == "Choose research area")
        for option in workspace.options:
            with self.subTest(workspace=option):
                next(w for w in app.selectbox if w.label == "Choose research area").select(option).run()
                self.assertFalse(list(app.exception), str(app.exception))

if __name__ == "__main__":
    unittest.main()
