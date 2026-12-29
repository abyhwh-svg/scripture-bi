"""Cinematic health scenes and ancient hygiene education."""
import unittest
from pathlib import Path
from health_study import hygiene_studio_content, visual_studio_content, study_html

ROOT=Path(__file__).resolve().parents[1]

class HealthHygieneTests(unittest.TestCase):
    def test_seven_educational_topics_and_evidence(self):
        en=hygiene_studio_content()
        self.assertEqual([x["id"] for x in en["cards"]],["skin","cloth","house","wash","sanitation","food"])
        self.assertEqual(en["material"]["id"],"fibers")
        for card in [*en["cards"],en["material"]]:
            for key in ("title","ref","date","record","relevance","boundary"):
                self.assertTrue(card[key],(card["id"],key))
            self.assertTrue((ROOT/"health_hygiene_component"/card["image"]).is_file())
            self.assertGreaterEqual(len(card["links"]),2)
            self.assertTrue(all(l["url"].startswith("https://") for l in card["links"]))
        self.assertIn("1512 BCE",en["labels"]["chronology"])
        self.assertIn("not independently established",en["labels"]["chronology"])
        self.assertIn("not a reliable diagnosis",en["cards"][0]["boundary"])
        self.assertIn("does not spread through ordinary casual contact",en["cards"][0]["relevance"])
        self.assertIn("does not establish that all ancient Israel was humid",en["cards"][2]["boundary"])
        self.assertIn("not inherently diseases",en["cards"][3]["boundary"])
        self.assertIn("Neither passage states",en["material"]["boundary"])

    def test_cinematic_images_and_accessible_clicks(self):
        visual=(ROOT/"health_visuals_component"/"index.html").read_text()
        for name in ["hospital-blood","hospital-alcohol","peter-vision","john-locusts","cell-salvage","diagnostic-sample"]:
            self.assertTrue((ROOT/"health_visuals_component"/"art"/(name+".webp")).is_file())
            self.assertIn("art/"+name+".webp",visual)
        self.assertIn('data-scene="alcohol"',visual)
        self.assertIn("transition:opacity 1.65s",visual)
        self.assertIn('class="vision-equals">=',visual)
        self.assertIn('data-part="plasma"',visual)
        self.assertIn('data-part="white"',visual)
        self.assertIn('data-part="red"',visual)
        self.assertIn("selectPart",visual)
        self.assertIn("not a dietary instruction",visual_studio_content()["labels"]["visionTitle"])
        self.assertIn("never inject beverage alcohol",visual_studio_content()["labels"]["symbolicOnly"])
        hygiene=(ROOT/"health_hygiene_component"/"index.html").read_text()
        self.assertIn("el('details')",hygiene)
        self.assertIn("el('summary')",hygiene)
        self.assertIn("addEventListener('toggle',fit)",hygiene)

    def test_placement_and_localized_evidence_links(self):
        page=(ROOT/"health_study.py").read_text().split("def health_panel():",1)[1]
        self.assertLess(page.index("render_hygiene_studio(locale)"),page.index("The sacredness of life and blood"))
        self.assertLess(page.index("The sacredness of life and blood"),page.index("render_visual_studio(locale)"))
        self.assertNotIn("health-category health-declined",study_html(include_categories=False))
        self.assertNotIn('aria-label="Scriptures on blood"',study_html(include_scriptures=False))
        en,es=hygiene_studio_content(),hygiene_studio_content("es")
        self.assertEqual(es["locale"],"es")
        self.assertEqual([x["image"] for x in en["cards"]],[x["image"] for x in es["cards"]])
        self.assertEqual([x["links"][0]["url"] for x in en["cards"]],[x["links"][0]["url"] for x in es["cards"]])
        self.assertIn("Levítico",es["cards"][0]["ref"])
        self.assertIn("no es un diagnóstico fiable",es["cards"][0]["boundary"])

if __name__=="__main__":
    unittest.main()
