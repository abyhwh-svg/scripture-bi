"""Human Health page and visual content localization, source and safety parity."""
import ast
import json
import re
import unittest
from html.parser import HTMLParser
from pathlib import Path

from health_study import (
    HEALTH_LOCALES, OLD, NEW, OPTIONS, FUTURE_ART, DPA_HISTORY, HLC_HISTORY, health_translate,
    study_html, visual_studio_content, navigation_label,
)

ROOT = Path(__file__).resolve().parents[1]

def visible_strings(value, key=None):
    if isinstance(value, dict):
        for k, v in value.items():
            yield from visible_strings(v, k)
    elif isinstance(value, list):
        for item in value:
            yield from visible_strings(item)
    elif isinstance(value, str) and key not in {"id", "url", "image"}:
        yield value

class HealthLocaleTests(unittest.TestCase):
    def test_every_catalog_covers_all_page_and_visual_strings(self):
        tree = ast.parse((ROOT / "health_study.py").read_text())
        required = {
            n.args[0].value for n in ast.walk(tree)
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)
            and n.func.id == "t" and n.args and isinstance(n.args[0], ast.Constant)
            and isinstance(n.args[0].value, str)
        }
        for label, _, detail in (*OLD, *NEW):
            required.update((label, detail))
        for title, detail, _ in (*OPTIONS, *DPA_HISTORY, *HLC_HISTORY):
            required.update((title, detail))
        required.update(title for title, _, _ in FUTURE_ART)
        for directory in ("health_visuals_component", "health_hygiene_component"):
            required.update(visible_strings(json.loads((ROOT / directory / "content.json").read_text())))
        self.assertIn("es", HEALTH_LOCALES)
        for locale, catalog in HEALTH_LOCALES.items():
            self.assertFalse(required - catalog.keys(), (locale, required - catalog.keys()))
            for key in required:
                self.assertTrue(catalog[key].strip(), (locale, key))
                self.assertEqual(set(re.findall(r"\{\w+\}", key)), set(re.findall(r"\{\w+\}", catalog[key])), (locale, key))

    def test_spanish_html_references_and_safety(self):
        html = study_html("es")
        for text in ("Antiguo Testamento", "Nuevo Testamento", "Génesis 9:4",
                     "Hechos 15:20, 28–29", "Sangre total de un donante",
                     "Decisión de conciencia individual", "no una instrucción médica"):
            self.assertIn(text, html)
        self.assertNotIn("Whole donor blood", html)
        self.assertEqual(html.count("Decisión de conciencia individual"), 3)
        for _, path, _ in (*OLD, *NEW):
            self.assertIn(path, html)
        self.assertEqual(navigation_label("es"), "Salud humana")

    def test_visuals_localized_and_sources_unchanged(self):
        en, es = visual_studio_content(), visual_studio_content("es")
        self.assertEqual(es["locale"], "es")
        self.assertEqual(en["locale"], "en")
        for key in ("old", "new", "sources"):
            self.assertEqual([item["url"] for item in es[key]], [item["url"] for item in en[key]])
        self.assertEqual([item["id"] for item in es["components"]], [item["id"] for item in en["components"]])
        self.assertIn("Nunca se debe inyectar", es["labels"]["routeCaution"])
        self.assertIn("No retrase la atención de urgencia", es["labels"]["careCaution"])
        self.assertIn("decisiones de conciencia individual", es["labels"]["choiceStatus"])
        self.assertIn("Pedro, no a Pablo", es["labels"]["visionText"])
        self.assertEqual(es["components"][0]["fractions"][0]["title"], "Albúmina")
        self.assertEqual(visual_studio_content("fr"), en)
        self.assertIn("whole donor blood", health_translate("Whole donor blood", "fr").lower())

if __name__ == "__main__":
    unittest.main()
