"""Original animation study; content accuracy and interaction contracts."""
import unittest
from pathlib import Path
from html.parser import HTMLParser
from health_study import visual_studio_content

ROOT=Path(__file__).resolve().parents[1]
HTML=(ROOT/"health_visuals_component"/"index.html").read_text()

class LabelParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.keys=set()
    def handle_starttag(self,tag,attrs):
        self.keys.update(v for k,v in attrs if k=="data-t")

class VisualHealthStudyTests(unittest.TestCase):
    def test_components_and_fractions(self):
        content=visual_studio_content()
        self.assertEqual({x["id"] for x in content["components"]},{"plasma","white","platelets","red"})
        self.assertTrue(all(x["fractions"] and x["description"] for x in content["components"]))
        self.assertIn("Albumin", [x["title"] for x in content["components"][0]["fractions"]])
        self.assertIn("individual conscience",content["labels"]["choiceStatus"])
        self.assertIn("May be accepted",content["labels"]["sampleCheck"])
        self.assertIn("individual conscience",content["labels"]["salvageCheck"])
        self.assertIn("surgical site",content["labels"]["salvageCaption"])
        self.assertIn("not a vein-to-vein",content["labels"]["salvageCaption"])
    def test_scriptural_and_medical_boundaries(self):
        content=visual_studio_content();labels=content["labels"]
        self.assertIn("Peter, not Paul",labels["visionText"])
        self.assertIn("not his views about modern blood transfusion",labels["corneliusNote"])
        self.assertIn("Never inject beverage alcohol",labels["routeCaution"])
        self.assertIn("not a claim that a transfusion",labels["routeCaution"])
        self.assertIn("Do not delay emergency care",labels["careCaution"])
        self.assertIn("myoglobin",labels["foodText"])
        self.assertIn("hemolymph",labels["insectText"])
        self.assertTrue(any(x["ref"].startswith("Acts 15") for x in content["new"]))
        self.assertTrue(any("Colossians 4:14" in x["ref"] for x in content["new"]))
        for item in [*content["old"],*content["new"],*content["sources"]]:
            self.assertTrue(item["url"].startswith("https://"))
    def test_component_integration_and_localizable_labels(self):
        content=visual_studio_content();parser=LabelParser();parser.feed(HTML)
        self.assertFalse(parser.keys - content["labels"].keys())
        for fragment in ("streamlit:componentReady","streamlit:setFrameHeight","prefers-reduced-motion","route-toggle","vision-toggle","selectPart","addEventListener('toggle'","aria-pressed"):
            self.assertIn(fragment,HTML)
        source=(ROOT/"health_study.py").read_text()
        self.assertIn("render_visual_studio(locale)",source)
        self.assertIn("studio(content=visual_studio_content(locale)",source)
        self.assertIn("health_visuals_component/content.json",(ROOT/"app.py").read_text())

if __name__=="__main__":
    unittest.main()
