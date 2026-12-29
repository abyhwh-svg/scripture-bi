"""Regression checks for Update 159: home navigation and atlas reading order."""
import ast
from pathlib import Path
import types
import unittest

ROOT = Path(__file__).resolve().parents[1]
SOURCE = (ROOT / "app.py").read_text(encoding="utf-8")
TREE = ast.parse(SOURCE)


class AtlasHomeLayoutTests(unittest.TestCase):
    def test_home_returns_to_atlas_and_preserves_language(self):
        home = next(
            node for node in TREE.body
            if isinstance(node, ast.If) and 'key="atlas_home"' in ast.get_source_segment(SOURCE, node.test)
        )
        state = types.SimpleNamespace(atlas_open=True, atlas_page="Human Start", entrance_generation=7)
        params = {"lang": "he", "archaeology": "babylon"}
        calls = []
        st = types.SimpleNamespace(
            button=lambda *args, **kwargs: True,
            session_state=state,
            query_params=params,
            rerun=lambda: calls.append("rerun"),
        )
        exec(compile(ast.Module(body=[home], type_ignores=[]), "home", "exec"), {"st": st, "t": lambda s: s})
        self.assertTrue(state.atlas_open)
        self.assertEqual(state.atlas_page, "Atlas")
        self.assertEqual(state.entrance_generation, 7)
        self.assertEqual(params, {"lang": "he"})
        self.assertEqual(calls, ["rerun"])

    def test_atlas_and_narrative_slots_follow_five_tabs(self):
        nav = SOURCE.index('with st.container(key="atlas_top_nav"):')
        globe = SOURCE.index('with st.container(key="atlas_testament_globe"):')
        timeline = SOURCE.index('message_timeline_slot = st.container(key="atlas_message_timeline")')
        controls = SOURCE.index('advanced = st.expander(t("Map and historical layer controls"))')
        self.assertLess(nav, globe)
        self.assertLess(globe, timeline)
        self.assertLess(timeline, controls)
        self.assertIn('filters, map_panel, insights = st.columns([1.15, 3.2, 1.15]', SOURCE)
        self.assertIn('[(filters,"Hebrew Scriptures","Old Testament"),(insights,"Greek Scriptures","New Testament")]', SOURCE)
        self.assertLess(SOURCE.index('with map_panel:'), SOURCE.index('with message_timeline_slot:'))
        self.assertIn('with message_timeline_slot:\n    timeline_panel()', SOURCE)
        self.assertEqual(SOURCE.count('    timeline_panel()'), 1)
        self.assertLess(SOURCE.index('with message_timeline_slot:'), SOURCE.index('with st.expander(t("More research workspaces")):'))

    def test_first_arrival_and_mobile_layout_preserved(self):
        self.assertIn('if not st.session_state.atlas_open:', SOURCE)
        self.assertIn('entrance(config={"lon":34}', SOURCE)
        self.assertIn('@media (max-width:700px)', SOURCE)
        self.assertIn('.st-key-atlas_top_nav [data-testid="stHorizontalBlock"]', SOURCE)
        self.assertIn('calc(50% - .5rem)', SOURCE)
        self.assertIn('key="mobile_chronology"', SOURCE)

if __name__ == "__main__":
    unittest.main()
