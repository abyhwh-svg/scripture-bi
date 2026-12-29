"""Health study source links, religious/medical distinctions and navigation."""
import ast
from html import unescape
import importlib.util
import unittest
from pathlib import Path
from health_study import LANGUAGE_LABELS, OLD, NEW, OPTIONS, FUTURE_ART, study_html, navigation_label, HLC, HLC_INTERNATIONAL, PA_FORM, WHO, JW_MEDICAL, JW_OWN, BLOOD_TESTS, CBC

ROOT = Path(__file__).resolve().parents[1]

class HealthStudyTests(unittest.TestCase):
    def test_navigation_and_language_inventory(self):
        tree = ast.parse((ROOT / "network_language.py").read_text())
        expected = next(ast.literal_eval(n.value) for n in tree.body if isinstance(n, ast.Assign)
            and any(getattr(t, "id", None) == "LANGUAGES" for t in n.targets))
        self.assertEqual(set(expected), set(LANGUAGE_LABELS))
        self.assertEqual(navigation_label("es"), "Salud humana")
        self.assertEqual(navigation_label("nv"), "Human Health")
        app = (ROOT / "app.py").read_text()
        self.assertIn('("Human Health", "Human Health")', app)
        self.assertIn('elif workspace == "Human Health":', app)
        self.assertIn("health_panel()", app)
    def test_scriptures_and_category_distinctions(self):
        html = study_html()
        self.assertIn("Old Testament", html)
        self.assertIn("New Testament", html)
        for label, path, _ in (*OLD, *NEW):
            self.assertIn(label, html)
            self.assertIn(path, html)
        self.assertIn("1 Samuel 14:32–34", html)
        for label in ("Whole donor blood", "Primary blood components", "Smaller blood fractions", "One's own blood"):
            self.assertIn(label, unescape(html))
        self.assertEqual(html.count("Individual conscience decision"), 3)
        self.assertIn("not a medical instruction", html)
        self.assertIn('dir="rtl"', study_html("ar"))
        self.assertIn("١٧:١١", study_html("ar"))
    def test_hematology_diagnostic_and_autologous_resources(self):
        source = (ROOT / "health_study.py").read_text()
        self.assertIn("Hematology / Blood", source)
        self.assertIn("Routine blood work — diagnostic testing", source)
        self.assertIn("No donor blood is transfused", source)
        self.assertIn("Cell salvage — the patient's own blood", source)
        self.assertIn("individual conscience decision", source)
        self.assertIn("use-of-own-blood", JW_OWN)
        self.assertIn("medlineplus.gov/lab-tests/", BLOOD_TESTS)
        self.assertIn("complete-blood-count-cbc", CBC)

    def test_resources_and_original_artwork(self):
        for _, _, url in OPTIONS:
            self.assertTrue(url.startswith("https://"))
        self.assertIn("hospital-liaison-committee", HLC)
        self.assertIn("international-general-questions", HLC_INTERNATIONAL)
        self.assertIn("legis.state.pa.us", PA_FORM)
        self.assertIn("who.int", WHO)
        self.assertIn("jw.org", JW_MEDICAL)
        for _, _, filename in FUTURE_ART:
            self.assertTrue((ROOT/"assets/study/future-professions"/filename).is_file(), filename)
    @unittest.skipUnless(importlib.util.find_spec("streamlit"), "Streamlit not installed")
    def test_panel_renders(self):
        from streamlit.testing.v1 import AppTest
        app=AppTest.from_string("from health_study import health_panel\nhealth_panel()",default_timeout=90).run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertIn("Human Health", [h.value for h in app.header])

    @unittest.skipUnless(importlib.util.find_spec("streamlit"), "Streamlit not installed")
    def test_portuguese_panel_renders(self):
        from streamlit.testing.v1 import AppTest
        app = AppTest.from_string(
            'import streamlit as st\nst.session_state["ns_network_language"]="pt"\nfrom health_study import health_panel\nhealth_panel()',
            default_timeout=90,
        ).run()
        self.assertFalse(list(app.exception), str(app.exception))
        self.assertIn("Saúde humana", [h.value for h in app.header])
        self.assertIn("Cronologia da procuração duradoura (DPA) e da diretiva médica antecipada",
                      [h.value for h in app.subheader])
        self.assertIn("Escolha um marco da procuração duradoura (DPA)", [w.label for w in app.selectbox])
        self.assertIn("Escolha um marco das Comissões de Ligação com Hospitais (HLC)", [w.label for w in app.selectbox])

    @unittest.skipUnless(importlib.util.find_spec("streamlit"), "Streamlit not installed")
    def test_french_panel_renders(self):
        from streamlit.testing.v1 import AppTest
        app = AppTest.from_string(
            'import streamlit as st\nst.session_state["ns_network_language"]="fr"\nfrom health_study import health_panel\nhealth_panel()',
            default_timeout=90,
        ).run()
        self.assertFalse(list(app.exception), str(app.exception))
        self.assertIn("Santé humaine", [h.value for h in app.header])
        self.assertIn("Chronologie du mandat durable (DPA) et des directives médicales anticipées",
                      [h.value for h in app.subheader])
        self.assertIn("Choisir un jalon du mandat durable (DPA)", [w.label for w in app.selectbox])
        self.assertIn("Choisir un jalon des comités de liaison hospitaliers (HLC)", [w.label for w in app.selectbox])

    @unittest.skipUnless(importlib.util.find_spec("streamlit"), "Streamlit not installed")
    def test_german_panel_renders(self):
        from streamlit.testing.v1 import AppTest
        app = AppTest.from_string(
            'import streamlit as st\nst.session_state["ns_network_language"]="de"\nfrom health_study import health_panel\nhealth_panel()',
            default_timeout=90,
        ).run()
        self.assertFalse(list(app.exception), str(app.exception))
        self.assertIn("Menschliche Gesundheit", [h.value for h in app.header])
        self.assertIn("Chronologie der dauerhaften Vollmacht (DPA) und der medizinischen Patientenverfügung",
                      [h.value for h in app.subheader])
        self.assertIn("Einen Meilenstein der dauerhaften Vollmacht (DPA) auswählen", [w.label for w in app.selectbox])
        self.assertIn("Einen Meilenstein der Krankenhaus-Verbindungskomitees (HLC) auswählen", [w.label for w in app.selectbox])

    @unittest.skipUnless(importlib.util.find_spec("streamlit"), "Streamlit not installed")
    def test_italian_panel_renders(self):
        from streamlit.testing.v1 import AppTest
        app = AppTest.from_string(
            'import streamlit as st\nst.session_state["ns_network_language"]="it"\nfrom health_study import health_panel\nhealth_panel()',
            default_timeout=90,
        ).run()
        self.assertFalse(list(app.exception), str(app.exception))
        self.assertIn("Salute umana", [h.value for h in app.header])
        self.assertIn("Cronologia della procura duratura (DPA) e delle disposizioni mediche anticipate",
                      [h.value for h in app.subheader])
        self.assertIn("Scegli una tappa della procura duratura (DPA)", [w.label for w in app.selectbox])
        self.assertIn("Scegli una tappa dei Comitati di assistenza sanitaria (HLC)", [w.label for w in app.selectbox])

    @unittest.skipUnless(importlib.util.find_spec("streamlit"), "Streamlit not installed")
    def test_russian_panel_renders(self):
        from streamlit.testing.v1 import AppTest
        app = AppTest.from_string(
            'import streamlit as st\nst.session_state["ns_network_language"]="ru"\nfrom health_study import health_panel\nhealth_panel()',
            default_timeout=90,
        ).run()
        self.assertFalse(list(app.exception), str(app.exception))
        self.assertIn("Здоровье человека", [h.value for h in app.header])
        self.assertIn("Хронология долговременной доверенности (DPA) и заблаговременного медицинского распоряжения",
                      [h.value for h in app.subheader])
        self.assertIn("Выберите событие в истории долговременной доверенности (DPA)", [w.label for w in app.selectbox])
        self.assertIn("Выберите событие в истории комитетов по связям с больницами (HLC)", [w.label for w in app.selectbox])





    @unittest.skipUnless(importlib.util.find_spec("streamlit"), "Streamlit not installed")
    def test_japanese_panel_renders(self):
        from streamlit.testing.v1 import AppTest
        app = AppTest.from_string(
            'import streamlit as st\nst.session_state["ns_network_language"]="ja"\nfrom health_study import health_panel\nhealth_panel()',
            default_timeout=90,
        ).run()
        self.assertFalse(list(app.exception), str(app.exception))
        self.assertIn("人間の健康", [h.value for h in app.header])
        self.assertIn("DPAと医療事前指示書の年表",
                      [h.value for h in app.subheader])
        self.assertIn("DPAの歴史的な節目を選ぶ", [w.label for w in app.selectbox])
        self.assertIn("HLCの歴史的な節目を選ぶ", [w.label for w in app.selectbox])

    @unittest.skipUnless(importlib.util.find_spec("streamlit"), "Streamlit not installed")
    def test_korean_panel_renders(self):
        from streamlit.testing.v1 import AppTest
        app = AppTest.from_string(
            'import streamlit as st\nst.session_state["ns_network_language"]="ko"\nfrom health_study import health_panel\nhealth_panel()',
            default_timeout=90,
        ).run()
        self.assertFalse(list(app.exception), str(app.exception))
        self.assertIn("인간의 건강", [h.value for h in app.header])
        self.assertIn("DPA 및 사전 의료 지시서의 연대기",
                      [h.value for h in app.subheader])
        self.assertIn("DPA의 역사적 이정표 선택", [w.label for w in app.selectbox])
        self.assertIn("HLC의 역사적 이정표 선택", [w.label for w in app.selectbox])

    @unittest.skipUnless(importlib.util.find_spec("streamlit"), "Streamlit not installed")
    def test_simplified_chinese_panel_renders(self):
        from streamlit.testing.v1 import AppTest
        app = AppTest.from_string(
            'import streamlit as st\nst.session_state["ns_network_language"]="zh"\nfrom health_study import health_panel\nhealth_panel()',
            default_timeout=90,
        ).run()
        self.assertFalse(list(app.exception), str(app.exception))
        self.assertIn("人类健康", [h.value for h in app.header])
        self.assertIn("DPA与预先医疗指示时间线",
                      [h.value for h in app.subheader])
        self.assertIn("选择DPA历史里程碑", [w.label for w in app.selectbox])
        self.assertIn("选择HLC历史里程碑", [w.label for w in app.selectbox])

if __name__ == "__main__":
    unittest.main()
