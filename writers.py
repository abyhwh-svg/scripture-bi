from pathlib import Path
import pandas as pd
import streamlit as st

def writers_panel():
    root = Path(__file__).parent
    profiles = pd.read_csv(root / "writers.csv").fillna("")
    books = pd.read_csv(root / "bible_books_combined.csv").fillna("")
    st.caption("Scripture-based profiles: 40 named or collective entries, not a verified count of individual authors. Attributions follow the primary book table; uncertainty is noted. Psalm contributors are listed separately.")
    name = st.selectbox("Choose a writer or contributor", profiles.Writer.tolist(), key="writer_profile")
    p = profiles.loc[profiles.Writer == name].iloc[0]
    for field in profiles.columns[1:]:
        st.markdown(f"**{field}:** {p[field]}")
    matched = books[books["Writer(s)"].apply(lambda x: name in [s.strip() for s in x.split(";")] or (x == "David and others" and name in ["David", "Asaph", "Sons of Korah", "Heman", "Ethan", "Moses", "Solomon"]))]
    st.markdown("**Associated books and recorded writing chronology**")
    st.dataframe(matched[["Book Name", "Scripture Division", "Place Written", "Writing Completed (BCE/CE by division)", "Time Covered"]], hide_index=True)
    st.caption("Completion dates are not necessarily the beginning of writing activity; unknown durations are not inferred.")
    st.download_button("Download writer profiles", (root / "writers.csv").read_bytes(), "writers.csv", "text/csv")
