"""Coverage and locale invariants for the Daniel 11 globe."""
import ast
import importlib.util
import json
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]

class Daniel11WorldwideTests(unittest.TestCase):
    def test_every_registered_language_has_section_navigation(self):
        # Read the real site's registered locale list without importing Streamlit.
        tree=ast.parse((ROOT / "network_language.py").read_text(encoding="utf-8"))
        langs=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign)
                   and any(isinstance(t,ast.Name) and t.id=="LANGUAGES" for t in n.targets))
        data=json.loads((ROOT / "geopolitical_translations.json").read_text(encoding="utf-8"))
        core=("King of the north and king of the south","🔵 King of the north",
              "🔴 King of the south","🌐 Allies","🌍 All governments","Explore a region",
              "All countries","Africa","South America","Choose a highlighted country",
              "Political relationships","UN voting patterns","Diplomatic voting evidence",
              "Map evidence","Yes","No","Abstained","Did not vote",
              "Voting records and methodology","Resolution")
        timeline=("Country-by-country map key","Selected country: ","Daniel 11 timeline period",
                  "Pause timeline","Play timeline","World War I era","World War II",
                  "After World War II","View all historical milestones")
        self.assertEqual(len(langs),71)
        self.assertEqual(set(data),set(langs)-{"en"})
        for lang,strings in data.items():
            with self.subTest(lang=lang):
                self.assertTrue(all(strings.get(k) for k in core+timeline))
                self.assertNotEqual(strings[core[0]],core[0])
                self.assertNotEqual(strings["🔵 King of the north"],strings["🔴 King of the south"])
                self.assertEqual(len({strings[k] for k in ("Yes","No","Abstained","Did not vote")}),4)
                self.assertTrue(set(strings).issubset(data["es"]))
                self.assertGreaterEqual(len(strings),30)
        self.assertEqual(len(data["es"]),489)
        self.assertIn("Náhookǫsjí",data["nv"]["🔵 King of the north"])
        self.assertIn("Shádiʼááhjí",data["nv"]["🔴 King of the south"])
        self.assertIn("北方的王",data["nan"]["🔵 King of the north"])

    def test_locale_and_geography(self):
        fake_st = SimpleNamespace(query_params={"lang":"es"},session_state={})
        fake_lang = SimpleNamespace(translate=lambda text: text)
        with patch.dict(sys.modules, {"streamlit":fake_st,"network_language":fake_lang}):
            sys.path.insert(0,str(ROOT))
            try:
                import geopolitical_localization as loc
                import global_relationships as world
                with patch.object(loc, "st", fake_st), patch.object(loc, "network_translate", fake_lang.translate):
                    self.assertEqual(loc.tr("Daniel 11 timeline period"),"Periodo de la cronología de Daniel 11")
                    self.assertEqual(loc.tr("South America"),"Sudamérica")
                    self.assertEqual(loc.tr("Brazil"),"Brasil")
                    fake_st.query_params["lang"]="ar"
                    self.assertNotEqual(loc.tr("Choose a highlighted country"),"Choose a highlighted country")
                    fake_st.query_params["lang"]="en"
                    self.assertEqual(loc.tr("King of the north and king of the south"),"King of the north and king of the south")
                    original=[("North",["RUS"],"blue"),("South",["USA"],"red"),("Britain",["GBR"],"red"),
                              ("CSTO",["BLR","KAZ","KGZ","TJK"],"blue"),("Russia-PRK",["PRK"],"blue"),
                              ("strategic",["CHN","IRN"],"blue"),("India",["IND"],"gray"),
                              ("NATO",["CAN","FRA","DEU"],"red"),("US treaty",["AUS","JPN","KOR","PHL","THA"],"red")]
                    groups=world.extend_groups(original)
                    codes=[c for _,group,_ in groups for c in group]
                    self.assertEqual(len(codes),len(set(codes)))
                    self.assertEqual(set(codes),world.WORLD_CODES)
                    by_label={label:set(codes) for label,codes,_ in groups}
                    self.assertIn("BRA",by_label["Overlapping US designation and BRICS cooperation"])
                    self.assertTrue({"EGY","MAR","TUN","NGA"}.issubset(by_label["Documented Western cooperation and Russian security agreements — overlapping"]))
                    self.assertTrue({"ARG","COL","KEN"}.issubset(by_label["US major non-NATO ally designation — not mutual defence"]))
                    self.assertTrue({"ZAF"}.issubset(by_label["BRICS members — political and economic cooperation"]))
                    self.assertTrue({"BOL"}.issubset(by_label["BRICS partners — political and economic cooperation"]))
                    profiles=world.expand_profiles({"Russia":("RUS","current identification","distinction","url")},groups)
                    self.assertEqual(len(profiles),249)
                    self.assertEqual(profiles["Russia"][1],"current identification")
                    self.assertIn("Brazil",world.region_countries(profiles,"South America"))
                    self.assertIn("South Africa",world.region_countries(profiles,"Africa"))
                    self.assertEqual(len(world.region_countries(profiles,"All countries")),249)
                    self.assertGreaterEqual(len(world.region_countries(profiles,"Africa")),54)
                    self.assertGreaterEqual(len(world.region_countries(profiles,"South America")),12)
                    self.assertEqual(profiles["Madagascar"][3],"https://foi.se/rest-api/report/FOI-R--5983--SE")
                    self.assertTrue({"MLI","BFA","NER","CUB","NIC","VEN"}.issubset(by_label["Russia-linked security cooperation — documented, dated records"]))
                    self.assertTrue({"FSM","MHL","PLW"}.issubset(by_label["U.S. Compact of Free Association — defence responsibility"]))
                    from political_evidence import CLUSTERS,DATA,vote_groups,AFRICA_RECORDS,AFRICA_EFFECTIVE,US_SPP,DORMANT_SPP
                    self.assertEqual(len(AFRICA_RECORDS),39)
                    self.assertEqual(len(AFRICA_EFFECTIVE),37)
                    self.assertNotIn("LBY",AFRICA_EFFECTIVE)
                    self.assertNotIn("TGO",AFRICA_EFFECTIVE)
                    self.assertFalse(US_SPP & DORMANT_SPP)
                    self.assertTrue({"CHL","ECU","GUY","PRY","SUR","URY"}.issubset(US_SPP))
                    self.assertEqual(len(CLUSTERS),193)
                    self.assertTrue(all(set(r["votes"])==set(CLUSTERS) for r in DATA["votes"].values()))
                    self.assertTrue(all(len(r["votes"])==193 for r in DATA["votes"].values()))
                    self.assertEqual(DATA["votes"]["ES-11/7"]["votes"]["USA"],"N")
                    self.assertEqual(DATA["votes"]["ES-11/7"]["votes"]["GBR"],"Y")
                    self.assertEqual(DATA["votes"]["ES-11/10"]["votes"]["USA"],"A")
                    self.assertEqual(set(c for _,codes,_ in vote_groups(world.WORLD_CODES) for c in codes),world.WORLD_CODES)
                    self.assertNotIn("Madagascar",world.region_countries(profiles,"South America"))
            finally:
                sys.path.remove(str(ROOT))

    @unittest.skipUnless(importlib.util.find_spec("streamlit"), "Streamlit not installed locally")
    def test_live_widget_locale_and_region(self):
        from streamlit.testing.v1 import AppTest
        app=AppTest.from_string("from geopolitical_prophecy import geopolitical_panel\ngeopolitical_panel(synchronized_history=True)",default_timeout=60)
        app.query_params["lang"]="es"
        app.run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertEqual(app.selectbox(key="prophecy_country_profile").value,"Russia")
        self.assertTrue(any(b.label=="🌐 Aliados" for b in app.button))
        app.radio(key="prophecy_region").set_value("South America").run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertIn("Brasil",app.selectbox(key="prophecy_country_profile").options)
        app.selectbox(key="prophecy_country_profile").select("Brazil").run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertEqual(app.selectbox(key="prophecy_country_profile").value,"Brazil")
        app.radio(key="prophecy_region").set_value("Africa").run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertIn("Sudáfrica",app.selectbox(key="prophecy_country_profile").options)
        app.radio(key="prophecy_map_evidence").set_value("UN voting patterns").run()
        self.assertFalse(list(app.exception),str(app.exception))
        app.selectbox(key="daniel11_history_period").select("World War II").run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertEqual(app.selectbox(key="daniel11_history_period").value,"World War II")

    @unittest.skipUnless(importlib.util.find_spec("streamlit"), "Streamlit not installed locally")
    def test_live_new_language_packs(self):
        from streamlit.testing.v1 import AppTest
        app=AppTest.from_string("from geopolitical_prophecy import geopolitical_panel\ngeopolitical_panel(synchronized_history=True)",default_timeout=60)
        data=json.loads((ROOT / "geopolitical_translations.json").read_text(encoding="utf-8"))
        for lang in ("cnh","ctd","nv","nan","rom"):
            with self.subTest(lang=lang):
                app.query_params["lang"]=lang
                app.run()
                self.assertFalse(list(app.exception),str(app.exception))
                self.assertTrue(any(b.label==data[lang]["🔵 King of the north"] for b in app.button))
                self.assertEqual(app.radio(key="prophecy_region").label,data[lang]["Explore a region"])
                self.assertTrue(any("draft translation" in c.value.lower() or "draft terminology" in c.value.lower() for c in app.caption))
        # State stays canonical despite switching translated labels.
        app.radio(key="prophecy_region").set_value("South America").run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertEqual(app.radio(key="prophecy_region").value,"South America")

    @unittest.skipUnless(importlib.util.find_spec("streamlit"), "Streamlit not installed locally")
    def test_prophecy_entry_point_uses_daniel11_locale(self):
        from streamlit.testing.v1 import AppTest
        app=AppTest.from_string("from prophecy import prophecy_panel\nprophecy_panel()",default_timeout=60)
        app.query_params["lang"]="nan"
        app.run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertEqual(app.button(key="subject_Geopolitics").label,"北方的王佮南方的王")
        app.button(key="subject_Geopolitics").click().run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertTrue(any(h.value=="北方的王佮南方的王" for h in app.title))
