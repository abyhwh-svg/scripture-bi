"""Interactive Judges 19–21 research, with a non-graphic account and study questions."""
import streamlit as st
from network_language import translate as t

# Canonical chapter identities and verse references remain unchanged by localization.
CHAPTERS = {
    19: {
        "title": "The dignity and safety of the vulnerable",
        "reference": "Judges 19:1–2, 22–30",
        "account": "The account concerns a Levite from the hill country of Ephraim and his concubine from Bethlehem in Judah. In Gibeah, a woman suffered sexual violence and died. The narrative presents a grave moral crisis.",
        "question": "How can a community protect vulnerable people and take reports of abuse seriously?",
        "principle": "A person's dignity does not depend on status or group membership. Responsibility belongs to those who commit or enable wrongdoing, not to the victim.",
    },
    20: {
        "title": "Tribal loyalty or impartial justice?",
        "reference": "Judges 20:1–13",
        "account": "Israel's tribes demanded that Benjamin surrender the men responsible for the wrongdoing at Gibeah. Benjamin refused. The dispute became a civil war within Israel.",
        "question": "What happens when loyalty to our own group prevents us from acknowledging wrongdoing?",
        "principle": "Loyalty need not mean defending misconduct. Fair accountability and protection from harm should not depend on kinship or affiliation.",
    },
    21: {
        "title": "Reconciliation and its moral limits",
        "reference": "Judges 21:1–3, 15–25",
        "account": "The Israelites grieved over the threatened loss of Benjamin as a tribe. The chapter describes their attempt to preserve the tribe despite an earlier oath, including further harm to women.",
        "question": "How can a community seek reconciliation without causing further harm to innocent people?",
        "principle": "Restoring relationships does not excuse injustice or coercion. The dignity of individuals matters even when a group seeks unity.",
    },
}

# Geographic context only: these names are textual associations, not a reconstruction
# of travel routes, exact ancient boundaries, or modern archaeological identifications.
PLACES = (
    ("Ephraim", "Hill country", "Judges 19:1", "The region where the Levite lived.", (19,)),
    ("Bethlehem", "Judah", "Judges 19:1–2", "The woman's family home was in Bethlehem of Judah.", (19,)),
    ("Gibeah", "Benjamin", "Judges 19:14; 20:12–13", "The town associated with the wrongdoing and the demand for accountability.", (19, 20)),
    ("Mizpah", "Israel", "Judges 20:1; 21:1", "Associated with the assembly of Israel and its oath.", (20, 21)),
    ("Bethel", "Israel", "Judges 20:18; 21:2", "A place associated with Israel's inquiries and grief.", (20, 21)),
    ("Shiloh", "Israel", "Judges 21:19", "A place named in the closing chapter's account.", (21,)),
)

BASE = "https://www.jw.org/en/library/bible/nwt/books/judges/"


def judges_study(key):
    st.subheader(t("Judges 19–21 — Benjamin, loyalty and justice"))
    st.caption(t("This study addresses sexual violence and collective conflict in non-graphic terms."))
    st.caption(t("The three chapters are presented as a biblical narrative, not an independently established chronology."))
    chapter = st.selectbox(
        t("Choose a chapter to explore"),
        list(CHAPTERS),
        format_func=lambda n: f"{t('Judges')} {n} · {t(CHAPTERS[n]['title'])}",
        key=f"{key}_judges_chapter",
    )
    # Three chapter cards summarize thematic differences, with the selected
    # chapter distinguished by a text label rather than color alone.
    for col, number in zip(st.columns(3), CHAPTERS):
        with col:
            with st.container(border=True):
                st.markdown(f"**{t('Judges')} {number}**")
                st.write(t(CHAPTERS[number]["title"]))
                if chapter == number:
                    st.caption(t("Selected chapter"))

    study = CHAPTERS[chapter]
    with st.container(border=True):
        st.markdown(f"**{t(study['title'])}**")
        st.caption(study["reference"])
        st.write(t(study["account"]))
        st.link_button(f"{t('Read chapter')} {chapter}", f"{BASE}{chapter}/")
        st.markdown(f"**{t('Study question')}**")
        st.write(t(study["question"]))
        st.markdown(f"**{t('Practical application')}**")
        st.write(t(study["principle"]))

    st.subheader(t("Geography of the account"))
    st.caption(t("These place names give biblical geographic context. They do not identify exact ancient borders or a travel route."))
    for name, region, reference, note, chapters in PLACES:
        if chapter in chapters:
            with st.container(border=True):
                st.markdown(f"**{t(name)} — {t(region)}**")
                st.write(t(note))
                st.caption(reference)
    with st.expander(t("Compare all three chapters")):
        for number, item in CHAPTERS.items():
            st.markdown(f"**{t('Judges')} {number}: {t(item['title'])}**")
            st.write(t(item["principle"]))
            st.caption(item["reference"])

    st.caption(t("The account summaries are paraphrases. The study questions and applications are interpretive learning aids, not quotations or instructions to carry out the ancient responses. Untranslated labels may appear in English."))
