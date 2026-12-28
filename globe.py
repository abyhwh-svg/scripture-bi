import base64, json
from pathlib import Path
import streamlit.components.v1 as components
import streamlit as st

from globe_locale import catalog, labels_for, render_markup, resolve_locale

# Retain the public module's existing label dictionary for compatibility.
_GLOBE_LABELS = catalog()

def globe(welcome=False, points=None, lat=32, lon=34, zoom=1, flat=False):
    from network_language import LANGUAGES
    root = Path(__file__).resolve().parent
    texture = base64.b64encode((root/'earth_texture.jpg').read_bytes()).decode()
    locale = resolve_locale(st.query_params.get('lang'),
                            st.session_state.get('ns_network_language'),
                            LANGUAGES)
    labels = labels_for(locale)
    config = json.dumps(dict(welcome=welcome, points=points or [], lat=lat, lon=lon, zoom=zoom,
                             flat=flat, labels=labels, locale=locale)).replace('<','\\u003c')
    template = (root/('welcome_globe.html' if welcome else 'globe.html')).read_text(encoding='utf8')
    html = render_markup(template, locale, labels, flat=flat).replace('__CONFIG__',config).replace('__TEXTURE__',texture)
    components.html(html,height=390 if welcome else 540,scrolling=False)
