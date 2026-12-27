"""Bundled scope-specific locale data, with existing network translation fallback."""
import json
from functools import lru_cache
from pathlib import Path
import streamlit as st
from network_language import translate as network_translate

ROOT = Path(__file__).parent

@lru_cache(maxsize=1)
def catalogs():
    return json.loads((ROOT / "geopolitical_translations.json").read_text(encoding="utf-8"))

@lru_cache(maxsize=1)
def country_names():
    return json.loads((ROOT / "geopolitical_country_names.json").read_text(encoding="utf-8"))

def locale():
    return st.query_params.get("lang", st.session_state.get("ns_network_language", "en"))

def tr(text, lang=None):
    if not isinstance(text,str):
        return text
    lang=locale() if lang is None else lang
    if lang=="en":
        return text
    return catalogs().get(lang,{}).get(text) or country_names().get(lang,{}).get(text) or network_translate(text)

def formatter():
    """Capture the active locale for callbacks that execute outside the script context."""
    lang = locale()
    return lambda text: tr(text, lang)

def locale_caption():
    if locale()=="en":
        return
    keys=catalogs()["es"]
    lang=locale()
    covered=sum(1 for key in keys if key in catalogs().get(lang,{}) or key in country_names().get(lang,{}) or tr(key)!=key)
    st.caption(f"{tr('Registered section strings translated')}: {covered}/{len(keys)}")
    st.caption(tr("Untranslated section text remains in English. Country codes, dates and source links are preserved."))
