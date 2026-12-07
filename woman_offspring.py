"""Passage sequence for the woman and her offspring."""

import streamlit as st

PASSAGES = {
    "Genesis 3:15": (
        "Promise concerning the woman and offspring",
        "The promise describes hostility between the serpent and the woman and between their offspring.",
        "Notice the difference between the wound to the head and the wound to the heel.",
    ),
    "Galatians 3:16, 29": (
        "Christ and those belonging to him",
        "Paul identifies Christ as Abraham’s offspring and describes those belonging to Christ as heirs of the promise.",
        "Compare how Paul speaks about Christ in verse 16 and those who belong to Christ in verse 29.",
    ),
    "Revelation 12:1–17": (
        "Symbolic woman and opposition",
        "The vision depicts a woman, her child, and a dragon. It identifies the dragon as the original serpent and describes its opposition to the rest of her offspring.",
        "Compare the relationship between the serpent, the woman, and her offspring with Genesis 3:15.",
    ),
    "Revelation 20:1–10": (
        "Final defeat of Satan",
        "The vision describes Satan being bound, later released, and finally defeated.",
        "Compare the temporary restraint in verses 1–3 with the final outcome in verse 10.",
    ),
}


def woman_offspring_panel(art_path):
    sequence, reading = st.columns([1, 2], gap="large")
    with sequence:
        reference = st.radio(
            "Scripture sequence",
            list(PASSAGES),
            format_func=lambda ref: f"{ref} — {PASSAGES[ref][0]}",
            key="woman_offspring_passage",
        )
    title, explanation, connection = PASSAGES[reference]
    with reading:
        details, artwork = st.columns([3, 2], gap="medium")
        with details:
            st.subheader(reference)
            st.markdown(f"**{title}**")
            st.write(explanation)
            st.write(connection)
        with artwork:
            st.image(str(art_path), caption="Artwork for the woman and offspring")
        st.caption("The passages include symbolic scenes without assigned map locations.")
