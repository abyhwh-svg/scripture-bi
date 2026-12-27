import unittest
from streamlit.testing.v1 import AppTest
from photodrama_study import EVENTS, elapsed_bce_ce, timeline_figure

class PhotoDramaTests(unittest.TestCase):
    def test_order_and_evidence(self):
        keys = list(EVENTS)
        self.assertLess(keys.index("premiere"), keys.index("war"))
        self.assertLess(keys.index("war"), keys.index("kingdom"))
        self.assertEqual(EVENTS["premiere"]["date"], "January 11, 1914")
        self.assertEqual(EVENTS["war"]["date"], "July 28, 1914")
        self.assertEqual(EVENTS["kingdom"]["kind"], "Jehovah’s Witness interpretation")
        self.assertEqual(EVENTS["kingdom"]["places"], [])
        self.assertEqual(elapsed_bce_ce(607, 1914), 2520)
        self.assertEqual(elapsed_bce_ce(1, 1), 1)
        with self.assertRaises(ValueError):
            elapsed_bce_ce(0, 1914)

    def test_geographic_focus(self):
        fig = timeline_figure("premiere")
        self.assertAlmostEqual(fig.layout.geo.projection.rotation.lon, -74.01)
        active = [trace for trace in fig.data if trace.marker.size == 15]
        self.assertEqual(len(active), 1)
        self.assertEqual(list(active[0].customdata), ["premiere"])
        kingdom = timeline_figure("kingdom")
        self.assertFalse(any(trace.marker.size == 15 for trace in kingdom.data))
        self.assertFalse(any("kingdom" in trace.customdata for trace in kingdom.data))

    def test_1914_prophecy_integration(self):
        app = AppTest.from_string(
            "import streamlit as st\nst.session_state['prophecy_topic'] = '1914'\n"
            "from prophecy import prophecy_panel\nprophecy_panel()",
            default_timeout=60,
        ).run()
        self.assertFalse(list(app.exception), str(app.exception))
        self.assertEqual(app.selectbox(key="prophecy_1914_event").value, "premiere")
        for event_id in EVENTS:
            app.selectbox(key="prophecy_1914_event").select(event_id).run()
            self.assertFalse(list(app.exception), str(app.exception))
            self.assertEqual(app.selectbox(key="prophecy_1914_event").value, event_id)
        app.selectbox(key="prophecy_1914_event").select("kingdom").run()
        self.assertTrue(any("No geographic marker" in str(el.value) for el in app.caption))

if __name__ == "__main__":
    unittest.main()
