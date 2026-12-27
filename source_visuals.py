"""Supplied visual research sources, attached to the corresponding book studies."""
from pathlib import Path
import json
import re

import streamlit as st
from network_language import translate as t

ROOT = Path(__file__).parent
ASSETS = ROOT / "assets" / "study" / "originals"
BASE = "https://www.jw.org/en/library/bible/study-bible/books/"
CANON_IDS = {2, 3, 7, 17, 22, 23, 27, 81, 83, 84, 85, 87, 88, 90}
LANGUAGES = {"en": "English", "de": "German", "he": "Hebrew", "hi": "Hindi", "uz": "Uzbek"}


def catalog():
    return json.loads((ROOT / "source_visuals.json").read_text(encoding="utf-8"))


def reference_label(entry):
    return "; ".join(f"{ref['book']} {', '.join(map(str, ref['chapters']))}" for ref in entry["chapters"])


def filter_sources(entries, *, book=None, ids=None, query=""):
    terms = query.casefold().split()
    return [
        e for e in entries
        if (book is None or any(r["book"] == book for r in e["chapters"]))
        and (ids is None or e["id"] in ids)
        and all(term in " ".join((e["title"], e["note"], e["keywords"], reference_label(e),
                                  LANGUAGES[e["language"]])).casefold() for term in terms)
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
        available = filter_sources(entries, query=query)
        if not available:
            st.info(t("No matching source charts. Try a different name, book or topic."))
            return
        by_id = {e["id"]: e for e in available}
        chosen = st.selectbox(t("Choose an illustrated topic"), list(by_id),
                              format_func=lambda i: f"{t(by_id[i]['title'])} · {t(LANGUAGES[by_id[i]['language']])}",
                              key=f"{key}_original_pick")
        entry = by_id[chosen]
        st.markdown(f"**{t(entry['title'])}**")
        st.write(t(entry["note"]))
        st.caption(reference_label(entry))
        for ref in entry["chapters"]:
            for chapter in ref["chapters"]:
                st.markdown(f"[{t(ref['book'])} {chapter}]({chapter_link(ref['book'], chapter)})")
        path = ASSETS / entry["asset"]
        if path.is_file():
            st.image(str(path), use_container_width=True)
        else:
            st.warning(t("The original artwork is temporarily unavailable. The textual research and references remain accessible."))


def melchizedek_study():
    with st.expander(t("Melchizedek — king and priest"), expanded=False):
        st.write(t("Genesis 14:18–20 identifies Melchizedek as king of Salem and priest of the Most High God. Psalm 110:4 and Hebrews 7 explain the priestly comparison with Christ. Scripture does not identify Melchizedek as Shem; a chronological possibility is not evidence of identity."))
        for book, chapter in (("Genesis", 14), ("Psalms", 110), ("Hebrews", 7)):
            st.markdown(f"[{t(book)} {chapter}]({chapter_link(book, chapter)})")
        st.caption(t("The supplied Melchizedek captures contain obstructing phone controls. The textual study is available while a clear original is sought."))
