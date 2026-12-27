"""Interactive Genesis 49 study, grouped using the family list in Genesis 35."""
from network_language import translate as t
import streamlit as st

# Canonical identifiers and references do not change with the interface language.
# Order follows the sequence of Jacob's remarks in Genesis 49, not birth order.
SONS = (
    ("Reuben", "Leah", "3–4", "Lost firstborn priority", "Jacob connects Reuben's loss of precedence to his conduct with Bilhah. The later genealogy assigns his firstborn rights to Joseph's sons.", "Genesis 35:22; 1 Chronicles 5:1–2"),
    ("Simeon", "Leah", "5–7", "Anger and dispersion", "Jacob condemns the cruelty of Simeon and Levi. Genesis 34 describes their response to what happened to Dinah.", "Genesis 34:25–31; Joshua 19:1–9"),
    ("Levi", "Leah", "5–7", "Anger and dispersion", "Levi shares Simeon's rebuke. Later Levite settlements are distributed among the other tribes.", "Genesis 34:25–31; Joshua 21"),
    ("Judah", "Leah", "8–12", "Leadership and scepter", "The lion and scepter imagery concerns leadership. The genealogy separately distinguishes Judah's leadership from Joseph's firstborn rights.", "1 Chronicles 5:1–2; Matthew 1:2–3; Revelation 5:5"),
    ("Zebulun", "Leah", "13", "Maritime imagery", "Jacob uses imagery of coastlands, ships and Sidon.", "Joshua 19:10–16"),
    ("Issachar", "Leah", "14–15", "Strength and work", "The picture of a burden-bearing animal contrasts strength with submission to labor.", "Joshua 19:17–23"),
    ("Dan", "Bilhah", "16–18", "Judgment and serpent imagery", "Dan is associated with judging and with a small serpent able to overcome a larger opponent.", "Judges 13:2–5"),
    ("Gad", "Zilpah", "19", "Resistance", "Jacob's words portray a group facing attack and responding to it.", "Joshua 13:24–28"),
    ("Asher", "Zilpah", "20", "Abundance", "The blessing describes rich food and provision.", "Joshua 19:24–31"),
    ("Naphtali", "Bilhah", "21", "Graceful imagery", "A swift, graceful animal and pleasing speech are the images used in the blessing.", "Joshua 19:32–39"),
    ("Joseph", "Rachel", "22–26", "Fruitfulness and endurance", "Despite hostility, Joseph is portrayed as remaining strong with divine help. His sons receive the firstborn rights.", "Genesis 48:5–6; 1 Chronicles 5:1–2"),
    ("Benjamin", "Rachel", "27", "Wolf imagery", "The blessing uses a wolf as an image of strength and taking spoil. It does not assign guilt to later individuals.", "Genesis 35:16–20; Genesis 49:27"),
)
MOTHERS = ("Leah", "Rachel", "Bilhah", "Zilpah")
BY_NAME = {row[0]: row for row in SONS}
CHAPTER = "https://www.jw.org/en/library/bible/study-bible/books/genesis/49/"
FAMILY = "https://www.jw.org/en/library/bible/study-bible/books/genesis/35/"
BIRTHRIGHT = "https://www.jw.org/en/library/bible/study-bible/books/1-chronicles/5/"


def jacob_study(key):
    st.subheader(t("Jacob's twelve sons — Genesis 49"))
    st.caption(t("Jacob's final words to his sons, with family relationships from Genesis 35:22–26. The order in Genesis 49 is not a birth-order list."))
    st.caption(t("Select or search for a son to explore his passage and connections."))
    name = st.selectbox(
        t("Select a son"),
        options=list(BY_NAME),
        format_func=lambda n: f"{t(n)} · {t(BY_NAME[n][1])} · 49:{BY_NAME[n][2]}",
        key=f"{key}_jacob_son",
    )
    # Four family branches provide a visual overview; bold identifies the selected son.
    for column, mother in zip(st.columns(4), MOTHERS):
        with column:
            st.markdown(f"**{t(mother)}**")
            for son, parent, verses, *_ in SONS:
                if parent == mother:
                    label = f"{t(son)} · 49:{verses}"
                    st.markdown(f"**{label}**" if son == name else label)
    st.caption(t("Dinah was Leah's daughter; she is not one of the twelve sons listed here. See Genesis 30:21."))
    son, mother, verses, theme, detail, related = BY_NAME[name]
    with st.container(border=True):
        st.markdown(f"**{t(son)} — {t(theme)}**")
        st.write(f"{t('Genesis')} 49:{verses}")
        st.write(t(detail))
        st.caption(f"{t('Related passages')}: {related}")
        st.link_button(t("Read Genesis 49"), CHAPTER + f"#v1049{int(verses.split('–')[0]):03d}")
    st.link_button(t("Read Jacob's family list"), FAMILY)
    st.link_button(t("Read the birthright explanation"), BIRTHRIGHT)
    st.caption(t("Study summaries are paraphrases, not quotations. New study labels use the existing language system; untranslated text may appear in English."))
