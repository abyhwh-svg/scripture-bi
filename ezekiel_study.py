"""Study links for the December 21–27, 2026 reading of Ezekiel 7–8."""
import streamlit as st
from network_language import translate as t

WORKBOOK="https://www.jw.org/finder?srcid=jwlshare&wtlocale=E&prefer=lang&docid=202026408"
TOPICS={
    "Jehovah’s appointed time": ("Ezekiel 7:3–4, 10", "ezekiel/7", "The account describes judgment arriving at the appointed time despite the people’s failure to change. Witness practical application: use time wisely and respond to Scriptural counsel."),
    "Money and security": ("Ezekiel 7:19", "ezekiel/7", "The verse describes silver and gold as unable to rescue people in the day of judgment. The ancient context concerns Jerusalem; future applications in Witness publications are prophetic interpretation, not predictions established by a current financial headline."),
    "Worship in Jerusalem": ("Ezekiel 8:7–18", "ezekiel/8", "Ezekiel’s vision describes improper worship connected to the temple. Examine the context rather than assigning the vision to a modern event without scriptural support."),
    "Consider the outcome": ("Deuteronomy 32:29; Proverbs 27:11; Philippians 4:7", "deuteronomy/32", "The workbook connects Ezekiel’s warning with thinking ahead about choices, maintaining integrity, and considering the consequences of conduct."),
}

def ezekiel_study(key):
    st.subheader(t("Ezekiel 7–8 — judgment, worship and practical application"))
    st.caption(t("Related study source: Life and Ministry Meeting Workbook, December 21–27, 2026."))
    topic=st.selectbox(t("Explore a study theme"),list(TOPICS),key=f"{key}_ezekiel_theme",format_func=t)
    reference,path,detail=TOPICS[topic]
    st.markdown("**"+t(topic)+" — "+t(reference)+"**")
    st.write(t(detail))
    st.link_button(t("Read the Bible passage"),"https://www.jw.org/en/library/bible/study-bible/books/"+path+"/")
    st.link_button(t("Open the December 21–27 meeting workbook on JW.org"),WORKBOOK)
    st.caption(t("The original workbook is linked as a dated source; this is a brief research guide, not a replacement for its meeting material."))
