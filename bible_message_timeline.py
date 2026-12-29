"""Update 120: selectable, scripture-linked narrative chronology for the atlas."""
from functools import lru_cache
from pathlib import Path
from html import escape
import json
import re

ROOT = Path(__file__).resolve().parent
BASE = "https://www.jw.org/en/library/bible/study-bible/books/"
SECTIONS = {
    "Hebrew Scriptures": "hebrew",
    "Christian Greek Scriptures": "greek",
    "Historical context": "history",
    "Later history": "history",
}
PROPHECY_TOPICS = {
    "Babylon": "Babylon — literal and symbolic",
    "Alexander": "Alexander — Daniel 8",
    "Woman": "Woman and offspring — Genesis 3:15",
    "1914": "Daniel 2 — Succession of world powers",
    "Messiah": "Jesus Christ — the promised Messiah",
    "Future": "Future of Earth",
}
ROUTE_PAGES = {"Human Start", "Prophecy", "Book study", "Kingdoms and royal history",
               "Messianic lineage and people", "Archaeology", "Comparative canon"}

@lru_cache(maxsize=1)
def milestones():
    return tuple(json.loads((ROOT / "bible_message_milestones.json").read_text(encoding="utf-8")))

@lru_cache(maxsize=1)
def locale_catalog():
    return json.loads((ROOT / "bible_message_translations.json").read_text(encoding="utf-8"))

def translator(locale, fallback=lambda text: text):
    from testament_study import translate as testament_translate
    from hellenistic_timeline import translator as historical_translator
    labels = locale_catalog().get(locale, {})
    history_tr = historical_translator(locale, fallback)
    def tr(text):
        return labels.get(text) or testament_translate(text, locale, history_tr)
    return tr

def translation_complete(locale):
    return locale == "en" or all(m["description"] in locale_catalog().get(locale, {}) for m in milestones())

def reference_label(ref, tr=lambda text: text, locale="en"):
    from testament_study import local_digits
    book, chapter, verses = ref
    return f"{local_digits(tr(book),locale)} {local_digits(chapter,locale)}:{local_digits(verses,locale)}"

def reference_url(ref):
    book, chapter, _ = ref
    slug = re.sub(r"[^a-z0-9]+", "-", book.lower()).strip("-")
    return f"{BASE}{slug}/{chapter}/"

def route_label(route, tr):
    page = route[0]
    if page == "Prophecy":
        return tr(PROPHECY_TOPICS[route[1]])
    if page == "Book study":
        return tr(page) + " — " + tr(route[1])
    return tr(page)

def open_route(state, route):
    """Safe internal shortcuts. Keep widget IDs and language query stable."""
    page = route[0]
    if page not in ROUTE_PAGES:
        raise ValueError("Unknown timeline destination")
    if page == "Prophecy":
        if len(route) != 2 or route[1] not in PROPHECY_TOPICS:
            raise ValueError("Unknown prophecy destination")
        state["prophecy_topic"] = route[1]
    elif page == "Book study":
        if len(route) != 2:
            raise ValueError("Missing book")
        state["timeline_target_book"] = route[1]
        state.pop("timeline_book_study", None)
    elif page == "Human Start":
        state.pop("study_book", None)
    elif page == "Comparative canon":
        if len(route) == 2 and route[1] in ("Jewish", "Christendom", "Islam"):
            state["additional_department"] = route[1]
    state["atlas_page"] = page
    state["atlas_open"] = True

def apply_selection(state, event, *, key="bible_message"):
    """Consume only a fresh event; the preview survives navigation/re-renders."""
    if not isinstance(event, dict) or "event" not in event:
        return False
    ids = {m["id"] for m in milestones()}
    if event.get("id") not in ids or event["event"] == state.get(f"{key}_event"):
        return False
    state[f"{key}_event"] = event["event"]
    state[f"{key}_selected"] = event["id"]
    return True

