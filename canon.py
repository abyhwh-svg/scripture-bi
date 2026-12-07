import pandas as pd
import streamlit as st
from pathlib import Path
ROOT=Path(__file__).parent

def canon_panel():
    from additional_writings import additional_departments
    selected=additional_departments()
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
        st.download_button("Download terminology glossary", glossary.to_csv(index=False).encode("utf-8-sig"), "glossary.csv", "text/csv", key="glossary_download")

    st.caption("Separate from the primary 66-book collection. Preliminary research catalog; dates and memberships require individual source verification. Traditions vary by edition and jurisdiction.")
    df=pd.read_csv(ROOT / "canon.csv")
    tradition=st.selectbox("Tradition", ["All", "Catholic", "Eastern Orthodox", "Ethiopian Orthodox", "Syriac"], key="canon_tradition")
    if tradition != "All": df=df[df.Traditions.str.contains(tradition, regex=False)]
    st.dataframe(df, hide_index=True, use_container_width=True)
    if not df.empty:
        title=st.selectbox("Inspect a writing", df.Writing.tolist(), key="canon_title")
        for key,value in df[df.Writing==title].iloc[0].items(): st.write(f"**{key}:** {value}")
    st.subheader("Political and manuscript context")
    st.table(pd.DataFrame([("336–323 BCE", "Alexander's reign; Daniel 8:20–22 in traditional interpretation"),("After 323 BCE", "Successor kingdoms and Hellenistic expansion"),("3rd century BCE onward", "Greek translation of Hebrew scriptures"),("167–160 BCE", "Maccabean revolt"),("63 BCE", "Roman intervention in Judea"),("325 CE", "Nicaea: doctrinal council, not a biblical canon decision"),("393–419 CE", "Hippo and Carthage regional canon decisions")],columns=["Period","Context"]))
    st.write("Research hypothesis: political settings may have influenced the Greek expansions of Daniel and Esther. A common motive has not been established.")
    st.subheader("Divine name in manuscript history")
    st.table(pd.DataFrame([("Papyrus Fouad 266","1st century BCE","Hebrew divine name within Greek Deuteronomy"),("8HevXIIgr","Around turn of era","Paleo-Hebrew divine name within Greek Minor Prophets"),("P.Oxy. 3522","1st century CE, approximate","Hebrew divine name in Greek Job"),("Later Greek codices","4th century CE onward","Greek titles such as Kyrios"),("Emphatic Diaglott","1864","Benjamin Wilson; Greek-English Christian Scriptures, Jehovah in selected passages")],columns=["Witness","Date","Evidence"]))
    st.caption("Surviving fragments establish variation in transmission, not a uniform practice across every original Greek translation.")
    st.markdown("Research starting points: [Dead Sea Scrolls Digital Library](https://www.deadseascrolls.org.il/) · [British Library](https://www.bl.uk/) · [Digital Vatican Library](https://digi.vatlib.it/)")
    st.download_button("Download comparative catalog",df.to_csv(index=False).encode("utf-8-sig"),"canon_catalog.csv","text/csv")
