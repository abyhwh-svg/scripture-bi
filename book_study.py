"""Book overviews and visual charts from the Scripture atlas."""

from pathlib import Path

import streamlit as st
from network_language import translate as t

ROOT = Path(__file__).parent
STUDY_ASSETS = ROOT / "assets" / "study"
ROYAL_BOOKS = {"1 Chronicles", "2 Chronicles", "1 Kings", "2 Kings"}


@st.cache_data
def overviews():
    return {
        book: (summary, passages)
        for book, summary, passages in (
            line.split("|") for line in (ROOT / "book_overviews.txt").read_text(encoding="utf-8").splitlines()
        )
    }


def study_chart(filename, caption):
    path = STUDY_ASSETS / filename
    st.image(str(path), caption=caption, use_container_width=True)


def book_study(books, *, key, default=None):
    names = books["Book Name"].tolist()
    book = st.selectbox(t("Inspect a book"), names, index=names.index(default) if default in names else 0, key=key,format_func=t)
    row = books.loc[books["Book Name"] == book].iloc[0]
    if book != "Genesis":
        st.write(f"**{t('Writer(s)')}:** {row['Writer(s)']}")
        st.write(f"**{t('Writing location')}:** {row['Place Written'] or t('Not specified')}")
        st.write(f"**{t('Writing completed')}:** {row['Writing Completed (BCE/CE by division)']}")
    st.write(f"**{t('Time covered')}:** {row['Time Covered'] or t('Not specified')}")
    if book == "Hebrews":
        st.caption(t("The JW.org book table attributes Hebrews to Paul. Authorship is disputed in broader scholarship."))
    summary, passages = overviews()[book]
    st.markdown("**"+t("Book overview")+"**")
    st.write(t(summary))
    st.write(f"**{t('Passages to read')}:** {passages.replace(book,t(book),1)}")
    if book == "Genesis":
        from eden_study import eden_study
        from genesis_history import genesis_author, genesis_timeline

        eden_study(key)
        from early_human_study import early_human_study
        early_human_study(key)
        genesis_timeline()
        genesis_author(row)
        from jacob_study import jacob_study
        jacob_study(key)
    if book in {"Genesis", "Acts"}:
        from babel_language_study import language_study_panel
        language_study_panel(f"{key}_{book}_language_unity", initial="babel" if book == "Genesis" else "pentecost")
    if book == "Judges":
        from judges_study import judges_study
        judges_study(key)
    if book == "Jeremiah":
        from jeremiah_study import jeremiah_study
        jeremiah_study(key)
    if book == "Daniel":
        from daniel_study import daniel_study
        daniel_study(key)
    if book == "Ezekiel":
        from ezekiel_study import ezekiel_study
        ezekiel_study(key)
    from christian_study import BOOK_SECTIONS
    if book in BOOK_SECTIONS:
        from christian_study import christian_study
        christian_study(key,initial=BOOK_SECTIONS[book])
    from word_study import BOOK_SECTIONS as WORD_BOOK_SECTIONS
    if book in WORD_BOOK_SECTIONS:
        from word_study import word_study
        with st.expander(t("The Word, Michael and the last Adam"), expanded=False):
            word_study(f"{key}_{book}",initial=WORD_BOOK_SECTIONS[book])
    if book == "Revelation":
        from revelation_speakers import revelation_study
        revelation_study(f"{key}_revelation")
    from conduct_study import BOOK_SECTIONS as CONDUCT_BOOKS
    if book in CONDUCT_BOOKS:
        from conduct_study import conduct_study
        with st.expander(t("Christian conduct — Scripture and practical application"), expanded=False):
            conduct_study(f"{key}_{book}_conduct",initial=CONDUCT_BOOKS[book])
    from source_visuals import visual_sources, melchizedek_study
    visual_sources(f"{key}_{book}", book=book)
    if book in {"Genesis", "Psalms", "Hebrews"}:
        melchizedek_study(f"{key}_{book}")
    from reviewed_visual_studies import BOOK_TOPICS, reviewed_visual_panel
    reviewed_visual_panel(f"{key}_{book}_reviewed", BOOK_TOPICS.get(book, ()))
    if book in ROYAL_BOOKS:
        from royal_study import royal_book_study
        royal_book_study(key,book)
        with st.expander("Visual chart — Kings, marriages, and power struggles", expanded=True):
            st.caption("Read alongside 2 Chronicles 18 and 21–24. The Ahaziah who preceded Athaliah in Judah was her son and Joash’s father. The chart also shows a different Ahaziah in the northern kingdom of Israel. Joash was Athaliah’s grandson. The chart uses 586 BCE for Jerusalem’s fall.")
            st.link_button("Read 2 Chronicles 22", "https://www.jw.org/en/library/bible/nwt/books/2-chronicles/22/")
            study_chart(
                "kings-marriages-and-power-struggles.webp",
                "Illustrated overview of the united kingdom and the royal houses of Israel and Judah.",
            )


