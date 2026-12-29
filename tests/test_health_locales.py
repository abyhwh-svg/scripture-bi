"""Human Health page and visual content localization, source and safety parity."""
import ast
import json
import re
import unittest
from html.parser import HTMLParser
from pathlib import Path

from health_study import (
    HEALTH_LOCALES, OLD, NEW, OPTIONS, FUTURE_ART, DPA_HISTORY, HLC_HISTORY, health_translate,
    study_html, visual_studio_content, hygiene_studio_content, navigation_label,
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
        self.assertIn("pt", HEALTH_LOCALES)
        self.assertIn("fr", HEALTH_LOCALES)
        self.assertIn("de", HEALTH_LOCALES)
        self.assertIn("it", HEALTH_LOCALES)
        self.assertIn("ru", HEALTH_LOCALES)
        self.assertIn("ja", HEALTH_LOCALES)
        self.assertIn("ko", HEALTH_LOCALES)
        self.assertIn("zh", HEALTH_LOCALES)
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

    def test_portuguese_page_and_component_text(self):
        html = study_html("pt")
        for value in ("Antigo Testamento", "Novo Testamento", "Gênesis 9:4",
                      "Atos 15:20, 28–29", "Sangue total de doador",
                      "Decisão individual de consciência", "não uma instrução médica"):
            self.assertIn(value, html)
        self.assertNotIn("Whole donor blood", html)
        self.assertEqual(navigation_label("pt"), "Saúde humana")
        self.assertEqual(html.count("Decisão individual de consciência"), 3)
        en, pt = visual_studio_content(), visual_studio_content("pt")
        self.assertEqual(pt["locale"], "pt")
        self.assertEqual(pt["components"][0]["fractions"][0]["title"], "Albumina")
        self.assertIn("Nunca injete bebidas alcoólicas", pt["labels"]["routeCaution"])
        self.assertIn("Não adie o atendimento de emergência", pt["labels"]["careCaution"])
        self.assertIn("Pedro, não a Paulo", pt["labels"]["visionText"])
        for key in ("old", "new", "sources"):
            self.assertEqual([x["url"] for x in en[key]], [x["url"] for x in pt[key]])
        self.assertEqual([x["id"] for x in en["components"]], [x["id"] for x in pt["components"]])
        ancient = hygiene_studio_content("pt")
        self.assertEqual(ancient["locale"], "pt")
        self.assertIn("Levítico", ancient["cards"][0]["ref"])
        self.assertIn("não é um diagnóstico confiável", ancient["cards"][0]["boundary"])
        self.assertEqual([x["image"] for x in ancient["cards"]],
                         [x["image"] for x in hygiene_studio_content()["cards"]])

    def test_french_page_and_component_text(self):
        html = study_html("fr")
        for value in ("Ancien Testament", "Nouveau Testament", "Genèse 9:4",
                      "Actes 15:20, 28–29", "Sang total de donneur",
                      "Décision individuelle de conscience", "non une instruction médicale"):
            self.assertIn(value, html)
        self.assertNotIn("Whole donor blood", html)
        self.assertEqual(navigation_label("fr"), "Santé humaine")
        self.assertEqual(html.count("Décision individuelle de conscience"), 3)
        en, fr = visual_studio_content(), visual_studio_content("fr")
        self.assertEqual(fr["locale"], "fr")
        self.assertEqual(fr["components"][0]["fractions"][0]["title"], "Albumine")
        self.assertIn("N’injectez jamais de boisson alcoolisée", fr["labels"]["routeCaution"])
        self.assertIn("Ne retardez pas les soins d’urgence", fr["labels"]["careCaution"])
        self.assertIn("Pierre, et non à Paul", fr["labels"]["visionText"])
        for key in ("old", "new", "sources"):
            self.assertEqual([x["url"] for x in en[key]], [x["url"] for x in fr[key]])
        self.assertEqual([x["id"] for x in en["components"]], [x["id"] for x in fr["components"]])
        ancient = hygiene_studio_content("fr")
        self.assertEqual(ancient["locale"], "fr")
        self.assertIn("Lévitique", ancient["cards"][0]["ref"])
        self.assertIn("diagnostiquer de façon fiable", ancient["cards"][0]["boundary"])
        self.assertEqual([x["image"] for x in ancient["cards"]],
                         [x["image"] for x in hygiene_studio_content()["cards"]])

    def test_german_page_and_component_text(self):
        html = study_html("de")
        for value in ("Altes Testament", "Neues Testament", "1. Mose 9:4",
                      "Apostelgeschichte 15:20, 28–29", "Spender-Vollblut",
                      "Individuelle Gewissensentscheidung", "keine medizinische Anweisung"):
            self.assertIn(value, html)
        self.assertNotIn("Whole donor blood", html)
        self.assertEqual(navigation_label("de"), "Menschliche Gesundheit")
        self.assertEqual(html.count("Individuelle Gewissensentscheidung"), 3)
        en, de = visual_studio_content(), visual_studio_content("de")
        self.assertEqual(de["locale"], "de")
        self.assertEqual(de["components"][0]["fractions"][0]["title"], "Albumin")
        self.assertIn("Spritzen Sie niemals alkoholische Getränke", de["labels"]["routeCaution"])
        self.assertIn("Verzögern Sie keine Notfallversorgung", de["labels"]["careCaution"])
        self.assertIn("Petrus gegeben, nicht Paulus", de["labels"]["visionText"])
        for key in ("old", "new", "sources"):
            self.assertEqual([x["url"] for x in en[key]], [x["url"] for x in de[key]])
        self.assertEqual([x["id"] for x in en["components"]], [x["id"] for x in de["components"]])
        ancient = hygiene_studio_content("de")
        self.assertEqual(ancient["locale"], "de")
        self.assertIn("3. Mose", ancient["cards"][0]["ref"])
        self.assertIn("keine zuverlässige Diagnose", ancient["cards"][0]["boundary"])
        self.assertEqual([x["image"] for x in ancient["cards"]],
                         [x["image"] for x in hygiene_studio_content()["cards"]])

    def test_italian_page_and_component_text(self):
        html = study_html("it")
        for value in ("Antico Testamento", "Nuovo Testamento", "Genesi 9:4",
                      "Atti 15:20, 28–29", "Sangue intero di donatore",
                      "Decisione di coscienza individuale", "non un’istruzione medica"):
            self.assertIn(value, html)
        self.assertNotIn("Whole donor blood", html)
        self.assertEqual(navigation_label("it"), "Salute umana")
        self.assertEqual(html.count("Decisione di coscienza individuale"), 3)
        en, it = visual_studio_content(), visual_studio_content("it")
        self.assertEqual(it["locale"], "it")
        self.assertEqual(it["components"][0]["fractions"][0]["title"], "Albumina")
        self.assertIn("Non iniettate mai bevande alcoliche", it["labels"]["routeCaution"])
        self.assertIn("Non ritardate l’assistenza d’emergenza", it["labels"]["careCaution"])
        self.assertIn("Pietro, non a Paolo", it["labels"]["visionText"])
        for key in ("old", "new", "sources"):
            self.assertEqual([x["url"] for x in en[key]], [x["url"] for x in it[key]])
        self.assertEqual([x["id"] for x in en["components"]], [x["id"] for x in it["components"]])
        ancient = hygiene_studio_content("it")
        self.assertEqual(ancient["locale"], "it")
        self.assertIn("Levitico", ancient["cards"][0]["ref"])
        self.assertIn("non costituisce una diagnosi attendibile", ancient["cards"][0]["boundary"])
        self.assertEqual([x["image"] for x in ancient["cards"]],
                         [x["image"] for x in hygiene_studio_content()["cards"]])

    def test_russian_page_and_component_text(self):
        html = study_html("ru")
        for value in ("Ветхий Завет", "Новый Завет", "Бытие 9:4",
                      "Деяния 15:20, 28–29", "Цельная донорская кровь",
                      "Индивидуальное решение по совести", "не медицинское указание"):
            self.assertIn(value, html)
        self.assertNotIn("Whole donor blood", html)
        self.assertEqual(navigation_label("ru"), "Здоровье человека")
        self.assertEqual(html.count("Индивидуальное решение по совести"), 3)
        en, ru = visual_studio_content(), visual_studio_content("ru")
        self.assertEqual(ru["locale"], "ru")
        self.assertEqual(ru["components"][0]["fractions"][0]["title"], "Альбумин")
        self.assertIn("Никогда не вводите алкогольные напитки", ru["labels"]["routeCaution"])
        self.assertIn("Не откладывайте неотложную помощь", ru["labels"]["careCaution"])
        self.assertIn("Петру, а не Павлу", ru["labels"]["visionText"])
        for key in ("old", "new", "sources"):
            self.assertEqual([x["url"] for x in en[key]], [x["url"] for x in ru[key]])
        self.assertEqual([x["id"] for x in en["components"]], [x["id"] for x in ru["components"]])
        ancient = hygiene_studio_content("ru")
        self.assertEqual(ancient["locale"], "ru")
        self.assertIn("Левит", ancient["cards"][0]["ref"])
        self.assertIn("не является надёжной диагностикой", ancient["cards"][0]["boundary"])
        self.assertEqual([x["image"] for x in ancient["cards"]],
                         [x["image"] for x in hygiene_studio_content()["cards"]])

    def test_japanese_page_and_component_text(self):
        html = study_html("ja")
        for value in ("旧約聖書", "新約聖書", "創世記 9:4",
                      "使徒の活動 15:20, 28–29", "献血由来の全血",
                      "個人の良心に基づく決定", "医療上の指示ではありません"):
            self.assertIn(value, html)
        self.assertNotIn("Whole donor blood", html)
        self.assertEqual(navigation_label("ja"), "人間の健康")
        self.assertEqual(html.count("個人の良心に基づく決定"), 3)
        en, ja = visual_studio_content(), visual_studio_content("ja")
        self.assertEqual(ja["locale"], "ja")
        self.assertEqual(ja["components"][0]["fractions"][0]["title"], "アルブミン")
        self.assertIn("アルコール飲料を絶対に注射しないでください", ja["labels"]["routeCaution"])
        self.assertIn("救急医療を遅らせないでください", ja["labels"]["careCaution"])
        self.assertIn("パウロではなくペテロ", ja["labels"]["visionText"])
        for key in ("old", "new", "sources"):
            self.assertEqual([x["url"] for x in en[key]], [x["url"] for x in ja[key]])
        self.assertEqual([x["id"] for x in en["components"]], [x["id"] for x in ja["components"]])
        ancient = hygiene_studio_content("ja")
        self.assertEqual(ancient["locale"], "ja")
        self.assertIn("レビ記", ancient["cards"][0]["ref"])
        self.assertIn("確実に診断するものではありません", ancient["cards"][0]["boundary"])
        self.assertEqual([x["image"] for x in ancient["cards"]],
                         [x["image"] for x in hygiene_studio_content()["cards"]])

    def test_korean_page_and_component_text(self):
        html = study_html("ko")
        for value in ("구약 성경", "신약 성경", "창세기 9:4",
                      "사도행전 15:20, 28–29", "타인의 전혈",
                      "개인의 양심에 따른 결정", "의학적 지침이 아닙니다"):
            self.assertIn(value, html)
        self.assertNotIn("Whole donor blood", html)
        self.assertEqual(navigation_label("ko"), "인간의 건강")
        self.assertEqual(html.count("개인의 양심에 따른 결정"), 3)
        en, ko = visual_studio_content(), visual_studio_content("ko")
        self.assertEqual(ko["locale"], "ko")
        self.assertEqual(ko["components"][0]["fractions"][0]["title"], "알부민")
        self.assertIn("술을 절대로 주사하지 마십시오", ko["labels"]["routeCaution"])
        self.assertIn("응급 치료를 지연하지 마십시오", ko["labels"]["careCaution"])
        self.assertIn("바울이 아니라 베드로", ko["labels"]["visionText"])
        for key in ("old", "new", "sources"):
            self.assertEqual([x["url"] for x in en[key]], [x["url"] for x in ko[key]])
        self.assertEqual([x["id"] for x in en["components"]], [x["id"] for x in ko["components"]])
        ancient = hygiene_studio_content("ko")
        self.assertEqual(ancient["locale"], "ko")
        self.assertIn("레위기", ancient["cards"][0]["ref"])
        self.assertIn("확실하게 진단하는 말이 아닙니다", ancient["cards"][0]["boundary"])
        self.assertEqual([x["image"] for x in ancient["cards"]],
                         [x["image"] for x in hygiene_studio_content()["cards"]])

    def test_simplified_chinese_page_and_component_text(self):
        html = study_html("zh")
        for value in ("旧约圣经", "新约圣经", "创世记 9:4",
                      "使徒行传 15:20, 28–29", "他人捐献的全血",
                      "个人依据良心作出的决定", "并非医疗指示"):
            self.assertIn(value, html)
        self.assertNotIn("Whole donor blood", html)
        self.assertEqual(navigation_label("zh"), "人类健康")
        self.assertEqual(html.count("个人依据良心作出的决定"), 3)
        en, zh = visual_studio_content(), visual_studio_content("zh")
        self.assertEqual(zh["locale"], "zh")
        self.assertEqual(zh["components"][0]["fractions"][0]["title"], "白蛋白")
        self.assertIn("绝不要注射酒精饮料", zh["labels"]["routeCaution"])
        self.assertIn("不要延误急救", zh["labels"]["careCaution"])
        self.assertIn("彼得的，而不是保罗", zh["labels"]["visionText"])
        for key in ("old", "new", "sources"):
            self.assertEqual([x["url"] for x in en[key]], [x["url"] for x in zh[key]])
        self.assertEqual([x["id"] for x in en["components"]], [x["id"] for x in zh["components"]])
        ancient = hygiene_studio_content("zh")
        self.assertEqual(ancient["locale"], "zh")
        self.assertIn("利未记", ancient["cards"][0]["ref"])
        self.assertIn("可靠诊断", ancient["cards"][0]["boundary"])
        self.assertEqual([x["image"] for x in ancient["cards"]],
                         [x["image"] for x in hygiene_studio_content()["cards"]])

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
        self.assertEqual(visual_studio_content("zh-Hant"), en)
        self.assertIn("whole donor blood", health_translate("Whole donor blood", "zh-Hant").lower())

if __name__ == "__main__":
    unittest.main()
