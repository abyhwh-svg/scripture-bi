import pandas as pd
import streamlit as st
from pathlib import Path
ROOT=Path(__file__).parent

def canon_panel():
    from additional_writings import additional_departments
    selected=additional_departments()
    if selected == 'Jewish':
        from jewish_roots import jewish_roots_panel
        jewish_roots_panel("canon_jewish")
        from source_visuals import visual_sources
        visual_sources("canon_jewish_sources", ids={22, 23, 27, 88})
        return
    if selected == 'Islam':
        from reviewed_visual_studies import reviewed_visual_panel
        reviewed_visual_panel('canon_islam_review', ('abraham', 'history', 'testimony'))
        return
    if selected != 'Christendom':
        return
    st.header("Comparative canon history")
    with st.expander("Terminology: Torah, Apocrypha and Deuterocanon", expanded=False):
        glossary = pd.read_csv(ROOT / "glossary.csv").fillna("")
        query = st.text_input("Search terms, languages or meanings", key="glossary_search").strip().casefold()
        visible = glossary[glossary.apply(lambda row: query in " ".join(map(str,row)).casefold(), axis=1)] if query else glossary
        st.dataframe(visible, hide_index=True, use_container_width=True)
        st.markdown("**Torah (Hebrew) / Pentateuch (Greek):** Genesis, Exodus, Leviticus, Numbers and Deuteronomy. See Joshua 8:31–32 and John 5:46–47.")
        st.markdown("**Tanakh:** 5 Torah + 8 Prophets + 11 Writings = 24 books, substantially corresponding to the 39 books in the primary Hebrew Scripture collection. Together with the 27 Christian Greek Scripture books, the atlas uses 66 books.")
        st.caption("Terminology dates are distinct from composition dates. Definitions are preliminary and require source review.")

    st.caption("Separate from the primary 66-book collection. Preliminary research catalog; dates and memberships require individual source verification. Traditions vary by edition and jurisdiction.")
    df=pd.read_csv(ROOT / "canon.csv")
    tradition=st.selectbox("Tradition", ["All", "Catholic", "Eastern Orthodox", "Ethiopian Orthodox", "Syriac"], key="canon_tradition")
    if tradition != "All": df=df[df.Traditions.str.contains(tradition, regex=False)]
    st.dataframe(df, hide_index=True, use_container_width=True)
    if not df.empty:
        title=st.selectbox("Inspect a writing", df.Writing.tolist(), key="canon_title")
        for key,value in df[df.Writing==title].iloc[0].items(): st.write(f"**{key}:** {value}")
    from jewish_roots import jewish_roots_panel
    jewish_roots_panel("canon_christendom", initial=2)
    from source_visuals import visual_sources, CANON_IDS
    visual_sources("canon_christendom_sources", ids=CANON_IDS)
    from reviewed_visual_studies import reviewed_visual_panel
    reviewed_visual_panel("canon_christendom_review", ("testimony",))
    st.markdown("Research starting points: [Dead Sea Scrolls Digital Library](https://www.deadseascrolls.org.il/) · [British Library](https://www.bl.uk/) · [Digital Vatican Library](https://digi.vatlib.it/)")

