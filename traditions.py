from pathlib import Path
import pandas as pd
import streamlit as st
ROOT=Path(__file__).parent

def traditions_panel():
    st.subheader("Apostasy and religious traditions")
    st.info("Context determines meaning. Distinguish scriptural statements, historical documentation and denominational interpretations.")
    st.caption("Preliminary comparative research. Dates indicate documented developments, not necessarily first origins. Source leads have not yet been individually verified.")
    df=pd.read_csv(ROOT/"traditions.csv",keep_default_na=False)
    categories=st.multiselect("Research categories",sorted(df.category.unique()),key="trad_categories")
    query=st.text_input("Search traditions, scriptures or historical periods",key="trad_search").strip().casefold()
    if categories: df=df[df.category.isin(categories)]
    if query: df=df[df.apply(lambda row: query in " ".join(map(str,row)).casefold(),axis=1)]
    st.write(f"{len(df)} matching research records")
    for r in df.itertuples():
        with st.expander(r.subject+" — "+r.period):
            st.write("**Historical environment:** "+r.environment)
            st.write("**Communities:** "+r.communities)
            st.write("**Scripture:** "+r.scripture)
            st.write("**Context:** "+r.context)
            st.write("**Comparative interpretation:** "+r.interpretation)
            st.caption("Source lead (verification pending): "+r.source_lead)
    st.download_button("Download filtered traditions CSV",df.to_csv(index=False).encode("utf-8-sig"),"traditions.csv","text/csv",key="trad_download")
    st.caption("Related research: 1914 and wheat/weeds in Prophecy; additional writings and councils in Comparative canon; literal and symbolic meanings in Context.")
