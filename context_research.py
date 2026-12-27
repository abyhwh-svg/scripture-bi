from pathlib import Path
import pandas as pd
import streamlit as st
ROOT=Path(__file__).parent

def context_panel():
    st.markdown('**Context determines meaning.** Examine surrounding verses, language, historical setting, writer, audience and related accounts.')
    data=pd.read_csv(ROOT/'context.csv')
    subject=st.selectbox('Compare literal and symbolic usage',data.Subject.tolist(),key='context_subject')
    r=data.loc[data.Subject==subject].iloc[0]
    a,b=st.columns(2)
    for col,prefix in [(a,'Literal'),(b,'Other')]:
        with col:
            st.markdown('**'+r[prefix+' type']+'**')
            st.write(r[prefix+' reference'])
            st.write(r[prefix+' context'])
    st.caption('A passage may contain literal events and symbolic imagery together. Explicit textual explanations are distinguished from further interpretations.')

    from revelation_speakers import revelation_study
    with st.expander("Revelation — contextual speaker identification", expanded=False):
        revelation_study("context_revelation")

    from conduct_study import conduct_study
    with st.expander("Christian conduct — evidence and sound reasoning", expanded=False):
        conduct_study("context_conduct",initial=3)

def authorship_panel():
    data=pd.read_csv(ROOT/'authorship.csv')
    names=st.multiselect('Filter writers',sorted(data.Writer.unique()),key='authorship_filter')
    st.dataframe(data[data.Writer.isin(names)] if names else data,hide_index=True)
    st.caption('Biblical cross-references are primary textual evidence; external manuscript and historical verification is a separate research step.')
    from jewish_roots import jewish_roots_panel
    jewish_roots_panel("context_authorship", initial=1)
