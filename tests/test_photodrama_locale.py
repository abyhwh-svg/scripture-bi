"""Check the 1914 study locale inventory, exact source coverage and live widgets."""
import ast
import importlib.util
from pathlib import Path
import unittest
from photodrama_locale import catalog, translate

ROOT=Path(__file__).resolve().parents[1]
CORE=("1914 — Photo-Drama of Creation, world events and prophecy",
      "The seven times and the BCE–CE calculation", "Explore the timeline",
      "Documented history", "Jehovah’s Witness interpretation",
      "Scripture connections and interpretation", "Historical records and chronology sources",
      "Read the passage", "Photo-Drama of Creation premieres", "World War I begins",
      "End of the appointed times")

class PhotoDramaLocaleTests(unittest.TestCase):
    def test_locale_inventory_and_primary_milestones(self):
        tree=ast.parse((ROOT/"network_language.py").read_text())
        languages=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign)
                       and any(getattr(t,"id",None)=="LANGUAGES" for t in n.targets))
        data=catalog()
        self.assertEqual(set(data),set(languages))
        self.assertEqual(len(data),71)
        limited={"cnh","ctd","nv","rom"}
        self.assertEqual({code for code in data if not data[code]},limited)
        for code in set(data)-limited-{"en"}:
            for key in CORE:
                self.assertTrue(data[code][key].strip(),(code,key))
                self.assertNotEqual(data[code][key],key,(code,key))

    def test_all_study_strings_in_east_asian_catalog(self):
        source=ast.parse((ROOT/"photodrama_study.py").read_text())
        values={n.targets[0].id:ast.literal_eval(n.value) for n in source.body
                if isinstance(n,ast.Assign) and getattr(n.targets[0],"id",None) in {"EVENTS","SOURCES","SCRIPTURES"}}
        keys={n.args[0].value for n in ast.walk(source) if isinstance(n,ast.Call)
              and getattr(n.func,"id",None)=="t" and n.args and isinstance(n.args[0],ast.Constant)}
        for event in values["EVENTS"].values():
            keys.update(event[k] for k in ("date","title","kind","detail","reference"))
            keys.update(place[0] for place in event["places"])
        keys.update(values["SOURCES"])
        for reference,(_,explanation) in values["SCRIPTURES"].items():
            keys.update((reference,explanation))
        self.assertEqual(len(keys),74)
        for code in ("zh-Hant","zh","ja"):
            self.assertEqual(set(catalog()[code]),keys)
            for key in keys:
                self.assertNotEqual(translate(key,code),key,(code,key))
        events=values["EVENTS"]
        self.assertEqual(events["premiere"]["date"],"January 11, 1914")
        self.assertEqual(events["war"]["date"],"July 28, 1914")
        self.assertEqual(events["kingdom"]["places"],[])
        self.assertLess(list(events).index("premiere"),list(events).index("war"))
        self.assertLess(list(events).index("war"),list(events).index("kingdom"))

    def test_fallback_preserves_unregistered_text(self):
        self.assertEqual(translate("unregistered","lo",lambda text:"fallback"),"fallback")
        self.assertEqual(translate("unregistered","nv"),"unregistered")
        self.assertEqual(translate("World War I begins","en"),"World War I begins")
        self.assertEqual(translate(42,"zh-Hant"),42)

    @unittest.skipUnless(importlib.util.find_spec("streamlit") and importlib.util.find_spec("plotly"),
                         "Streamlit and Plotly are not installed")
    def test_localized_timeline_navigation(self):
        from streamlit.testing.v1 import AppTest
        for code in ("zh-Hant","zh","ja"):
            app=AppTest.from_string("from photodrama_study import photodrama_study\nphotodrama_study()",default_timeout=60)
            app.query_params["lang"]=code
            app.run()
            self.assertFalse(list(app.exception),str(app.exception))
            widget=app.selectbox(key="prophecy_1914_event")
            self.assertEqual(widget.label,translate("Explore the timeline",code))
            self.assertEqual(widget.value,"premiere")
            self.assertIn(translate("Photo-Drama of Creation premieres",code),widget.options[1])
            widget.select("kingdom").run()
            self.assertFalse(list(app.exception),str(app.exception))
            self.assertEqual(app.selectbox(key="prophecy_1914_event").value,"kingdom")
            self.assertIn(translate("No geographic marker is assigned to this theological event.",code),
                          [element.value for element in app.caption])

if __name__=="__main__":
    unittest.main()
