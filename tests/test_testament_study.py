"""Tests for the scripture-first comparison without starting a Streamlit server."""
import ast
import re
import unittest
from pathlib import Path

from testament_study import ROWS, BOOK_PATHS, catalog, chart_html, local_digits, translate

ROOT = Path(__file__).resolve().parents[1]

class TestamentStudyTests(unittest.TestCase):
    def test_locale_inventory_and_truthful_coverage(self):
        src=ast.parse((ROOT/"network_language.py").read_text())
        locales=next(ast.literal_eval(n.value) for n in src.body if isinstance(n,ast.Assign)
                     and any(getattr(t,"id",None)=="LANGUAGES" for t in n.targets))
        data=catalog()
        self.assertEqual(set(data),set(locales))
        self.assertEqual(len(data),71)
        self.assertEqual({code for code, labels in data.items() if not labels},{"cnh","ctd","nv","rom"})
        for code, labels in data.items():
            if labels:
                self.assertEqual(set(labels),set(data["en"]),(code,set(data["en"])-set(labels)))
                self.assertTrue(all(v.strip() for v in labels.values()),code)

    def test_scriptures_are_separated(self):
        old_books={"Daniel","1 Chronicles","Ezekiel","Genesis"}
        new_books=set(BOOK_PATHS)-old_books
        for _, old, new in ROWS:
            self.assertTrue(all(book in old_books for book,_,_ in old))
            self.assertTrue(all(book in new_books for book,_,_ in new))
        html=chart_html("en")
        self.assertIn("Old Testament",html)
        self.assertIn("New Testament",html)
        self.assertIn("Hebrew Scriptures · 39",html)
        self.assertIn("Christian Greek Scriptures · 27",html)
        self.assertEqual(html.count("<a href="),18)
        self.assertIn("Jude 23–24",html)
        self.assertIn("/jude/1/",html)

    def test_serpent_and_michael_are_cross_referenced(self):
        from testament_study import IDENTITY_ROW, IDENTITY_NEW, IDENTITY_OLD
        html=chart_html("en", rows=(IDENTITY_ROW,))
        self.assertIn(IDENTITY_OLD,html)
        self.assertIn(IDENTITY_NEW,html)
        for link in ("/genesis/3/", "/daniel/12/", "/revelation/12/", "/jude/1/", "/1-thessalonians/4/"):
            self.assertIn(link,html)
        self.assertLess(html.index("testament-old"),html.index("testament-new"))
        self.assertIn("Michael with Jesus Christ",html)
        self.assertIn("the Devil and Satan",html)
        self.assertIn("Miguel",chart_html("es",rows=(IDENTITY_ROW,)))
        self.assertIn("Translation of new timeline text is incomplete",chart_html("nv",rows=(IDENTITY_ROW,)))

    def test_rtl_and_localized_reference_labels(self):
        for code in ("he","ar","fa","ur","ps"):
            html=chart_html(code)
            self.assertIn('dir="rtl"',html)
            self.assertIn(translate("Old Testament",code),html)
        html=chart_html("ja")
        self.assertIn("ダニエル 9:1–2",html)
        self.assertIn("テモテ第二 3:16",html)
        self.assertIn("1914",html)
        self.assertEqual(local_digits("1914", "ar"),"١٩١٤")
        self.assertIn('dir="ltr"',html)

    def test_default_is_collapsed_and_existing_study_is_reused(self):
        study=(ROOT/"testament_study.py").read_text()
        prophecy=(ROOT/"prophecy.py").read_text()
        self.assertIn('st.expander(tr("Explore Daniel’s prophecy"), expanded=False)',study)
        self.assertIn('world_power_panel(inside_expander=True)',study)
        self.assertIn('testament_panel()',prophecy)
        self.assertIn('photodrama_study()',prophecy)
        self.assertIn('exile_study()',prophecy)
        statue=(ROOT/"daniel_statue_component"/"index.html").read_text()
        self.assertIn('renderReflection(selected, motifs)',statue)
        self.assertIn('clip-path="url(#reflection-clip)"',statue)

if __name__ == "__main__":
    unittest.main()
