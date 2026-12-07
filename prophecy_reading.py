"""Shared reading layout for short prophecy passage sequences."""

import streamlit as st


def passage_sequence(passages, art_path, *, key, art_caption, note=None):
    sequence, reading = st.columns([1, 2], gap="large")
    with sequence:
        reference = st.radio(
            "Scripture sequence",
            list(passages),
            format_func=lambda ref: f"{ref} — {passages[ref][0]}",
            key=key,
        )
    title, explanation, connection = passages[reference]
    with reading:
        details, artwork = st.columns([3, 2], gap="medium")
        with details:
            st.subheader(reference)
            st.markdown(f"**{title}**")
            st.write(explanation)
            st.write(connection)
        with artwork:
            st.image(str(art_path), caption=art_caption)
        if note:
            st.caption(note)
