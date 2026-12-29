"""Babel, Pentecost and multilingual Bible education — a sourced visual comparison."""
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parent
ART = ROOT / "assets/study/language-unity"
BIBLE = "https://www.jw.org/en/library/bible/study-bible/books/"

STAGES = ("babel", "promise", "pentecost", "translation", "modern")
ASSETS = {
    "babel": "flood-to-babel.webp",
    "promise": "christ-language-nucleus.webp",
    "pentecost": "christ-language-nucleus.webp",
    "translation": "tetragrammaton-language-timeline.webp",
    "modern": "tetragrammaton-language-timeline.webp",
}
REFERENCES = {
    "babel": (("Genesis", 9, "1, 8–17"), ("Genesis", 10, "8–10"), ("Genesis", 11, "1–9")),
    "promise": (("Genesis", 12, "1–3"), ("Genesis", 22, "15–18"), ("Galatians", 3, "16"), ("John", 17, "6")),
    "pentecost": (("Acts", 1, "13–15"), ("Acts", 2, "1–11"), ("Matthew", 28, "19–20")),
    "translation": (("Acts", 1, "8"), ("1 Corinthians", 14, "9–11, 19")),
    "modern": (("Matthew", 24, "14"), ("Matthew", 28, "19–20"), ("Revelation", 7, "9–10")),
}
SOURCES = {
    "babel": (
        ("Josephus, Antiquities of the Jews 1.4 (later Jewish tradition)", "https://ccat.sas.upenn.edu/rak/courses/735/Historiography/josephusAnt1-4.html"),
        ("Insight on the Scriptures — Nimrod", "https://wol.jw.org/en/wol/d/r1/lp-e/1200003259"),
        ("French Ministry of Culture — Babylonian ziggurat architecture", "https://archeologie.culture.gouv.fr/orient-cuneiforme/en/architecture-ziggurat"),
    ),
    "promise": (
        ("American Bible Society — Greek versions of the Jewish Scriptures", "https://www.americanbible.org/engage/bible-resources/articles/greek-versions-of-the-jewish-scriptures/"),
    ),
    "pentecost": (
        ("JW.org — What does the Bible teach about speaking in tongues?", "https://www.jw.org/en/bible-teachings/questions/speaking-in-tongues/"),
    ),
    "translation": (
        ("American Bible Society — History of Bible translation", "https://www.americanbible.org/engage/bible-resources/articles/a-very-brief-intro-to-bible-translation/"),
    ),
    "modern": (
        ("1914 Photo-Drama of Creation", "https://wol.jw.org/en/wol/d/r1/lp-e/302014025"),
        ("JW.org — 1,000-language milestone, November 4, 2019", "https://www.jw.org/en/news/region/global/Jehovahs-Witnesses-Reach-New-Preaching-Milestone-JWORG-Now-Features-Content-in-1000-Languages/"),
        ("JW.org — choose a language", "https://www.jw.org/en/"),
    ),
}

CATALOG = json.loads((ROOT / "babel_language_locales.json").read_text(encoding="utf-8"))

def content(locale="en"):
    """Full authored translations only; represent missing localizations honestly."""
    return CATALOG.get(locale, CATALOG["en"])

def chapter_url(reference):
    book, chapter, _ = reference
    slug = re.sub(r"[^a-z0-9]+", "-", book.lower()).strip("-")
    return f"{BIBLE}{slug}/{chapter}/"

def stage_for_timeline(selected):
    return {"flood": "babel", "promise": "promise", "congregation": "pentecost",
            "kingdom": "modern"}.get(selected, "babel")

def language_study_panel(key, *, initial="babel", expanded=False):
    """One compact, interactive study, reusable in the timeline and both books."""
    import streamlit as st
    from network_language import translate
    from testament_study import local_digits

    locale = st.query_params.get("lang", st.session_state.get("ns_network_language", "en"))
    c = content(locale)
    with st.expander(c["title"], expanded=expanded):
        if locale not in CATALOG:
            st.caption("English study draft — translation for the selected language is pending.")
        columns = st.columns(2, gap="medium")
        for col, label, description in zip(columns, (c["old"], c["new"]), (c["old_compare"], c["new_compare"])):
            with col:
                st.markdown("**" + label + "**")
                st.write(description)
        st.caption(c["bridge"])
        stage = st.radio(c["choose"], STAGES, index=STAGES.index(initial),
                         format_func=lambda code: c["stages"][code][0],
                         horizontal=True, key=f"{key}_stage")
        title, period, summary, boundary = c["stages"][stage]
        with st.container(border=True):
            st.markdown("### " + title)
            st.caption(local_digits(period, locale))
            st.write(local_digits(summary, locale))
            st.markdown(
                "**" + c["read"] + "** · " + " · ".join(
                    f"[{translate(book)} {local_digits(chapter, locale)}:{local_digits(verses, locale)}]({chapter_url((book, chapter, verses))})"
                    for book, chapter, verses in REFERENCES[stage]
                )
            )
            st.info(local_digits(boundary, locale))
            # English text embedded in the user’s original illustration is preserved.
            st.image(str(ART / ASSETS[stage]), use_container_width=True, caption=c["art"])
            st.markdown("**" + c["sources"] + "**")
            for label, url in SOURCES[stage]:
                st.markdown(f"- [{label}]({url})")
