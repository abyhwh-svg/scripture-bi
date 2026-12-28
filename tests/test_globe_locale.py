import unittest
from pathlib import Path
from html.parser import HTMLParser
from globe_locale import catalog, labels_for, render_markup, resolve_locale, TOKENS

ROOT = Path(__file__).resolve().parents[1]
class Controls(HTMLParser):
    def __init__(self, markup):
        super().__init__()
        self.elements = {}
        self.text = {}
        self.current = None
        self.feed(markup)
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.current = attrs.get('id')
        if self.current:
            self.elements[self.current] = attrs
        if tag == 'html':
            self.elements['html'] = attrs
    def handle_data(self, text):
        if self.current:
            self.text[self.current] = self.text.get(self.current,'') + text
    def handle_endtag(self, tag):
        self.current = None

class GlobeLocaleTests(unittest.TestCase):
    def test_all_catalog_controls(self):
        source = (ROOT/'globe.html').read_text()
        self.assertEqual(len(catalog()), 67)
        for lang, labels in catalog().items():
            with self.subTest(lang=lang):
                self.assertEqual(set(labels),set(TOKENS.values()))
                self.assertTrue(all(isinstance(s,str) and s.strip() for s in labels.values()))
                rendered = render_markup(source,lang,labels)
                self.assertNotIn('__GLOBE_',rendered)
                dom = Controls(rendered)
                self.assertEqual(dom.elements['html']['lang'],lang)
                self.assertEqual(dom.elements['c']['aria-label'],labels[TOKENS['description']])
                for name in ('plus','minus'):
                    self.assertEqual(dom.elements[name]['aria-label'],labels[TOKENS[name]])
                    self.assertEqual(dom.elements[name]['title'],labels[TOKENS[name]])
                self.assertEqual(dom.text['reset'],labels[TOKENS['reset']])
                self.assertEqual(dom.text['mode'],labels[TOKENS['flat']])
                self.assertEqual(dom.text['spin'],labels[TOKENS['pause']])
                flat = Controls(render_markup(source,lang,labels,flat=True))
                self.assertEqual(flat.text['mode'],labels[TOKENS['globe']])
                self.assertEqual(flat.text['spin'],labels[TOKENS['rotate']])
    def test_taiwanese_rtl_and_fallback(self):
        self.assertEqual(labels_for('nan')['Flat map'],'平面的地圖')
        self.assertEqual(labels_for('nv'), labels_for('en'))
        self.assertEqual(resolve_locale(None,'nan',catalog()),'nan')
        self.assertEqual(resolve_locale('ar','zh',catalog()),'ar')
        self.assertEqual(resolve_locale('bogus',None,catalog()),'en')
        ar = Controls(render_markup((ROOT/'globe.html').read_text(),'ar',labels_for('ar')))
        self.assertEqual(ar.elements['controls']['dir'],'rtl')
        custom = labels_for('nan')
        custom['Flat map'] = '<script>"unsafe"</script>'
        html = render_markup((ROOT/'globe.html').read_text(),'nan',custom)
        self.assertIn('&lt;script&gt;',html)
        self.assertEqual(Controls(html).text['mode'],custom['Flat map'])

if __name__ == '__main__':
    unittest.main()
