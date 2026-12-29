"""Compact, sourced evidence introduction for the Scripture atlas.

Descriptions are intentionally short; existing studies provide the deeper analysis.
"""
from functools import lru_cache
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REFS = (("Isaiah", 44, "27–28"), ("Isaiah", 45, "1–3"), ("Isaiah", 13, "17–19"))
CHRONICLE_URL = "https://artsandculture.google.com/asset/cuneiform-tablet-with-part-of-the-nabonidus-chronicle-556-530s-bc/yAFbP_U2bgFaUQ?hl=en"

@lru_cache(maxsize=1)
def catalog():
    return json.loads((ROOT / "atlas_evidence_locales.json").read_text(encoding="utf-8"))

def evidence_content(locale):
    return catalog().get(locale, catalog()["en"])

def open_evidence(state, target):
    """Route to existing detailed studies without changing the selected language."""
    if target == "scriptural":
        state["atlas_page"] = "Prophecy"
        state["prophecy_topic"] = "Babylon"
    elif target == "academic":
        state["atlas_page"] = "Archaeology"
        state["archaeology_photo_site"] = "babylon"
    else:
        raise ValueError("Unknown evidence route")

def evidence_panel():
    import streamlit as st
    from bible_message_timeline import reference_label, reference_url, translator
    from network_language import translate
    from testament_study import local_digits

    locale = st.query_params.get("lang", st.session_state.get("ns_network_language", "en"))
    row = evidence_content(locale)
    tr = translator(locale, translate)
    loc = lambda text: local_digits(text, locale)
    with st.container(key="atlas_evidence_compare"):
        biblical, references, academic = st.columns([1, .48, 1], gap="small")
        with biblical:
            if st.button(row["scriptural"], key="atlas_evidence_scriptural", width="stretch"):
                open_evidence(st.session_state, "scriptural")
                st.rerun()
            st.caption(loc(row["scriptural_summary"]))
        with references:
            for ref in REFS:
                st.caption(f"[{reference_label(ref, tr, locale)}]({reference_url(ref)})")
        with academic:
            if st.button(row["academic"], key="atlas_evidence_academic", width="stretch"):
                open_evidence(st.session_state, "academic")
                st.rerun()
            st.caption(loc(row["academic_summary"]))
            st.caption(f"[{row['chronicle']}]({CHRONICLE_URL})")
        st.caption(loc(row["dating_note"]))
        if locale not in catalog():
            st.caption("This evidence comparison is not yet translated into the selected language (English fallback).")
