"""Medical history is linked, translatable, sourced and preserves supplied artwork."""
from pathlib import Path
import unittest
from health_study import (
    DPA_HISTORY, HLC_HISTORY, HISTORY_ART, HEALTH_LOCALES,
    committee_growth_html, personal_choice_html, dpa_artwork, hlc_artwork,
)

ROOT = Path(__file__).resolve().parents[1]

class MedicalHistoryTests(unittest.TestCase):
    def test_choice_banner_and_page_order(self):
        html = personal_choice_html()
        self.assertIn("before or after baptism", html)
        self.assertIn("voluntary personal decision", html)
        self.assertIn("not a legal form", html)
        self.assertNotIn("animation:", html)
        for anchor in ["dpa-history", "hlc-history"]:
            self.assertIn(f'href="#{anchor}"', html)
            self.assertIn(f'anchor="{anchor}"', (ROOT / "health_study.py").read_text())
        page = (ROOT / "health_study.py").read_text().split("def health_panel():", 1)[1]
        self.assertLess(page.index("personal_choice_html(locale)"), page.index("render_hygiene_studio(locale)"))
        self.assertLess(page.index("render_visual_studio(locale)"), page.index("render_medical_history(locale)"))
        self.assertIn('dir="rtl"', personal_choice_html("ar"))
        self.assertIn("decisión personal voluntaria", personal_choice_html("es"))

    def test_sources_and_counts(self):
        for seq in [DPA_HISTORY, HLC_HISTORY]:
            for date, description, url in seq:
                self.assertTrue(date and description and url.startswith("https://"))
                self.assertIn(date, HEALTH_LOCALES["es"])
                self.assertIn(description, HEALTH_LOCALES["es"])
        self.assertEqual([x[0] for x in DPA_HISTORY], ["December 1994", "February 1997", "December 2004", "Today"])
        self.assertEqual([x[0] for x in HLC_HISTORY], ["1988", "1990", "1992", "1993", "1996", "Today"])
        growth = committee_growth_html()
        for n in ("811", "854", "2,000+", "lower bound"):
            self.assertIn(n, growth)
        self.assertIn("2.000+", committee_growth_html("es"))
        self.assertIn("2.000+", committee_growth_html("pt"))
        self.assertIn("2.000+", committee_growth_html("de"))
        self.assertIn("2.000+", committee_growth_html("it"))
        self.assertIn("2 000+", committee_growth_html("ru"))
        self.assertIn("2,000+", committee_growth_html("ja"))
        self.assertIn("2,000+", committee_growth_html("ko"))
        self.assertIn("2,000+", committee_growth_html("zh"))
        self.assertIn("自愿的个人决定", personal_choice_html("zh"))
        self.assertIn("자발적인 개인의 결정", personal_choice_html("ko"))
        self.assertIn("自発的な個人の決定", personal_choice_html("ja"))
        self.assertIn("добровольное личное решение", personal_choice_html("ru"))
        self.assertIn("decisione personale volontaria", personal_choice_html("it"))
        self.assertIn("freiwillige persönliche Entscheidung", personal_choice_html("de"))
        self.assertIn("2 000+", committee_growth_html("fr"))
        self.assertIn("décision personnelle et volontaire", personal_choice_html("fr"))
        self.assertIn("decisão pessoal voluntária", personal_choice_html("pt"))

    def test_original_art_language(self):
        for locale, name, title in (
            ("en", "dpa-history-en.webp", "English"),
            ("es", "dpa-history-es.webp", "español"),
            ("pt", "dpa-history-pt.webp", "português"),
            ("fr", "dpa-history-fr.webp", "français"),
            ("it", "dpa-history-it.webp", "italiano"),
            ("ru", "dpa-history-ru.webp", "русский"),
            ("de", "dpa-history-en.webp", "Englisch"),
            ("ja", "dpa-history-en.webp", "英語"),
            ("ko", "dpa-history-ko.webp", "한국어"),
            ("zh", "dpa-history-en.webp", "英语"),
            ("zh-Hant", "dpa-history-en.webp", "English"),
        ):
            path, caption = dpa_artwork(locale)
            self.assertEqual(path.name, name)
            self.assertIn(title, caption)
            self.assertTrue(path.is_file())

    def test_global_art_language(self):
        for locale, name, title in (
            ("en", "hlc-global-history-en.webp", "English"),
            ("ko", "hlc-global-history-en.webp", "영어"),
            ("zh", "hlc-global-history-zh.webp", "简体中文"),
            ("zh-Hant", "hlc-global-history-en.webp", "English"),
        ):
            path, caption = hlc_artwork(locale)
            self.assertEqual(path.name, name)
            self.assertIn(title, caption)
            self.assertTrue(path.is_file())

    def test_original_art(self):
        for name in ["dpa-history-en.webp", "dpa-history-es.webp", "dpa-history-pt.webp", "dpa-history-fr.webp", "dpa-history-it.webp", "dpa-history-ru.webp", "dpa-history-ko.webp", "hlc-global-history-en.webp", "hlc-global-history-zh.webp"]:
            path = HISTORY_ART / name
            self.assertTrue(path.is_file(), name)
            self.assertEqual(path.read_bytes()[8:12], b"WEBP")

if __name__ == "__main__":
    unittest.main()
