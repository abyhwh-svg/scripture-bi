from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.graph_objects as go
ROOT=Path(__file__).parent
TOPICS={'1914':'Kingdom, resurrection and restoration','Babylon':'Literal and symbolic Babylon','World powers':'Nebuchadnezzar and Alexander'}
COLORS={'1914':'#b99b60','Babylon':'#a78bfa','World powers':'#60a5fa'}
def prophecy_panel():
    st.header('Prophecy and fulfillment')
    st.info('Context determines meaning: examine surrounding verses, language, audience, history and related passages. Distinguish explicit explanations from interpretive applications.')
    if st.button('Jesus Christ — the promised Messiah', key='messiah_topic', use_container_width=True):
        st.session_state.prophecy_topic='Messiah'
    if st.button("King of the north and king of the south",key="geopolitical_topic",use_container_width=True):
        st.session_state.prophecy_topic="Geopolitics"
    if 'prophecy_topic' not in st.session_state: st.session_state.prophecy_topic='1914'
    for col,(key,desc) in zip(st.columns(3),TOPICS.items()):
        with col:
            st.markdown(f'<div style="border:2px solid {COLORS[key]};border-radius:50%;width:110px;height:110px;margin:auto;display:flex;align-items:center;justify-content:center;text-align:center;color:{COLORS[key]};font-weight:bold">{key}</div>',unsafe_allow_html=True)
            if st.button(key,key='prophecy_'+key,use_container_width=True): st.session_state.prophecy_topic=key
            st.caption(desc)
    topic=st.session_state.prophecy_topic
    if topic == 'Messiah':
        from messiah_research import messiah_panel
        messiah_panel()
        return
    if topic == 'Geopolitics':
        from geopolitical_prophecy import geopolitical_panel
        geopolitical_panel()
        return
    data=pd.read_csv(ROOT/'prophecy.csv',keep_default_na=False)
    rows=data[data.topic==topic]
    st.subheader(TOPICS[topic])
    left,center,right=st.columns([1,2,1.2])
    with left:
        st.markdown('**Vertical timeline**')
        for r in rows.itertuples():
            st.markdown(f'**{r.period}**  \n{r.subject}')
            st.caption(r.kind)
    with center:
        st.markdown('**Scripture connections**')
        for r in rows.itertuples():
            with st.expander(r.subject+' — '+r.reference):
                st.write(r.context)
                st.caption(r.kind)
                st.write(r.application)
        st.download_button('Download this research CSV',rows.to_csv(index=False),'prophecy.csv','text/csv',key='prophecy_download')
    with right:
        if topic in ('1914','World powers'):
            st.markdown('**Daniel 2 — world powers**')
            if (ROOT/'kingdoms.svg').exists():
                st.image(str(ROOT/'kingdoms.svg'),use_container_width=True)
            else:
                st.write('Gold — Babylon; silver — Medo-Persia; copper — Greece; iron — Rome; iron and clay — Anglo-American power.')
            st.caption('Identifications follow Jehovah’s Witness interpretation.')
        else:
            st.markdown('**Historical Babylon**')
        pts= {'1914':[(31.78,35.23,'Jerusalem'),(32.54,44.42,'Babylon')],'Babylon':[(32.54,44.42,'Babylon, Iraq'),(30.20,52.89,'Pasargadae, Iran')],'World powers':[(32.54,44.42,'Babylon'),(40.76,22.52,'Pella'),(29.93,52.89,'Persepolis')]}[topic]
        fig=go.Figure(go.Scattergeo(lat=[p[0] for p in pts],lon=[p[1] for p in pts],text=[p[2] for p in pts],mode='markers+text',textposition='top center'))
        fig.update_geos(projection_type='orthographic',projection_rotation_lon=38,projection_rotation_lat=32,showland=True)
        fig.update_layout(height=260,margin=dict(l=0,r=0,t=0,b=0))
        st.plotly_chart(fig,use_container_width=True,key='prophecy_map')
        st.caption('Locations are historical context, not locations of symbolic or heavenly events.')
        st.write('Related research: '+{'1914':'Context and authorship; comparative canon','Babylon':'Isaiah; Nabonidus Chronicle; Cyrus Cylinder; Great Isaiah Scroll','World powers':'Josephus, Antiquities 11.8; comparative canon and Hellenistic history'}[topic])
