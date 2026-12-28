"""Regression tests for screenshot-reported untranslated navigation and title labels."""
import ast
import importlib.util
import json
from pathlib import Path
import unittest
from scripture_ui_locale import catalog, register, globe_labels
ROOT=Path(__file__).resolve().parents[1]
SCREENSHOT_KEYS=("BIBLE PROPHECY","ARCHAEOLOGY","ADDITIONAL WRITINGS","HUMAN START","← Return to Bible atlas","Choose research area","Prophecy and fulfillment","Context determines meaning: examine surrounding verses, language, audience, history and related passages. Distinguish explicit explanations from interpretive applications.")
SUBJECT_KEYS=("Babylon — literal and symbolic","Future of Earth","Alexander — Daniel 8","Woman and offspring — Genesis 3:15","Daniel 2 — Succession of world powers","Jesus Christ — the promised Messiah","← RETURN TO BIBLE PROPHECY")
class ScriptureUILocaleTests(unittest.TestCase):
    def test_all_locale_codes_and_navigation_coverage(self):
        source=ast.parse((ROOT/"network_language.py").read_text())
        supported=next(ast.literal_eval(n.value) for n in source.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=="LANGUAGES" for t in n.targets))
        data=catalog()
        self.assertEqual(set(data),set(supported))
        self.assertEqual(len(data),71)
        # Navajo remains in development rather than claiming unreviewed full translations.
        self.assertEqual(data["nv"],{})
        for lang in set(data)-{"en","nv"}:
            with self.subTest(lang=lang):
                for key in SCREENSHOT_KEYS+SUBJECT_KEYS:
                    self.assertIn(key,data[lang])
                    self.assertTrue(data[lang][key].strip())
                self.assertNotEqual(data[lang]["Prophecy and fulfillment"],"Prophecy and fulfillment")
                self.assertNotEqual(data[lang]["Choose research area"],"Choose research area")
        dummy={lang:{} for lang in supported}
        register(dummy)
        self.assertEqual(dummy["zh-Hant"]["ADDITIONAL WRITINGS"],"其他文獻")
        self.assertEqual(dummy["nan"]["Prophecy and fulfillment"],"預言佮應驗")
        self.assertEqual(dummy["zh"]["Choose research area"],"选择研究领域")

    def test_chinese_atlas_controls_and_globe(self):
        data=catalog()
        tree=ast.parse((ROOT/"app.py").read_text())
        keys={n.args[0].value for n in ast.walk(tree) if isinstance(n,ast.Call)
              and isinstance(n.func,ast.Name) and n.func.id=="t" and n.args
              and isinstance(n.args[0],ast.Constant) and isinstance(n.args[0].value,str)}
        # These other familiar labels already reside in the shared language layer.
        keys-={"Scripture","Open Motherboard","← Home","Books","Writers","Geography","Archaeology"}
        for lang in ("zh","zh-Hant","nan"):
            with self.subTest(lang=lang):
                self.assertFalse(keys-set(data[lang]),str(keys-set(data[lang])))
                self.assertEqual(globe_labels(lang,{"Flat map":"Flat map"})["Flat map"],data[lang]["Flat map"])

    @unittest.skipUnless(importlib.util.find_spec("streamlit"),"Streamlit not installed")
    def test_live_prophecy_menu_labels(self):
        from streamlit.testing.v1 import AppTest
        data=catalog()
        app=AppTest.from_string("from prophecy import prophecy_panel\nprophecy_panel()",default_timeout=60)
        for lang in ("zh-Hant","nan","zh","ja","hy","ar"):
            with self.subTest(lang=lang):
                app.query_params["lang"]=lang
                app.run()
                self.assertFalse(list(app.exception),str(app.exception))
                self.assertEqual(app.header[0].value,data[lang]["Prophecy and fulfillment"])
                self.assertEqual(app.button(key="subject_Babylon").label,data[lang]["Babylon — literal and symbolic"])
                self.assertTrue(any(data[lang][SCREENSHOT_KEYS[-1]]==x.value for x in app.info))

    @unittest.skipUnless(importlib.util.find_spec("streamlit"),"Streamlit not installed")
    def test_screenshot_surface(self):
        from streamlit.testing.v1 import AppTest
        data=catalog()
        app=AppTest.from_file(str(ROOT/"app.py"),default_timeout=90)
        app.query_params["lang"]="nan"
        app.session_state["atlas_open"]=True
        app.session_state["atlas_page"]="Prophecy"
        app.run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertEqual(app.button(key="network-nav-Comparative canon").label,data["nan"]["ADDITIONAL WRITINGS"])
        self.assertEqual(app.button(key="network-nav-Human Start").label,data["nan"]["HUMAN START"])
        self.assertTrue(any(x.label==data["nan"]["Choose research area"] for x in app.selectbox))
        self.assertTrue(any(h.value==data["nan"]["Prophecy and fulfillment"] for h in app.header))
