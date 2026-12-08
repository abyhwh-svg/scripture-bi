"""Authorship and a visual overview of the family history in Genesis."""

import streamlit as st


def genesis_author(row):
    st.markdown("**Who wrote Genesis?**")
    writer, place, date = st.columns(3)
    writer.metric("Writer", row["Writer(s)"])
    place.metric("Where written", row["Place Written"])
    date.metric("Completed", f"{row['Writing Completed (BCE/CE by division)']} BCE")
    st.caption(
        "Writer, place, and date follow the Jehovah’s Witness Bible book guide. "
        "[Source](https://www.jw.org/en/library/books/All-Scripture-Is-Inspired-of-God-and-Beneficial/Bible-Book-Number-1-Genesis/)"
    )


def genesis_timeline():
    st.subheader("From Adam to Moses")
    st.caption("A short visual guide to the family history Moses recorded in Genesis and the line to his own family in Exodus.")
    st.html("""
    <style>
    .genesis-timeline {display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.65rem;
      padding:0!important;list-style:none;color:#eef2f5;margin:.5rem 0 0}
    .genesis-timeline li {list-style:none;background:#172e40;border:1px solid #385062;
      border-top:3px solid #d4aa52;border-radius:.55rem;padding:.65rem;margin:0}
    .genesis-timeline strong {display:block;color:#f1d397}
    .genesis-timeline small {display:block;color:#bcd2df;margin-top:.25rem}
    @media(max-width:700px) {.genesis-timeline {grid-template-columns:repeat(2,minmax(0,1fr))}}
    @media(max-width:420px) {.genesis-timeline {grid-template-columns:1fr}}
    </style>
    <ol class="genesis-timeline" role="list" aria-label="Selected family milestones from Adam to Moses">
      <li><strong>Adam</strong>The first man in the Genesis account.<small>Genesis 2, 5</small></li>
      <li><strong>Noah → Shem</strong>The family line continues after the Flood.<small>Genesis 5–9, 11</small></li>
      <li><strong>Abraham</strong>God promises that the nations will be blessed through his offspring.<small>Genesis 12, 22</small></li>
      <li><strong>Isaac → Jacob</strong>Abraham’s son and grandson. Jacob is also called Israel.<small>Genesis 25, 32</small></li>
      <li><strong>Levi → the Levites</strong>Levi is one of Jacob’s sons. Moses’ family comes through Levi’s son Kohath and through Amram.<small>Genesis 29:34; Exodus 6:16–20</small></li>
      <li><strong>Moses</strong>Born in Egypt, Moses later leads Israel out of Egypt.<small>Exodus 2, 12–14</small></li>
    </ol>
    """)
    st.caption("Selected milestones. The arrows can span several generations.")
