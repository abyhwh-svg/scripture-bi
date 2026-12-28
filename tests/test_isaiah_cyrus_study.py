"""Regression tests for the original artwork, source boundaries and UI."""
from hashlib import sha256
import importlib.util
from pathlib import Path
import unittest

from isaiah_cyrus_study import study, catalog, original_chart_bytes, CHART_SHA256, testament_connection
ROOT = Path(__file__).resolve().parents[1]

class IsaiahCyrusTests(unittest.TestCase):
    def test_original_chart_is_byte_identical(self):
        chart=original_chart_bytes()
        self.assertEqual(len(chart),285538)
        self.assertEqual(sha256(chart).hexdigest(), CHART_SHA256)
        self.assertEqual(chart[:4],b"RIFF")
        self.assertEqual(chart[8:12],b"WEBP")

    def test_date_and_evidence_qualifications(self):
        d=study()
        self.assertIn("after 732 BCE",d["trad_desc"])
        self.assertIn("about 200 years",d["trad_desc"])
        self.assertIn("disputed",d["academic_desc"])
        self.assertIn("depends on the traditional attribution",d["academic_desc"])
        self.assertIn("do not independently establish 607 BCE",d["connection"])
        self.assertIn("587/586 BCE",d["connection"])
        self.assertIn("539 BCE",d["fall_desc"])
        evidence={x["id"]:x for x in d["evidence"]}
        self.assertIn("does not name Jerusalem",evidence["cylinder"]["detail"])
        self.assertIn("not a manuscript from before Cyrus",evidence["scroll"]["detail"])
        self.assertIn("not independent proof",evidence["josephus"]["detail"])
        self.assertIn("not the date Isaiah was written",evidence["chronicle"]["detail"])
        self.assertTrue(all(url.startswith("https://") for _,url in d["sources"]))

    def test_testament_links_and_localizations(self):
        d=study()
        html=testament_connection(lambda x:x,"en")
        self.assertIn('class="cyrus-old"',html)
        self.assertIn('class="cyrus-new"',html)
        self.assertIn("/isaiah/44/",html)
        self.assertIn("/2-timothy/3/",html)
        self.assertIn("2 Timothy 3:16",html)
        self.assertIn(["Psalms",119,"160"],d["connection_refs"])
        needed={v for v in d.values() if isinstance(v,str)}
        needed.update(item[k] for item in d["evidence"] for k in ("title","date","detail"))
        needed.update(label for label,_ in d["sources"])
        needed.update(item["source"][0] for item in d["evidence"] if item.get("source"))
        for locale in ("he","ar","de","ru","el","zh","es","pt","ja","zh-Hant","fr"):
            self.assertEqual(set(catalog()[locale]),needed)
            self.assertTrue(all(catalog()[locale].values()))
        he=catalog()["he"]
        self.assertIn('dir="rtl"',testament_connection(lambda x:he.get(x,x),"he"))
        self.assertIn("ישעיהו מציין",testament_connection(lambda x:he.get(x,x),"he"))

    def test_integration(self):
        text=(ROOT/"prophecy.py").read_text(encoding="utf-8")
        self.assertIn('isaiah_cyrus_panel(key="prophecy_1914_cyrus")',text)
        self.assertIn('isaiah_cyrus_panel(key="prophecy_babylon_cyrus")',text)
        self.assertLess(text.index("testament_panel()"),text.index("original_chart_panel()"))
        self.assertLess(text.index("original_chart_panel()"),text.index("photodrama_study()"))

    @unittest.skipUnless(importlib.util.find_spec("streamlit"),"Streamlit not installed")
    def test_runtime_evidence_selection(self):
        from streamlit.testing.v1 import AppTest
        app=AppTest.from_string("from isaiah_cyrus_study import isaiah_cyrus_panel, original_chart_panel\nisaiah_cyrus_panel()\noriginal_chart_panel()")
        app.run(timeout=60)
        self.assertFalse(list(app.exception),str(app.exception))
        for item in study()["evidence"]:
            app.selectbox(key="isaiah_cyrus_evidence").select(item["id"]).run(timeout=60)
            self.assertFalse(list(app.exception),str(app.exception))
            self.assertEqual(app.session_state["isaiah_cyrus_evidence"],item["id"])
            self.assertTrue(any(item["detail"] in m.value for m in app.markdown))

if __name__ == "__main__":
    unittest.main()
