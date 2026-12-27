"""Bundled scope-specific locale data, with existing network translation fallback."""
import json
from functools import lru_cache
from pathlib import Path
import streamlit as st
from network_language import translate as network_translate

ROOT = Path(__file__).parent
# These draft language packs have especially limited independent terminology review.
# English reference glosses make ambiguous controls distinguishable; never count
# a bilingual keyword/gloss as a fully translated section string.
DRAFT_LOCALES = frozenset({"cnh", "ctd", "nv", "nan", "rom"})
DRAFT_NOTICES = {
    "cnh": "Holhlet hmasabik — draft translation; fluent review needed.",
    "ctd": "Kampau letna masapen — draft translation; fluent review needed.",
    "nv": "Diné bizaad / English — draft terminology and bilingual labels; fluent review needed.",
    "nan": "翻譯初稿，猶需要審查。— Draft translation; fluent review needed.",
    "rom": "Anglutno boldipen — draft translation; dialect and fluent review needed.",
}
CORE_KEYS = (
    "King of the north and king of the south", "🔵 King of the north",
    "🔴 King of the south", "🌐 Allies", "🌍 All governments",
    "Explore a region", "All countries", "Africa", "South America",
    "Choose a highlighted country", "Political relationships", "UN voting patterns",
    "Diplomatic voting evidence", "Map evidence", "Yes", "No", "Abstained",
    "Did not vote", "Voting records and methodology", "Resolution",
)
# Actual English glosses included in a bilingual draft are not full translations.
# This excludes full labels that genuinely share the same spelling between languages.
GLOSS_KEYS = {
    "nv": frozenset({
        "🌐 Allies", "Explore a region", "Choose a highlighted country",
        "Political relationships", "Diplomatic voting evidence", "Map evidence",
        "Abstained", "Did not vote", "Voting records and methodology", "Resolution",
        "Country-by-country map key", "Selected country: ", "Daniel 11 timeline period",
        "Pause timeline", "Play timeline", "View all historical milestones",
        "Registered section strings translated",
    }),
    "rom": frozenset({"Abstained", "Did not vote"}),
}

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
    lang=locale()
    if lang=="en":
        return
    keys=catalogs()["es"]
    glosses=GLOSS_KEYS.get(lang, frozenset())
    direct=catalogs().get(lang,{})
    names=country_names().get(lang,{})
    # Include documented country names and inherited translations in the count,
    # but do not report partial bilingual keyword labels as fully translated.
    covered=sum(1 for key in keys if key not in glosses and
                (key in direct or key in names or tr(key)!=key))
    st.caption(f"{tr('Registered section strings translated')}: {covered}/{len(keys)}")
    if lang in DRAFT_LOCALES:
        st.caption(DRAFT_NOTICES[lang])
    if glosses:
        st.caption(f"English reference glosses: {len(glosses)}")
    st.caption(tr("Untranslated section text remains in English. Country codes, dates and source links are preserved."))
