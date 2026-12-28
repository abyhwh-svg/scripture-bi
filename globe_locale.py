"""Locale-aware, escaped initial rendering of the embedded atlas globe."""
import json
from html import escape
from pathlib import Path
from functools import lru_cache
from re import sub

ROOT = Path(__file__).resolve().parent
TOKENS = {
    'description': 'Interactive atlas globe. Drag or use the arrow keys to rotate.',
    'globe': 'Globe view',
    'flat': 'Flat map',
    'plus': 'Zoom in',
    'minus': 'Zoom out',
    'reset': 'Reset globe',
    'pause': 'Pause rotation',
    'rotate': 'Rotate globe',
}
RTL = {'ar','he','fa','ur','ps'}

@lru_cache(maxsize=1)
def catalog():
    return json.loads((ROOT / 'globe_ui_labels.json').read_text(encoding='utf8'))

def labels_for(locale):
    return dict(catalog().get(locale, catalog()['en']))

def resolve_locale(query_locale, remembered_locale, supported):
    if query_locale in supported:
        return query_locale
    if remembered_locale in supported:
        return remembered_locale
    return 'en'

def render_markup(template, locale, labels, flat=False):
    """Populate visible and assistive labels before JS executes.

    JavaScript still switches between translated action labels as mode and spin
    change. All inserted text is HTML-escaped independently of JSON encoding.
    """
    from re import fullmatch
    safe_locale = locale if isinstance(locale,str) and fullmatch(r'[A-Za-z]{2,3}(?:-[A-Za-z]{2,4})?',locale) else 'en'
    values = {token: labels[english] for token,english in TOKENS.items()}
    values.update(locale=safe_locale, direction='rtl' if safe_locale in RTL else 'ltr',
                  mode=values['globe'] if flat else values['flat'],
                  initial_spin=values['rotate'] if flat else values['pause'])
    return sub(r'__GLOBE_([a-z_]+)__',lambda m:escape(values[m.group(1)],quote=True),template)
