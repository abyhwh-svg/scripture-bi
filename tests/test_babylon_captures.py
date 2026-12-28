"""Update 122: event order, source boundaries, localizations and interaction."""
from pathlib import Path
import importlib.util
import unittest

from babylon_captures import study, catalog, comparison_html, date_text, refs_markdown
ROOT = Path(__file__).resolve().parents[1]

class BabylonCaptureTests(unittest.TestCase):
    def test_events_are_distinct(self):
        d=study()
        stages=d["stages"]
        self.assertEqual([s["id"] for s in stages], ["replacement","oath","destruction","cyrus"])
        self.assertEqual([(s["mainstream"], s["witness"]) for s in stages],
                         [("597","617"),(None,None),("587/586","607"),("539","539")])
        self.assertIn("not destroyed",stages[0]["summary"])
        self.assertIn("oath",stages[1]["summary"])
        self.assertIn("Solomon’s temple were destroyed",stages[2]["summary"])
        self.assertIn("distinct events",stages[3]["summary"])
        self.assertIn("not the later destruction",d["mainstream_method"])
        self.assertIn("religious chronology",d["witness_method"])

    def test_scriptural_references(self):
        d=study()
        self.assertIn(["Ezekiel",17,"11–21"],d["stages"][1]["refs"])
        self.assertIn(["2 Kings",24,"8–17"],d["stages"][0]["refs"])
        self.assertIn(["2 Kings",25,"8–12"],d["stages"][2]["refs"])
        self.assertIn(["Daniel",9,"1–2"],d["witness_refs"])
        refs=refs_markdown(d["stages"][1]["refs"],lambda x:x,"en")
        self.assertIn("/ezekiel/17/",refs)
        self.assertNotIn("javascript:",refs)
        self.assertTrue(all(url.startswith("https://") for _,url in d["sources"]))

    def test_comparison_table_and_rtl(self):
        html=comparison_html(lambda x:x,"en")
        self.assertIn('scope="row"',html)
        self.assertIn('colspan="2"',html)
        for value in ["597 BCE","617 BCE","587/586 BCE","607 BCE","539 BCE"]:
            self.assertIn(value,html)
        self.assertEqual(html.count("539 BCE"),2)
        self.assertLess(html.index("First capture"),html.index("Second capture"))
        labels=catalog()["he"]
        hebrew=comparison_html(lambda x:labels.get(x,x),"he")
        self.assertIn('dir="rtl"',hebrew)
        self.assertIn("617 לפנה״ס",hebrew)
        self.assertIn("חורבן בית המקדש",hebrew)
        self.assertEqual(date_text("539",lambda x:"紀元前","ja"),"紀元前539年")
        self.assertEqual(date_text("539",lambda x:"公元前","zh-Hant"),"公元前539年")

    def test_translation_strings_and_integration(self):
        d=study()
        needed={v for v in d.values() if isinstance(v,str)}
        needed.update(s[k] for s in d["stages"] for k in ("title","status","summary"))
        needed.update(label for label,_ in d["sources"])
        for locale in ("es","pt","de","ja","he","ar","zh","ru","el","zh-Hant","fr"):
            self.assertEqual(set(catalog()[locale]),needed)
            self.assertTrue(all(catalog()[locale].values()))
        prophecy=(ROOT/"prophecy.py").read_text(encoding="utf-8")
        self.assertIn('babylon_captures_panel(key="prophecy_1914_captures")',prophecy)
        self.assertIn('babylon_captures_panel(key="prophecy_babylon_captures")',prophecy)
        self.assertLess(prophecy.index("testament_panel()"),prophecy.index('babylon_captures_panel(key="prophecy_1914_captures")'))
        self.assertLess(prophecy.index('babylon_captures_panel(key="prophecy_1914_captures")'),prophecy.index("photodrama_study()"))

    @unittest.skipUnless(importlib.util.find_spec("streamlit"),"Streamlit not installed")
    def test_runtime_selection(self):
        from streamlit.testing.v1 import AppTest
        app=AppTest.from_string("from babylon_captures import babylon_captures_panel\nbabylon_captures_panel()")
        app.run(timeout=60)
        self.assertFalse(list(app.exception),str(app.exception))
        for stage in ("oath","destruction","cyrus","replacement"):
            app.selectbox(key="babylon_captures_event").select(stage).run(timeout=60)
            self.assertFalse(list(app.exception),str(app.exception))
            self.assertEqual(app.session_state["babylon_captures_event"],stage)
            expected=next(s["summary"] for s in study()["stages"] if s["id"]==stage)
            self.assertTrue(any(expected in m.value for m in app.markdown))

if __name__ == "__main__":
    unittest.main()
