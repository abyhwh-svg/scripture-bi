"""Registered locale coverage and translated search, without requiring a live site."""
import ast
import json
import sys
import types
import unittest
from pathlib import Path
from unittest.mock import patch
ROOT = Path(__file__).resolve().parents[1]

class VisualLocalizationTests(unittest.TestCase):
    def test_source_catalog_localization(self):
        source = ast.parse((ROOT / "network_language.py").read_text())
        translations = next(ast.literal_eval(x.value) for x in source.body if isinstance(x, ast.Assign) and any(getattr(t, "id", "") == "TRANSLATIONS" for t in x.targets))
        catalog = json.loads((ROOT / "source_visuals.json").read_text())
        self.assertEqual(len(translations), 71)
        self.assertEqual(len(catalog), 64)
        for locale in ("es", "ja", "zh", "ar", "he", "hy"):
            for entry in catalog:
                self.assertNotEqual(translations[locale].get(entry["title"], entry["title"]), entry["title"])
        for entry in catalog:
            self.assertNotEqual(translations["es"].get(entry["note"], entry["note"]), entry["note"])
        # Load the source filter in isolation so this test can also run without Streamlit.
        fake = types.SimpleNamespace(query_params={"lang": "es"},session_state={})
        with patch.dict(sys.modules, {"streamlit": fake}):
            sys.path.insert(0, str(ROOT))
            try:
                import source_visuals
                translate = lambda s: translations["es"].get(s,s)
                self.assertTrue(any(e["id"] == 0 for e in source_visuals.filter_sources(catalog, query="matrimonio", translator=translate)))
                self.assertTrue(any(e["id"] == 0 for e in source_visuals.filter_sources(catalog, query="Cephas", translator=translate)))
                self.assertTrue(source_visuals.source_language_label("en"))
            finally:
                sys.path.remove(str(ROOT))
                # Don't retain modules imported with a mock Streamlit for other test modules.
                sys.modules.pop("source_visuals", None)
                sys.modules.pop("network_language", None)
