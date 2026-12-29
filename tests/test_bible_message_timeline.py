"""Update 120 regression tests for the atlas narrative timeline."""
import ast
import csv
import importlib.util
from pathlib import Path
import unittest

from bible_message_timeline import (milestones, locale_catalog, translation_complete,
    reference_label, reference_url, open_route, apply_selection, ROUTE_PAGES, SECTIONS, PROPHECY_TOPICS)
ROOT=Path(__file__).resolve().parents[1]

class BibleMessageTests(unittest.TestCase):
    def test_narrative_order_and_testaments(self):
        rows=milestones()
        self.assertEqual(len(rows),16)
        self.assertEqual(len({m["id"] for m in rows}),len(rows))
        ids=[m["id"] for m in rows]
        self.assertEqual(ids[0],"spirit")
        self.assertEqual(ids[-1],"restoration")
        self.assertLess(ids.index("creation"),ids.index("ransom"))
        self.assertLess(ids.index("greece"),ids.index("messiah"))
        self.assertLess(ids.index("apostasy"),ids.index("kingdom"))
        for m in rows:
            self.assertIn(m["section"],SECTIONS)
            self.assertTrue(m["description"])
            self.assertIn(m["primary"][0],ROUTE_PAGES)
        self.assertIn("607 BCE",next(m["description"] for m in rows if m["id"]=="exile"))
        self.assertIn("587/586 BCE",next(m["description"] for m in rows if m["id"]=="exile"))
        self.assertEqual(next(m["kind"] for m in rows if m["id"]=="kingdom"),"Jehovah’s Witness interpretation")

    def test_each_event_has_a_distinct_local_image_and_canonical_references(self):
        with (ROOT/"bible_books_combined.csv").open(encoding="utf-8-sig") as f:
            names={r["Book Name"] for r in csv.DictReader(f)}
        self.assertEqual(len({m["asset"] for m in milestones()}),len(milestones()))
        for m in milestones():
            self.assertTrue((ROOT/m["asset"]).is_file(),m["asset"])
            self.assertGreaterEqual(len(m["refs"]),2)
            for ref in m["refs"]:
                self.assertIn(ref[0],names)
                self.assertTrue(reference_url(ref).startswith("https://www.jw.org/en/library/bible/study-bible/books/"))
                self.assertTrue(reference_url(ref).endswith(f"/{ref[1]}/"))
            for route in (m["primary"],m.get("secondary")):
                if route and route[0]=="Book study":
                    self.assertIn(route[1],names)
                if route and route[0]=="Prophecy":
                    self.assertIn(route[1],PROPHECY_TOPICS)
        self.assertEqual(reference_url(["1 Corinthians",15,"24–28"]),
            "https://www.jw.org/en/library/bible/study-bible/books/1-corinthians/15/")

    def test_promise_uses_jacob_nucleus_and_preserves_judah(self):
        import json
        promise=next(m for m in milestones() if m["id"]=="promise")
        self.assertTrue(promise["asset"].endswith("36-jacob-s-final-words-to-his-sons.webp"))
        self.assertTrue(promise["supporting_asset"].endswith("50-judah-family-and-leadership.webp"))
        self.assertTrue((ROOT/promise["asset"]).is_file())
        self.assertTrue((ROOT/promise["supporting_asset"]).is_file())
        source=next(e for e in json.loads((ROOT/"source_visuals.json").read_text()) if e["id"]==36)
        self.assertEqual(promise["asset_note"],source["correction"])
        self.assertIn(["Genesis",49,"1–28"],promise["refs"])
        for code, labels in locale_catalog().items():
            if labels:
                for key in ("asset_title","supporting_title","asset_note"):
                    self.assertTrue(labels[promise[key]],code)

    def test_locale_inventory_and_draft_coverage(self):
        tree=ast.parse((ROOT/"network_language.py").read_text())
        expected=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign)
            and any(getattr(t,"id",None)=="LANGUAGES" for t in n.targets))
        self.assertEqual(set(locale_catalog()),set(expected))
        self.assertEqual(sum(translation_complete(l) for l in expected),15)
        for code in ("es","pt","ar","he","ja","zh","zh-Hant","de","fr","hi","hy","uz","ru","el"):
            labels=locale_catalog()[code]
            self.assertTrue(translation_complete(code))
            self.assertEqual(set(labels),set(locale_catalog()['es']))
            self.assertTrue(all(labels.values()))
            for m in milestones():
                self.assertTrue(labels[m["title"]])
                self.assertTrue(labels[m["period"]])
                for ref in m["refs"]:
                    self.assertIn(ref[0],labels)
        from bible_message_timeline import translator
        for code in ("ru","el"):
            tr=translator(code)
            for label in ("Two Testaments — One Unified Message","Hebrew Scriptures",
                          "Christian Greek Scriptures","Explore the timeline","Previous","Next"):
                self.assertNotEqual(tr(label),label)
        self.assertFalse(translation_complete("nv"))
        self.assertIn("١٥",reference_label(["1 Corinthians",15,"24–28"],locale="ar"))

    def test_route_and_selection_preserve_state(self):
        state={"ns_network_language":"he","bible_message_selected":"spirit",
               "timeline_book_study":"Genesis"}
        self.assertTrue(apply_selection(state,{"id":"ransom","event":1}))
        self.assertFalse(apply_selection(state,{"id":"unknown","event":2}))
        self.assertFalse(apply_selection(state,{"id":"creation","event":1}))
        open_route(state,["Book study","1 Corinthians"])
        self.assertEqual(state["atlas_page"],"Book study")
        self.assertEqual(state["timeline_target_book"],"1 Corinthians")
        self.assertNotIn("timeline_book_study",state)
        open_route(state,["Prophecy","Alexander"])
        self.assertEqual(state["prophecy_topic"],"Alexander")
        open_route(state,["Comparative canon","Jewish"])
        self.assertEqual(state["additional_department"],"Jewish")
        self.assertEqual(state["bible_message_selected"],"ransom")
        self.assertEqual(state["ns_network_language"],"he")

    def test_component_and_existing_chronology_preserved(self):
        app=(ROOT/"app.py").read_text()
        component=(ROOT/"bible_message_component"/"index.html").read_text()
        self.assertIn("timeline_panel()",app)
        self.assertLess(app.index("timeline_panel()"),app.index('st.subheader(t("Entire Bible — horizontal chronology"))'))
        self.assertIn('key="desktop_chronology"',app)
        self.assertIn('key="mobile_chronology"',app)
        self.assertIn('scroller.addEventListener("scroll"',component)
        self.assertIn('streamlit:setComponentValue',component)
        self.assertIn('aria-current',component)
        self.assertIn('aria-valuetext',component)

    @unittest.skipUnless(importlib.util.find_spec("streamlit"),"Streamlit not installed")
    def test_streamlit_fallback_selection_and_shortcut(self):
        from streamlit.testing.v1 import AppTest
        app=AppTest.from_string("from bible_message_timeline import timeline_panel\ntimeline_panel()", default_timeout=90)
        app.run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertEqual(app.session_state["bible_message_selected"],"spirit")
        app.selectbox(key="bible_message_fallback_spirit").select("greece").run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertEqual(app.session_state["bible_message_selected"],"greece")
        app.button(key="bible_message_open_0_greece").click().run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertEqual(app.session_state["atlas_page"],"Prophecy")
        self.assertEqual(app.session_state["prophecy_topic"],"Alexander")
        self.assertEqual(app.session_state["bible_message_selected"],"greece")

if __name__=="__main__":
    unittest.main()
