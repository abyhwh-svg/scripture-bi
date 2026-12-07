import os
import unittest
from historical_data import filter_cliopatria, load_cliopatria

class HistoricalDataTests(unittest.TestCase):
    def test_documented_schema_and_dates(self):
        def feature(name, start, end, kind="POLITY"):
            return {"type":"Feature","properties":{"Name":name,"FromYear":start,"ToYear":end,"Type":kind},"geometry":{"type":"Polygon","coordinates":[[[0,0],[1,0],[1,1],[0,0]]]}}
        data={"type":"FeatureCollection","features":[feature("Babylon",-626,-539),feature("Babylon",-626,-539,"RELATION"),feature("Rome",1,200)]}
        self.assertEqual(len(filter_cliopatria(data,-560,["babylon"])),1)
        self.assertEqual(len(filter_cliopatria(data,-539,["babylon"])),1)
        self.assertEqual(filter_cliopatria(data,-538,["babylon"]),[])
        self.assertEqual(len(filter_cliopatria(data,100,["rome"])),1)

    @unittest.skipUnless(os.getenv("SCRIPTURE_LIVE_DATA_TEST")=="1","Opt-in external dataset download")
    def test_real_polygons(self):
        data=load_cliopatria()
        for year, terms in [(-560,["babylon"]),(-450,["achaemenid","persian"]),(-324,["macedon","alexander"]),(-300,["seleucid","ptolemaic"]), (100,["roman empire","rome"])]:
            with self.subTest(year=year):
                matches=filter_cliopatria(data,year,terms)
                self.assertTrue(matches, f"No source polygons for {year}: {terms}")
                print(year, [x["properties"]["_display_name"] for x in matches])
