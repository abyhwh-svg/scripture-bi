"""Historical chronology, uncertainty, and interaction integration tests."""
import ast
import importlib.util
from pathlib import Path
import unittest

from hellenistic_timeline import (YEARS, MILESTONES, writings, locale_catalog, active_writings,
    composition_markers, midpoint, schematic_regions, figure_for_year, year_label, translator, required_translation_keys, translation_complete)
ROOT=Path(__file__).resolve().parents[1]

class HellenisticTests(unittest.TestCase):
    def test_no_year_zero_and_ordering(self):
        self.assertEqual(YEARS[0],-400)
        self.assertEqual(YEARS[-1],300)
        self.assertNotIn(0,YEARS)
        self.assertEqual(sorted(m[0] for m in MILESTONES),[m[0] for m in MILESTONES])
        with self.assertRaises(ValueError):
            year_label(0)

    def test_catalog_includes_all_comparative_records(self):
        import csv
        with (ROOT/"canon.csv").open(encoding="utf-8") as source:
            names={r["Writing"] for r in csv.DictReader(source)}
        self.assertEqual(names,{r["name"] for r in writings()})
        self.assertEqual(len(writings()),26)
        self.assertEqual(len({r["id"] for r in writings()}),26)
        for r in writings():
            if r["start"] is None:
                self.assertIsNone(r["end"]);self.assertIsNone(r["point"])
            else:
                self.assertLessEqual(r["start"],r["end"])
                self.assertIn(midpoint(r),YEARS)

    def test_dates_constrain_composition_markers(self):
        def names(year):
            return {r["name"] for group in composition_markers(year).values() for r in group}
        self.assertEqual(names(-180),{"Sirach"})
        self.assertEqual(names(-100),{"1 Maccabees","Wisdom of Solomon","3 Maccabees"})
        self.assertEqual(names(-323),set())
        self.assertNotIn("2 Maccabees",names(-100))
        self.assertNotIn("Tobit",names(-180))
        self.assertIn("Tobit",{r["name"] for r in active_writings(-180)})
        self.assertNotIn("1 Meqabyan",{r["name"] for r in active_writings(100)})

    def test_changing_political_regions(self):
        names=lambda year:{n for n,_ in schematic_regions(year)}
        self.assertEqual(names(-323),{"Alexander's empire"})
        self.assertEqual(names(-315),{"Contested successor territories"})
        self.assertEqual(names(-301),{"Cassander","Lysimachus","Seleucus","Ptolemy"})
        self.assertNotIn("Lysimachus",names(-200))
        self.assertIn("Hasmonean Judea",names(-120))
        self.assertNotIn("Hasmonean Judea",names(-60))
        self.assertNotIn("Ptolemaic Egypt",names(-30))
        self.assertIn("Roman rule",names(70))

    def test_locale_inventory_and_component(self):
        tree=ast.parse((ROOT/"network_language.py").read_text())
        expected=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign)
            and any(getattr(t,"id",None)=="LANGUAGES" for t in n.targets))
        data=locale_catalog()
        self.assertEqual(set(data),set(expected))
        key="Alexander and the additional writings"
        self.assertEqual(sum(key in labels for labels in data.values()),67)
        for code in ("es","pt","ja","zh","zh-Hant","he","ar","ru","el","fr","de"):
            self.assertNotEqual(data[code][key],key)
            self.assertTrue(all(r["name"] in data[code] for r in writings()))
        self.assertEqual(sum(translation_complete(code) for code in expected),39)
        for code in ("ru","el","es","pt","fr","de","ja","zh","zh-Hant","ar","he","hi","hy","uz","ko","it","ro","uk","pl","sv","tr","az","ka","vi","th","km","my","bn","ne","fa","ur","ps","nb","tl","af","lt","lv","be"):
            self.assertEqual(set(data[code]),required_translation_keys())
            self.assertTrue(translation_complete(code))
            self.assertTrue(all(data[code][key].strip() for key in required_translation_keys()))
            tr=translator(code)
            for r in writings():
                self.assertNotEqual(tr(r["context"]),r["context"])
            self.assertNotEqual(tr("Maccabean revolt"),"Maccabean revolt")
        self.assertFalse(translation_complete("am"))
        component=(ROOT/"hellenistic_timeline_component"/"index.html").read_text()
        self.assertIn('scroller.addEventListener("scroll"',component)
        self.assertIn("streamlit:setComponentValue",component)
        self.assertIn("aria-valuetext",component)
        self.assertIn("hellenistic_panel", (ROOT/"historical_globes.py").read_text())
        self.assertIn("hellenistic_panel", (ROOT/"additional_writings.py").read_text())

    def test_new_locale_dates(self):
        self.assertEqual(year_label(-323,translator("hi"),"hi"),"३२३ ईसा पूर्व")
        self.assertEqual(year_label(-323,translator("hy"),"hy"),"323 մ.թ.ա.")
        self.assertEqual(year_label(-323,translator("uz"),"uz"),"323 mil. avv.")
        self.assertEqual(year_label(-323,translator("ko"),"ko"),"기원전 323년")
        self.assertEqual(year_label(-323,translator("it"),"it"),"323 a.E.V.")
        self.assertEqual(year_label(-323,translator("ro"),"ro"),"323 î.e.n.")
        self.assertEqual(year_label(-323,translator("uk"),"uk"),"323 до н. е.")
        self.assertEqual(year_label(-323,translator("pl"),"pl"),"323 p.n.e.")
        self.assertEqual(year_label(-323,translator("sv"),"sv"),"323 f.v.t.")
        self.assertEqual(year_label(-323,translator("tr"),"tr"),"323 MÖ")
        self.assertEqual(year_label(-323,translator("az"),"az"),"323 e.ə.")
        self.assertEqual(year_label(-323,translator("ka"),"ka"),"323 ძვ. წ.")
        self.assertEqual(year_label(-323,translator("vi"),"vi"),"323 TCN")
        self.assertEqual(year_label(-323,translator("th"),"th"),"๓๒๓ ก่อน ค.ศ.")
        self.assertEqual(year_label(-323,translator("km"),"km"),"៣២៣ មុន គ.ស.")
        self.assertEqual(year_label(-323,translator("my"),"my"),"၃၂၃ ဘီစီအီး")
        self.assertEqual(year_label(-323,translator("bn"),"bn"),"৩২৩ খ্রিস্টপূর্ব")
        self.assertEqual(year_label(-323,translator("ne"),"ne"),"३२३ ईसापूर्व")
        self.assertEqual(year_label(-323,translator("fa"),"fa"),"۳۲۳ پیش از میلاد")
        self.assertEqual(year_label(-323,translator("ur"),"ur"),"۳۲۳ قبل مسیح")
        self.assertEqual(year_label(-323,translator("ps"),"ps"),"۳۲۳ له میلاد مخکې")
        self.assertEqual(year_label(-323,translator("nb"),"nb"),"323 fvt.")
        self.assertEqual(year_label(-323,translator("tl"),"tl"),"323 B.C.E.")
        self.assertEqual(year_label(-323,translator("af"),"af"),"323 v.G.J.")
        self.assertEqual(year_label(70,translator("nb"),"nb"),"70 evt.")
        self.assertEqual(year_label(70,translator("tl"),"tl"),"70 C.E.")
        self.assertEqual(year_label(70,translator("af"),"af"),"70 G.J.")
        self.assertEqual(year_label(-323,translator("lt"),"lt"),"323 pr. m. e.")
        self.assertEqual(year_label(-323,translator("lv"),"lv"),"323 p. m. ē.")
        self.assertEqual(year_label(-323,translator("be"),"be"),"323 да н. э.")
        self.assertEqual(year_label(70,translator("lt"),"lt"),"70 m. e.")
        self.assertEqual(year_label(70,translator("lv"),"lv"),"70 m. ē.")
        self.assertEqual(year_label(70,translator("be"),"be"),"70 н. э.")

    def test_rtl_text_and_chronological_controls(self):
        self.assertEqual(year_label(-323,translator("ar"),"ar"),"٣٢٣ ق.م.")
        self.assertEqual(year_label(-323,translator("he"),"he"),"323 לפנה״ס")
        self.assertEqual(year_label(70,translator("ar"),"ar"),"٧٠ م.")
        component=(ROOT/"hellenistic_timeline_component"/"index.html").read_text()
        self.assertIn('["ar","he","fa","ur","ps"].includes(a.locale)?"rtl":"ltr"',component)
        self.assertIn('.scroller{direction:ltr;',component)
        self.assertIn('id="year" type="range" step="1" dir="ltr"',component)
        self.assertIn('class="timeline-nav" dir="ltr"',component)
        self.assertIn('b.dir=document.documentElement.dir',component)
        self.assertIn('label.dir="auto"',component)

    @unittest.skipUnless(importlib.util.find_spec("plotly"),"Plotly not installed")
    def test_plotly_map_builds_and_has_relevant_markers(self):
        fig,mode=figure_for_year(-180,lambda t:t)
        self.assertEqual(mode,"schematic")
        marks=[t for t in fig.data if t.name=="Composition locations"]
        self.assertEqual(len(marks),1)
        self.assertIn("Sirach",marks[0].text[0])
        fig2,_=figure_for_year(-323,lambda t:t,view="world")
        self.assertFalse(any(t.name=="Composition locations" for t in fig2.data))
        self.assertEqual(fig2.layout.geo.projection.type,"natural earth")
        for locale in ("ru","el","es","pt","fr","de","ja","zh","zh-Hant","ar","he","hi","hy","uz","ko","it","ro","uk","pl","sv","tr","az","ka","vi","th","km","my","bn","ne","fa","ur","ps","nb","tl","af","lt","lv","be"):
            tr=translator(locale)
            localized,_=figure_for_year(-301,tr,locale)
            self.assertIn(tr("Seleucus"),{trace.name for trace in localized.data})
            localized,_=figure_for_year(-180,tr,locale)
            marker=next(trace for trace in localized.data if trace.name==tr("Composition locations"))
            self.assertIn(tr("Sirach"),marker.text[0])
            self.assertIn(tr("Jerusalem"),marker.text[0])

    @unittest.skipUnless(importlib.util.find_spec("streamlit") and importlib.util.find_spec("plotly"),"Runtime not installed")
    def test_streamlit_panel_book_selection_moves_date(self):
        from streamlit.testing.v1 import AppTest
        app=AppTest.from_string("from hellenistic_timeline import hellenistic_panel\nhellenistic_panel('test')", default_timeout=60)
        app.run()
        self.assertFalse(list(app.exception),str(app.exception))
        selected=next(r for r in writings() if r["name"]=="Sirach")
        app.selectbox(key="test_book").select(selected["id"]).run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertEqual(app.session_state["test_year"],midpoint(selected))
        self.assertEqual(app.selectbox(key="test_book").value,selected["id"])

if __name__=="__main__":
    unittest.main()
