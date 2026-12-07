import unittest
from streamlit.testing.v1 import AppTest

class ResearchNavigationTests(unittest.TestCase):
    def test_prophecy_landing(self):
        app=AppTest.from_string("from prophecy import prophecy_panel\nprophecy_panel()",default_timeout=60).run()
        self.assertFalse(list(app.exception),str(app.exception))
        for key in ["Babylon","Future","Alexander","Woman","1914","Geopolitics","Messiah"]:
            self.assertIsNotNone(app.button(key="subject_"+key))
        for key in ["Future","Woman","Messiah","Alexander","Babylon","1914","Geopolitics"]:
            app.button(key="subject_"+key).click().run()
            self.assertFalse(list(app.exception),str(app.exception))
            next(b for b in app.button if b.label=="← RETURN TO BIBLE PROPHECY").click().run()
            self.assertFalse(list(app.exception),str(app.exception))

    def test_additional_collections(self):
        app=AppTest.from_string("from additional_writings import additional_map\nadditional_map()",default_timeout=60).run()
        self.assertFalse(list(app.exception),str(app.exception))
        for collection in ["Christendom","Islam","Jewish","All"]:
            app.selectbox(key="additional_collection").select(collection).run()
            self.assertFalse(list(app.exception),str(app.exception))
            if collection=="Christendom":
                app.selectbox(key="additional_tradition").select("Latter-day Saints — Mormonism").run()
                self.assertFalse(list(app.exception),str(app.exception))
                self.assertEqual(len(app.dataframe[0].value),3)

    def test_department_entrance(self):
        app=AppTest.from_string("from canon import canon_panel\ncanon_panel()",default_timeout=60).run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertEqual(len(app.dataframe),0)
        for key in ["Jewish","Christendom","Islam"]:
            app.button(key="department_"+key).click().run()
            self.assertFalse(list(app.exception),str(app.exception))
            self.assertGreater(len(app.dataframe),0)
            app.button(key="department_return").click().run()
            self.assertFalse(list(app.exception),str(app.exception))
            self.assertEqual(len(app.dataframe),0)
