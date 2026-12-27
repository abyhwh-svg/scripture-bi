"""Jeremiah 25 research, shared by book study and Babylon prophecy."""
import streamlit as st
from network_language import translate as t

BASE = "https://www.jw.org/en/library/bible/study-bible/books/jeremiah/"
SHESHACH_SOURCE = "https://wol.jw.org/en/wol/d/r1/lp-e/1200004022"

# Different kinds of durations, not additive or aligned on one time axis.
DURATIONS = (
    (23, "Years of Jeremiah's warnings", "Jeremiah 25:3", "Retrospective report"),
    (70, "Years of service to Babylon", "Jeremiah 25:11–12", "Prophetic period"),
    (2, "Years in Hananiah's claim", "Jeremiah 28:2–4, 15", "Claim rejected in the account"),
)
SECTIONS = {
    "warnings": (
        "Repeated warnings", "Jeremiah 25:3–7",
        "Jeremiah recounts 23 years of appeals to abandon wrongdoing. The people repeatedly disregarded the prophets sent to them.",
        "What does this passage teach about responding to correction rather than assuming that warnings cannot apply to us?",
        (25,),
    ),
    "babylon": (
        "Babylon and the 70 years", "Jeremiah 25:8–14",
        "The passage foretells service to Babylon for 70 years and says that Babylon's king and nation will themselves be called to account afterward.",
        "How does the text distinguish the temporary authority of an empire from its responsibility for its own wrongdoing?",
        (25,),
    ),
    "cup": (
        "The symbolic cup of judgment", "Jeremiah 25:15–29",
        "Jehovah gives Jeremiah the symbolic cup representing divine anger. Jerusalem and Judah are named first, followed by other peoples and kingdoms. The reference to the king of Sheshach comes last.",
        "Why is it important to read the cup imagery in its ancient context before applying it to another time?",
        (25,),
    ),
    "prophets": (
        "True and false prophetic claims", "Jeremiah 23:16–22; 28:1–17",
        "Jeremiah 23 contrasts messages originating in a prophet's own thinking with messages from Jehovah. Chapter 28 records Hananiah's prediction of relief from Babylon within two years and Jeremiah's rejection of that claim.",
        "How can a reader distinguish what Scripture actually says from appealing but unsupported assertions?",
        (23, 28),
    ),
}
# Grouped by the passage's written list rather than geographic proximity, 
# an attack route, or a forecast of modern states.
CUP_GROUPS = (
    ("Jerusalem and Judah", "25:18", "Jerusalem, the cities of Judah, their rulers."),
    ("Egypt", "25:19", "Pharaoh, the royal household, officials and people."),
    ("Uz and Philistia", "25:20", "Mixed populations, Uz, and the Philistine cities named in this verse."),
    ("Edom, Moab and Ammon", "25:21", "Three neighboring peoples."),
    ("Tyre, Sidon and maritime kingdoms", "25:22", "The coastal rulers and those associated with islands or coastlands."),
    ("Dedan, Tema, Buz and desert groups", "25:23–24", "The groups named in these verses, including Arabian kings."),
    ("Zimri, Elam and the Medes", "25:25", "Rulers identified by these names."),
    ("Northern and other kingdoms", "25:26", "The remaining kingdoms described in the passage."),
    ("Sheshach", "25:26", "The king of Sheshach is named last. Jehovah’s Witness reference material describes Sheshach as probably a symbolic name for Babylon."),
)


def jeremiah_study(key):
    st.subheader(t("Jeremiah 25 — warnings, Babylon and the cup of judgment"))
    st.caption(t("Compare the different time periods and explore the verses in their own context."))
    for col, (number, title, reference, kind) in zip(st.columns(3), DURATIONS):
        with col:
            with st.container(border=True):
                st.metric(t(title), f"{number} {t('years')}")
                st.caption(reference)
                st.caption(t(kind))
    st.caption(t("These are three distinct durations, not a combined timeline or equivalent exile periods."))

    section = st.selectbox(
        t("Choose a Jeremiah research topic"),
        list(SECTIONS),
        index=2,
        format_func=lambda value: f"{t(SECTIONS[value][0])} · {SECTIONS[value][1]}",
        key=f"{key}_jeremiah_topic",
    )
    title, reference, summary, question, chapters = SECTIONS[section]
    with st.container(border=True):
        st.markdown(f"**{t(title)}**")
        st.caption(reference)
        st.write(t(summary))
        st.markdown(f"**{t('Study question')}**")
        st.write(t(question))
        for chapter in chapters:
            st.link_button(f"{t('Read Jeremiah')} {chapter}", f"{BASE}{chapter}/")

    if section == "warnings":
        st.info(t("The 23 years are Jeremiah's retrospective statement, not the full length of his prophetic ministry."))
    elif section == "babylon":
        st.info(t("The verse describes service to Babylon. It does not by itself give a BCE date for Jerusalem's destruction. See the existing Babylonian exile and 1914 chronology research for the different chronological interpretations."))
    elif section == "cup":
        st.markdown(f"**{t('Meaning of the cup imagery')}**")
        for col, (role, name) in zip(st.columns(3), [
            ("Source of the message", "Jehovah"),
            ("Messenger", "Jeremiah"),
            ("Addressees", "Judah and other kingdoms"),
        ]):
            with col:
                with st.container(border=True):
                    st.caption(t(role))
                    st.markdown(f"**{t(name)}**")
        st.markdown(f"**{t('Peoples and kingdoms named in Jeremiah 25')}**")
        group = st.selectbox(
            t("Choose a passage group"),
            range(len(CUP_GROUPS)),
            format_func=lambda n: f"{t(CUP_GROUPS[n][0])} · {CUP_GROUPS[n][1]}",
            key=f"{key}_jeremiah_cup_group",
        )
        name, verses, note = CUP_GROUPS[group]
        st.write(f"**{t(name)}**")
        st.caption(f"{t('Jeremiah')} {verses}")
        st.write(t(note))
        if group == len(CUP_GROUPS) - 1:
            st.link_button(t("Read the reference entry on Sheshach"), SHESHACH_SOURCE)
        st.caption(t("The grouping follows the passage's list. Ancient places and peoples are not identified here with present-day governments or exact modern borders."))
    elif section == "prophets":
        for col, (name, claim, ref) in zip(st.columns(2), [
            ("Jeremiah", "Warned of Babylonian service and emphasized verification of prophetic claims.", "25:11–12; 28:8–9"),
            ("Hananiah", "Predicted a two-year restoration, but the account says Jehovah had not sent him.", "28:2–4, 15"),
        ]):
            with col:
                with st.container(border=True):
                    st.markdown(f"**{t(name)}**")
                    st.write(t(claim))
                    st.caption(f"{t('Jeremiah')} {ref}")
        st.caption(t("Compare the actual scriptural context, rather than declaring a modern individual or group to be the subject of the prophecy."))

    st.caption(t("Summaries are paraphrases, with study questions offered as reflective prompts. Untranslated labels may appear in English."))