def exile_study():
    from exile_locale import translate as exile_translate
    locale = st.query_params.get("lang", st.session_state.get("ns_network_language", "en"))
    def tr(text):
        return exile_translate(text, locale, t)

    st.subheader(tr("1914 study — Babylonian exile and historical evidence"))
    dates, evidence = st.tabs([tr("Josephus and Ptolemy chronology"), tr("Cyrus Cylinder archaeology")])
    with dates:
        st.markdown("#### " + tr("Ptolemy chronology — Daniel 9:1–2"))
        st.write(tr(
            "Daniel identifies the first year of Darius and says that he discerned from Jeremiah "
            "the 70 years connected with Jerusalem’s desolation. This is the main scripture for "
            "the study of the 70 years. It gives the scriptural basis for the period without "
            "specifying a BCE date for Jerusalem’s destruction."
        ))
        st.link_button(tr("Read Daniel 9:1–2"), "https://www.jw.org/en/library/bible/study-bible/books/daniel/9/#v27009001")
        st.write(tr(
            "Jehovah’s Witnesses date Jerusalem’s destruction to 607 BCE and the return to 537 BCE. "
            "The conventional historical chronology places the destruction in 587/586 BCE, drawing on "
            "Babylonian records and regnal chronology alongside the biblical accounts."
        ))
        st.caption(tr(
            "The supplied chart labels the two spans as the same 70-year exile. "
            "From 587/586 BCE to 537 BCE is about 50 years. Josephus’s account is a historical source, "
            "and the 607 BCE date shown is the Witness chronology. The 537 BCE date in the Witness "
            "chronology is the return, which is distinct from Cyrus’s proclamation."
        ))
        sources = (
            ("Watchtower chronology", "https://wol.jw.org/en/wol/d/r1/lp-e/1200000970"),
            ("Josephus, Against Apion I", "https://penelope.uchicago.edu/Josephus/apion-1.html"),
            ("Jerusalem chronology study", "https://doi.org/10.1073/pnas.2321024121"),
        )
        st.markdown(" · ".join(f"[{tr(label)}]({url})" for label, url in sources))
        with st.expander(tr("View the supplied chronology chart")):
            study_chart(
                "babylonian-exile-chronology.webp",
                tr("Original teaching chart. Read the timing and source notes above before comparing the timelines."),
            )
    with evidence:
        from archaeology import featured_evidence, load_evidence

        st.write(tr("The Cylinder describes Cyrus’s conquest of Babylon in 539 BCE and restoration policies. The inscription does not name Jerusalem or the Jewish return described in Ezra 1."))
        st.link_button(tr("Read The Met’s Cyrus Cylinder overview"), "https://www.metmuseum.org/exhibitions/listings/2013/cyrus-cylinder")
        featured_evidence(load_evidence(ROOT).query("id == 'a01'"), translator=tr)

