"""Regression checks for the Human Start educational interaction."""
import ast
import base64
import csv
import importlib.util
from pathlib import Path
import unittest

from human_start_study import (study, locale_catalog, translation_complete, sprite_url,
    translated_references, role_chart, comparison_payload)
ROOT = Path(__file__).resolve().parents[1]

class HumanStartTests(unittest.TestCase):
    def test_spirit_roles_without_invented_command_chain(self):
        d=study()
        self.assertEqual([r["id"] for r in d["roles"]],["creator","son","seraph","cherub","angel"])
        self.assertIn("not an angel",d["rankNote"])
        self.assertIn("does not",d["rankNote"])
        self.assertIn("interpretation",d["roles"][1]["subtitle"])
        self.assertIn("High-ranking",d["roles"][2]["subtitle"])
        self.assertIn("High-ranking",d["roles"][3]["subtitle"])
        chart=role_chart(lambda text:text,"en")
        self.assertIn('class="pair"',chart)
        self.assertIn("Jehovah",chart)
        self.assertIn("Seraphs",chart)
        self.assertIn("Cherubs",chart)
        self.assertIn("Angels and messengers",chart)
        self.assertIn('rel="noopener noreferrer"',chart)

    def test_rebellion_and_last_adam_not_literal_spirit_substitution(self):
        d=study()
        self.assertEqual([p["id"] for p in d["paths"]],["red","teal"])
        self.assertTrue(all(len(p["stages"])==2 for p in d["paths"]))
        self.assertIn("not a claim",d["comparisonNote"])
        self.assertIn("perfect human life",d["paths"][1]["stages"][1]["description"])
        self.assertIn("does not say",d["ransomIntro"])
        self.assertIn("reconciliation",d["reconcile"])
        self.assertEqual([s["id"] for s in d["authority"]],["raised","reign","death","return"])
        self.assertIn("his God and Father",d["authority"][-1]["description"])

    def test_references_and_image(self):
        d=study()
        with (ROOT/"bible_books_combined.csv").open(encoding="utf-8-sig") as f:
            names={r["Book Name"] for r in csv.DictReader(f)}
        records=d["roles"]+d["ransom"]+d["authority"]+[s for p in d["paths"] for s in p["stages"]]
        references=d["intro_refs"]+[ref for record in records for ref in record["refs"]]
        for ref in references:
            self.assertIn(ref[0],names)
            parsed=translated_references([ref],lambda text:text,"en")[0]
            self.assertTrue(parsed["url"].startswith("https://www.jw.org/en/library/bible/study-bible/books/"))
            self.assertTrue(parsed["url"].endswith(f"/{ref[1]}/"))
        self.assertIn(["1 Corinthians",15,"24, 27–28"],references)
        self.assertIn(["2 Corinthians",5,"18–20"],references)
        uri=sprite_url()
        self.assertTrue(uri.startswith("data:image/webp;base64,"))
        raw=base64.b64decode(uri.split(",",1)[1],validate=True)
        self.assertEqual(raw[:4],b"RIFF")
        self.assertEqual(raw[8:12],b"WEBP")
        self.assertGreater(len(raw),100000)
        self.assertLess(len(raw),300000)

    def test_locale_inventory_and_payload(self):
        tree=ast.parse((ROOT/"network_language.py").read_text(encoding="utf-8"))
        languages=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign)
            and any(getattr(t,"id",None)=="LANGUAGES" for t in n.targets))
        data=locale_catalog()
        self.assertEqual(set(data),set(languages))
        self.assertEqual(sum(translation_complete(l) for l in languages),15)
        coverage=[l for l in languages if study()["title"] in data[l]]
        self.assertEqual(len(coverage),14)
        for code in coverage:
            self.assertTrue(translation_complete(code))
            self.assertEqual(set(data[code]),set(data['es']))
            self.assertTrue(all(data[code].values()))
        labels=data["he"]
        payload=comparison_payload(lambda text:labels.get(text,text),"he")
        self.assertEqual(payload["locale"],"he")
        self.assertEqual(payload["paths"][0]["stages"][1]["title"],"הנחש מטעה את חוה")
        self.assertIn("קורינתים",payload["paths"][1]["stages"][1]["refs"][2]["label"])
        self.assertIn('dir="rtl"',role_chart(lambda text:labels.get(text,text),"he"))
        for code in ("ru","el"):
            labels=data[code]
            payload=comparison_payload(lambda text: labels.get(text,text),code)
            for path in payload["paths"]:
                for stage in path["stages"]:
                    self.assertTrue(stage["description"])
                    self.assertNotIn(stage["description"],data["es"])
            self.assertNotEqual(labels[study()["authority"][-1]["description"]],
                                study()["authority"][-1]["description"])
        self.assertFalse(translation_complete("nv"))

    def test_component_and_app_integration(self):
        component=(ROOT/"human_start_component"/"index.html").read_text(encoding="utf-8")
        self.assertIn("aria-pressed",component)
        self.assertIn('btn.addEventListener("click"',component)
        self.assertIn('selected[path.id]',component)
        self.assertIn("prefers-reduced-motion",component)
        self.assertIn("background-size:200% 200%",component)
        app=(ROOT/"app.py").read_text(encoding="utf-8")
        self.assertIn("human_start_panel()",app)
        fragment=app[app.index('elif workspace == "Human Start":'):]
        self.assertLess(fragment.index("human_start_panel()"),fragment.index('book_study(books, key="study_book", default="Genesis")'))
        self.assertIn("timeline_panel()",app)

    @unittest.skipUnless(importlib.util.find_spec("streamlit"),"Streamlit not installed")
    def test_streamlit_authority_selection(self):
        from streamlit.testing.v1 import AppTest
        app=AppTest.from_string("from human_start_study import human_start_panel\nhuman_start_panel()",default_timeout=90)
        app.run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertEqual(app.session_state["human_start_authority_selected"],"raised")
        app.button(key="human_start_authority_return").click().run()
        self.assertFalse(list(app.exception),str(app.exception))
        self.assertEqual(app.session_state["human_start_authority_selected"],"return")
        self.assertTrue(any("Christ hands the Kingdom to his God and Father" in t.value for t in app.markdown))

if __name__=="__main__":
    unittest.main()