def timeline_panel(key="bible_message"):
    import streamlit as st
    import streamlit.components.v1 as components
    from network_language import translate as network_translate
    from testament_study import local_digits

    locale = st.query_params.get("lang", st.session_state.get("ns_network_language", "en"))
    tr = translator(locale, network_translate)
    records = milestones()
    by_id = {m["id"]: m for m in records}
    selected_key, component_key = f"{key}_selected", f"{key}_strip"
    if st.session_state.get(selected_key) not in by_id:
        st.session_state[selected_key] = records[0]["id"]
    st.subheader(tr("Two Testaments — One Unified Message"))
    st.caption(tr("Story sequence, not a time-scaled axis."))
    strip = components.declare_component("bible_message_timeline", path=str(ROOT / "bible_message_component"))
    apply_selection(st.session_state, st.session_state.get(component_key), key=key)
    selected = st.session_state[selected_key]
    events = [{"id": m["id"], "title": tr(m["title"]), "period": local_digits(tr(m["period"]),locale),
               "section": SECTIONS[m["section"]], "sectionLabel": tr(m["section"])} for m in records]
    event = strip(events=events, selected=selected, locale=locale, title=tr("Explore the timeline"),
                  previous=tr("Previous"), following=tr("Next"), key=component_key, default=None)
    if apply_selection(st.session_state, event, key=key):
        st.rerun()
    with st.expander(tr("Choose an event"), expanded=False):
        choice = st.selectbox(tr("Explore the timeline"), list(by_id), index=list(by_id).index(selected),
                              format_func=lambda value: tr(by_id[value]["title"]),
                              key=f"{key}_fallback_{selected}")
        if choice != selected:
            st.session_state[selected_key] = choice
            st.rerun()
    m = by_id[selected]
    # Full-width overview for the twelve-son nucleus; other previews stay compact.
    height = "none" if m.get("supporting_asset") else "300px"
    st.markdown(f"""<style>.st-key-{key}_preview [data-testid=stImage] img {{
        max-height: {height}; object-fit:contain; width:100%; border-radius:10px;
        background:#101f2e;
        }}</style>""", unsafe_allow_html=True)

    def show_art(asset, title=None, note=None):
        path = ROOT / asset
        if title:
            st.markdown("**" + tr(title) + "**")
        if path.is_file():
            st.image(str(path), use_container_width=True)
            if asset.startswith("assets/study/"):
                st.caption(tr("Original English artwork"))
            elif asset == "assets/archaeology/pasargadae.webp":
                st.caption("A. Davey · [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Cyrus_the_Great_Tomb,_Pasargadae.jpg) · [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) · Resized")
            else:
                st.caption(tr("Illustrated study preview"))
        if note:
            st.caption(local_digits(tr(note), locale))

    with st.container(key=f"{key}_preview", border=True):
        if m.get("supporting_asset"):
            show_art(m["asset"], m["asset_title"], m["asset_note"])
            detail = st.container()
        else:
            image, detail = st.columns([1.05, 2], gap="large")
            with image:
                show_art(m["asset"])
        with detail:
            section_color = {"hebrew":"#e3b65a","greek":"#91c8fa","history":"#adbbc6"}[SECTIONS[m["section"]]]
            st.markdown(f'<div style="color:{section_color};font-weight:650">{escape(tr(m["section"]))} · {escape(local_digits(tr(m["period"]),locale))}</div>',unsafe_allow_html=True)
            st.markdown("### " + local_digits(tr(m["title"]),locale))
            st.caption(tr(m["kind"]))
            st.write(local_digits(tr(m["description"]),locale))
            refs = " · ".join(f"[{reference_label(ref,tr,locale)}]({reference_url(ref)})" for ref in m["refs"])
            st.markdown("**"+tr("Read Scripture")+"** · "+refs)
            if locale != "en":
                st.caption(tr("Bible chapter links open the English study edition."))
            st.markdown("**"+tr("Open related study")+"**")
            for i, route in enumerate([m["primary"]] + ([m["secondary"]] if "secondary" in m else [])):
                if st.button(route_label(route,tr), key=f"{key}_open_{i}_{selected}", type="primary" if i==0 else "secondary",
                             use_container_width=True):
                    open_route(st.session_state, route)
                    st.rerun()
        if m.get("supporting_asset"):
            with st.expander(tr(m["supporting_title"]), expanded=False):
                show_art(m["supporting_asset"])
        if selected in ("rebellion", "kingdom"):
            from testament_study import STYLE, IDENTITY_ROW, chart_html
            st.markdown(STYLE + chart_html(locale, network_translate, rows=(IDENTITY_ROW,)),
                        unsafe_allow_html=True)
    from babel_language_study import language_study_panel, stage_for_timeline
    language_study_panel(f"{key}_language_unity_{selected}", initial=stage_for_timeline(selected),
                         expanded=selected in {"flood", "congregation"})
    if not translation_complete(locale):
        st.caption(tr("Translation of new timeline text is incomplete in this language."))

