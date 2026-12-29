"""Supplied visual research sources, attached to the corresponding book studies."""
from pathlib import Path
import json
import re

import streamlit as st
from network_language import translate as t
from network_language_names import LANGUAGE_NAMES, NATIVE_NAMES

ROOT = Path(__file__).parent
ASSETS = ROOT / "assets" / "study" / "originals"
BASE = "https://www.jw.org/en/library/bible/study-bible/books/"
CANON_IDS = {2, 3, 7, 17, 22, 23, 27, 81, 83, 84, 85, 87, 88, 90}
LANGUAGES = {"en": "English", "de": "German", "he": "Hebrew", "hi": "Hindi", "uz": "Uzbek"}


def catalog():
    return json.loads((ROOT / "source_visuals.json").read_text(encoding="utf-8"))


def reference_label(entry, translator=lambda value: value):
    return "; ".join(f"{translator(ref['book'])} {', '.join(map(str, ref['chapters']))}" for ref in entry["chapters"])


def source_language_label(code):
    locale = st.query_params.get("lang", st.session_state.get("ns_network_language", "en"))
    return LANGUAGE_NAMES.get(locale, LANGUAGE_NAMES["en"]).get(code, LANGUAGES[code])


def filter_sources(entries, *, book=None, ids=None, query="", translator=lambda value: value, language_label=lambda code: LANGUAGES[code]):
    terms = query.casefold().split()
    return [
        e for e in entries
        if (book is None or any(r["book"] == book for r in e["chapters"]))
        and (ids is None or e["id"] in ids)
        and all(term in " ".join((e["title"], e["note"], e["keywords"], reference_label(e),
                                  LANGUAGES[e["language"]], translator(e["title"]), translator(e["note"]),
                                  reference_label(e, translator), language_label(e["language"]),
                                  NATIVE_NAMES[e["language"]])).casefold() for term in terms)
    ]


def chapter_link(book, chapter):
    slug = re.sub(r"[^a-z0-9]+", "-", book.lower()).strip("-")
    return f"{BASE}{slug}/{chapter}/"


def visual_sources(key, *, book=None, ids=None):
    entries = filter_sources(catalog(), book=book, ids=ids)
    if not entries:
        return
    with st.expander(t("Original illustrated study sources"), expanded=False):
        st.caption(t("The supplied illustrations are study aids, not official publications or independent evidence. Read the contextual note and Scripture before relying on the graphic. Artwork retains its original language; the surrounding research can be translated where available."))
        query = st.text_input(t("Search this study's original charts"), key=f"{key}_original_query")
        available = filter_sources(entries, query=query, translator=t, language_label=source_language_label)
        if not available:
            st.info(t("No matching source charts. Try a different name, book or topic."))
            return
        by_id = {e["id"]: e for e in available}
        chosen = st.selectbox(t("Choose an illustrated topic"), list(by_id),
                              format_func=lambda i: f"{t(by_id[i]['title'])} · {source_language_label(by_id[i]['language'])}",
                              key=f"{key}_original_pick")
        entry = by_id[chosen]
        st.markdown(f"**{t(entry['title'])}**")
        st.write(t(entry["note"]))
        st.caption(reference_label(entry, t))
        st.caption(f"{t('Original artwork language')}: {source_language_label(entry['language'])}")
        for ref in entry["chapters"]:
            for chapter in ref["chapters"]:
                st.markdown(f"[{t(ref['book'])} {chapter}]({chapter_link(ref['book'], chapter)})")
        path = ASSETS / entry["asset"]
        if path.is_file():
            st.image(str(path), use_container_width=True)
            if entry.get("correction"):
                from bible_message_timeline import translator
                locale = st.query_params.get("lang", st.session_state.get("ns_network_language", "en"))
                st.caption(translator(locale, t)(entry["correction"]))
        else:
            st.warning(t("The original artwork is temporarily unavailable. The textual research and references remain accessible."))


def melchizedek_study(key):
    from reviewed_visual_studies import melchizedek_study as reviewed
    reviewed(key)
