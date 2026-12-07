import unittest
from io import StringIO
from pathlib import Path
import pandas as pd
from streamlit.testing.v1 import AppTest
from messiah_research import RECORDS, METADATA, EVIDENCE, EVENTS

class MessiahTests(unittest.TestCase):
    def test_catalog_integrity(self):
        tables = [pd.read_csv(StringIO(s),sep="|",header=None) for s in (RECORDS,METADATA,EVIDENCE)]
        self.assertEqual([len(t) for t in tables],[38,38,38])
        for t in tables:
            self.assertTrue(t[0].is_unique)
            self.assertEqual(set(t[0]),set(tables[0][0]))
            self.assertFalse(t.isna().any().any())
        self.assertEqual(tables[0][3].value_counts().to_dict(),{"Fulfilled":31,"Continuing":5,"Future":2})
        events = pd.read_csv(StringIO(EVENTS),sep="|",header=None)
        self.assertTrue(events[2].is_unique)
        self.assertFalse(events.isna().any().any())

    def test_workspace(self):
        app = AppTest.from_string("from messiah_research import messiah_panel\nmessiah_panel()",default_timeout=60).run()
        self.assertFalse(list(app.exception),str(app.exception))
        for status in ["Fulfilled","Continuing","Future","All"]:
            app.selectbox(key="messiah_status").select(status).run()
            self.assertFalse(list(app.exception),str(app.exception))
        app.selectbox(key="messiah_stage").select("Final week").run()
        self.assertFalse(list(app.exception),str(app.exception))
        app.selectbox(key="messiah_evidence").select("Explicit fulfillment").run()
        self.assertFalse(list(app.exception),str(app.exception))

if __name__ == "__main__":
    unittest.main()
