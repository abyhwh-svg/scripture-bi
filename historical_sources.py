from pathlib import Path
import pandas as pd
import streamlit as st

def historical_sources_panel():
    st.caption("Context determines meaning. Distinguish composition, surviving copy, discovery and historical event. Preliminary catalog; portal links are research starting points, not verified item citations.")
    data = pd.read_csv(Path(__file__).parent / "historical_sources.csv", keep_default_na=False)
    categories = st.multiselect("Evidence types", sorted(data.category.unique()), default=sorted(data.category.unique()), key="source_types")
    query = st.text_input("Search historical sources or scripture", key="source_query")
    subset = data[data.category.isin(categories)]
    if query:
        subset = subset[subset.apply(lambda r: query.casefold() in " ".join(map(str,r)).casefold(), axis=1)]
    st.dataframe(subset, hide_index=True, use_container_width=True)
    if not subset.empty:
        idx = st.selectbox("Inspect historical record", subset.index.tolist(), format_func=lambda i: subset.loc[i,"name"]+" — "+subset.loc[i,"record"], key="source_detail")
        row = subset.loc[idx]
        st.write("**Scripture:** " + row.scripture)
        st.write("**Evidence and limitations:** " + row.evidence_and_limits)
        st.markdown("[Research portal](" + row.research_portal + ")")
    st.download_button("Download historical sources CSV", subset.to_csv(index=False).encode("utf-8-sig"), "historical_sources.csv", "text/csv", key="sources_download")
