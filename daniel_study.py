"""Daniel 2, 7 and 8: compare the text, interpretation, and historical setting."""
import streamlit as st
from network_language import translate as t

VISIONS = {
    2: {
        "symbol": "Statue with successive materials",
        "reference": "Daniel 2:31–45",
        "text": "Daniel identifies Nebuchadnezzar as the head of gold. Further kingdoms follow, and God's kingdom ends the succession of human kingdoms.",
        "witness": "Jehovah’s Witnesses identify the succession as Babylon, Medo-Persia, Greece, Rome and the Anglo-American world power. God's Kingdom is represented by the stone.",
        "history": "The Babylonian, Persian, Greek and Roman empires have independent historical evidence. The identification of later symbolic kingdoms is interpretation, not a dated statement in the chapter.",
    },
    7: {
        "symbol": "Four beasts and a heavenly court",
        "reference": "Daniel 7:2–14, 17–27",
        "text": "The four beasts represent four kings; the fourth kingdom differs from the others. The vision also describes judgment and lasting rulership given to one like a son of man.",
        "witness": "Jehovah’s Witnesses connect the four beasts with Babylon, Medo-Persia, Greece and Rome, and the later horn with the Anglo-American world power.",
        "history": "Other historical-critical readings connect the four kingdoms and the little horn with the Hellenistic era. The chapter itself does not name each empire.",
    },
    8: {
        "symbol": "Ram, goat and four horns",
        "reference": "Daniel 8:3–14, 20–26",
        "text": "The angel explicitly identifies the ram with the kings of Media and Persia and the goat with Greece. The prominent horn is the first king; four kingdoms arise from that nation.",
        "witness": "Jehovah’s Witnesses connect the first horn with Alexander, the four horns with the successor kingdoms, and the final fierce king in verses 23–24 with the Anglo-American world power.",
        "history": "Alexander and the successor kingdoms are historical. Many historical-critical scholars instead associate the little horn with Antiochus IV; this is an interpretive difference, not an identification explicitly named by Daniel.",
    },
}

SUCCESSORS = {
    "Cassander": ("Macedonia and much of Greece", "The western successor region; later Macedonian dynasties changed its political boundaries."),
    "Lysimachus": ("Thrace and parts of Asia Minor", "A kingdom spanning areas around the Aegean and western Anatolia, with shifting territorial control."),
    "Seleucus": ("Syria, Mesopotamia and extensive eastern territories", "The Seleucid dynasty later controlled Judea, including during the reign of Antiochus IV."),
    "Ptolemy": ("Egypt and territories in the eastern Mediterranean", "The Ptolemaic dynasty centered on Egypt. Judea was under Ptolemaic rule before Seleucid control."),
}

# Ordered historical context; a writing date is not the date of the events narrated.
TIMELINE = {
    "323 BCE": ("Historical event", "Alexander dies; rival successors compete for control of the empire."),
    "c. 301 BCE": ("Historical configuration", "A useful later snapshot of four major successor kingdoms; the division was gradual rather than immediate and boundaries continued to change."),
    "167 BCE": ("Historical period", "Maccabean resistance begins amid religious restrictions under Seleucid ruler Antiochus IV."),
    "164 BCE": ("Historical event", "The Jerusalem temple is rededicated, the event commemorated by Hanukkah."),
    "c. 100 BCE": ("Estimated writing date", "1 Maccabees is commonly dated around this time, after the events it narrates. The work was originally Hebrew and survives principally in Greek."),
}

SOURCES = {
    "Witness interpretation of Daniel 8": "https://www.jw.org/en/library/magazines/watchtower-study-may-2020/Rival-Kings-in-the-Time-of-the-End/",
    "Historical-critical reading (Society of Biblical Literature textbook)": "https://www.sbl-site.org/wp-content/uploads/2024/10/IntrotoHebrewBible_FP.pdf#page=580",
    "Historical map of the successor divisions (Library of Congress)": "https://www.loc.gov/item/2013593022/",
    "Hellenistic art and history (Metropolitan Museum of Art)": "https://www.metmuseum.org/pt/essays/art-of-the-hellenistic-age-and-the-hellenistic-tradition",
    "1 Maccabees — introduction and provenance": "https://bible.usccb.org/bible/1maccabees/0",
    "2 Maccabees 2:19–32 — account of its composition": "https://bible.usccb.org/bible/2maccabees/2",
}

def daniel_study(key, *, initial_vision=2, linked_successor=None):
    st.subheader(t("Daniel 2, 7 and 8 — visions and historical context"))
    st.caption(t("Compare the passage itself, Jehovah’s Witness interpretation, and independently documented history. These are distinct kinds of evidence."))
    for col, chapter in zip(st.columns(3), VISIONS):
        with col:
            with st.container(border=True):
                st.markdown(f"**{t('Daniel')} {chapter}**")
                st.write(t(VISIONS[chapter]["symbol"]))
                st.caption(VISIONS[chapter]["reference"])
    chapter = st.selectbox(t("Compare a vision"), list(VISIONS), index=list(VISIONS).index(initial_vision),
                           format_func=lambda n: f"{t('Daniel')} {n}", key=f"{key}_daniel_vision")
    vision = VISIONS[chapter]
    st.link_button(t("Read the chapter"), f"https://www.jw.org/en/library/bible/study-bible/books/daniel/{chapter}/")
    for heading, field in (
        ("What the passage explains", "text"),
        ("Jehovah’s Witness interpretation", "witness"),
        ("Historical evidence and other readings", "history"),
    ):
        st.markdown("**" + t(heading) + "**")
        st.write(t(vision[field]))

    st.markdown("#### " + t("Alexander and the four successor kingdoms"))
    st.caption(t("The four-region comparison describes a schematic later configuration, not an exact division at Alexander’s death in 323 BCE or fixed borders. Other successor rulers also existed."))
    if linked_successor in SUCCESSORS:
        successor = linked_successor
        st.caption(t("Following the selection on the Alexander globe"))
    else:
        successor = st.selectbox(t("Explore a successor kingdom"), list(SUCCESSORS),
                                 format_func=t, key=f"{key}_daniel_successor")
    with st.container(border=True):
        st.markdown("**" + t(successor) + " — " + t(SUCCESSORS[successor][0]) + "**")
        st.write(t(SUCCESSORS[successor][1]))

    st.markdown("#### " + t("Maccabean era and the preservation of additional writings"))
    dates = list(TIMELINE)
    event = st.selectbox(t("Explore the historical timeline"), options=dates, format_func=t, key=f"{key}_daniel_event")
    st.markdown("**" + t(event) + " — " + t(TIMELINE[event][0]) + "**")
    st.write(t(TIMELINE[event][1]))
    st.write(t("1 Maccabees and 2 Maccabees are distinct historical writings. 2 Maccabees is a Greek abridgment of a longer work attributed to Jason of Cyrene, not a simple continuation of 1 Maccabees."))
    st.caption(t("These books are not part of the 66-book canon used by Jehovah’s Witnesses. Catholic Bibles include them, and Orthodox canons vary. Historical value and recognition as inspired Scripture are separate questions."))
    with st.expander(t("Research sources and provenance")):
        for label, url in SOURCES.items():
            st.link_button(t(label), url)
