"""Coverage and locale invariants for the Daniel 11 globe."""
import importlib.util
import json
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]

class Daniel11WorldwideTests(unittest.TestCase):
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
                    self.assertTrue({"BRA","EGY"}.issubset(set(groups[12][1])))
                    self.assertTrue({"ARG","COL","KEN","MAR","TUN"}.issubset(set(groups[9][1])))
                    self.assertTrue({"ZAF","ETH"}.issubset(set(groups[10][1])))
                    self.assertTrue({"BOL","NGA","UGA"}.issubset(set(groups[11][1])))
                    profiles=world.expand_profiles({"Russia":("RUS","current identification","distinction","url")},groups)
                    self.assertEqual(len(profiles),249)
                    self.assertEqual(profiles["Russia"][1],"current identification")
                    self.assertIn("Brazil",world.region_countries(profiles,"South America"))
                    self.assertIn("South Africa",world.region_countries(profiles,"Africa"))
                    self.assertEqual(len(world.region_countries(profiles,"All countries")),249)
                    self.assertGreaterEqual(len(world.region_countries(profiles,"Africa")),54)
                    self.assertGreaterEqual(len(world.region_countries(profiles,"South America")),12)
                    self.assertEqual(profiles["Madagascar"][3],"")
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
        app.selectbox(key="daniel11_history_period").select("World War II").run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertEqual(app.selectbox(key="daniel11_history_period").value,"World War II")
