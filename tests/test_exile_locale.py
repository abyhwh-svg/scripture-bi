"""Exile study localization, source fidelity, and Cyrus Cylinder evidence."""
import ast
import csv
import importlib.util
from pathlib import Path
import unittest
from exile_locale import catalog, translate

ROOT = Path(__file__).resolve().parents[1]
CORE = (
    "1914 study — Babylonian exile and historical evidence",
    "Josephus and Ptolemy chronology", "Cyrus Cylinder archaeology",
    "Ptolemy chronology — Daniel 9:1–2", "Read Daniel 9:1–2",
    "View the supplied chronology chart", "Read The Met’s Cyrus Cylinder overview",
)

def function(module, name):
    tree = ast.parse((ROOT / module).read_text())
    return next(node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == name)

class ExileLocaleTests(unittest.TestCase):
    def test_71_locales_and_67_primary_label_sets(self):
        tree = ast.parse((ROOT / "network_language.py").read_text())
        languages = next(ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign)
                         and any(getattr(t, "id", None) == "LANGUAGES" for t in n.targets))
        data = catalog()
        self.assertEqual(set(data), set(languages))
        self.assertEqual(len(data), 71)
        limited = {"cnh", "ctd", "nv", "rom"}
        self.assertEqual({code for code in data if not data[code]}, limited)
        for code in set(data) - limited - {"en"}:
            for key in CORE:
                self.assertTrue(data[code][key].strip(), (code, key))
                self.assertNotEqual(data[code][key], key, (code, key))

    def test_dynamic_cylinder_record_and_all_scoped_text(self):
        exile = function("book_study.py", "exile_study")
        featured = function("archaeology.py", "featured_evidence")
        keys = {node.args[0].value for entry in (exile, featured) for node in ast.walk(entry)
                if isinstance(node, ast.Call) and getattr(node.func, "id", None) == "tr"
                and node.args and isinstance(node.args[0], ast.Constant)}
        sources = next(ast.literal_eval(node.value) for node in ast.walk(exile)
                       if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", None) == "sources")
        keys.update(label for label, _ in sources)
        with (ROOT / "archaeology.csv").open(encoding="utf-8-sig", newline="") as csvfile:
            cylinder = next(row for row in csv.DictReader(csvfile) if row["id"] == "a01")
        keys.update(cylinder[field] for field in ("name", "references", "date", "evidence", "limits"))
        self.assertEqual(len(keys), 30)
        for code in ("zh-Hant", "zh", "ja"):
            self.assertEqual(set(catalog()[code]), keys)
            for key in keys:
                self.assertNotEqual(translate(key, code), key, (code, key))

    def test_sources_and_chronology_are_retained(self):
        source = (ROOT / "book_study.py").read_text()
        for value in ("607 BCE", "587/586 BCE", "537 BCE", "539 BCE",
                      "babylonian-exile-chronology.webp", "https://doi.org/10.1073/pnas.2321024121",
                      "https://penelope.uchicago.edu/Josephus/apion-1.html",
                      "https://www.metmuseum.org/exhibitions/listings/2013/cyrus-cylinder"):
            self.assertIn(value, source)
        self.assertEqual(translate("unchanged", "nv", lambda value: "fallback"), "fallback")
        self.assertEqual(translate("unchanged", "en"), "unchanged")

    @unittest.skipUnless(importlib.util.find_spec("streamlit") and importlib.util.find_spec("pandas"),
                         "Streamlit and pandas are not installed")
    def test_live_localized_tabs_and_artifact(self):
        from streamlit.testing.v1 import AppTest
        for code in ("zh-Hant", "zh", "ja"):
            app = AppTest.from_string("from book_study import exile_study\nexile_study()", default_timeout=60)
            app.query_params["lang"] = code
            app.run()
            self.assertFalse(list(app.exception), str(app.exception))
            self.assertEqual(app.subheader[0].value, translate(CORE[0], code))
            # Both tab bodies run in Streamlit. Preserve canonical artifact and
            # original image, while showing translated data and evidence limits.
            shown = [str(item.value) for item in app.markdown]
            self.assertTrue(any(translate("Cyrus Cylinder", code) in item for item in shown))
            self.assertTrue(any(translate("Does not name the Jewish return or describe Belshazzar’s feast.", code) in item for item in shown))

if __name__ == "__main__":
    unittest.main()
