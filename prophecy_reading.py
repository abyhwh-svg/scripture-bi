"""Shared reading layout for short prophecy passage sequences."""

import streamlit as st
from network_language import translate as t


def passage_sequence(passages, art_path, *, key, art_caption, note=None):
    sequence, reading = st.columns([1, 2], gap="large")
    with sequence:
        reference = st.radio(
            t("Scripture sequence"),
            list(passages),
            format_func=lambda ref: f"{ref} — {t(passages[ref][0])}",
            key=key,
        )
    title, explanation, connection = passages[reference]
    with reading:
        details, artwork = st.columns([3, 2], gap="medium")
        with details:
            st.subheader(reference)
            st.markdown(f"**{t(title)}**")
            st.write(t(explanation))
            st.write(t(connection))
        with artwork:
            st.image(str(art_path), caption=t(art_caption))
        if note:
            st.caption(t(note))
