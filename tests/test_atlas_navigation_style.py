import unittest
from pathlib import Path
from atlas_navigation_style import TEXT, NORMAL, HOVER, SELECTED, PRESSED, FOCUS, BORDER, NAV_CSS, contrast_ratio

ROOT = Path(__file__).resolve().parents[1]

class AtlasNavigationStyleTests(unittest.TestCase):
    def test_contrast_exceeds_wcag_aa_normal_text(self):
        for color in (NORMAL, HOVER, SELECTED, PRESSED):
            self.assertGreaterEqual(contrast_ratio(TEXT, color), 4.5)
        self.assertGreaterEqual(contrast_ratio(BORDER, NORMAL), 3)
        # The focus outline is offset onto the dark atlas surface, not the cream fill.
        for atlas_background in ("#0a1725", "#203c50"):
            self.assertGreaterEqual(contrast_ratio(FOCUS, atlas_background), 3)

    def test_cream_palette(self):
        # The default is light warm cream, not gray, and interaction darkens progressively.
        self.assertEqual(NORMAL, "#f2e6d0")
        self.assertEqual(TEXT, "#3f3d39")
        contrasts = [contrast_ratio(TEXT, c) for c in (NORMAL, HOVER, SELECTED, PRESSED)]
        self.assertEqual(contrasts, sorted(contrasts, reverse=True))

    def test_scoped_state_and_keyboard_focus(self):
        self.assertIn('.st-key-atlas_top_nav', NAV_CSS)
        for state in (':hover', ':active', ':focus-visible', 'prefers-reduced-motion'):
            self.assertIn(state, NAV_CSS)
        app = (ROOT / 'app.py').read_text()
        self.assertIn('with st.container(key="atlas_top_nav"):', app)
        self.assertIn('type="secondary" if page == target else "primary"', app)
        self.assertIn('st.session_state.atlas_page = target', app)
        self.assertIn('st.markdown(NAV_CSS, unsafe_allow_html=True)', app)

if __name__ == '__main__':
    unittest.main()
