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
    subjects = {"Babylon":"Babylon — literal and symbolic","Future":"Future of Earth","Alexander":"Alexander — Daniel 8","Woman":"Woman and offspring — Genesis 3:15","1914":"Daniel 2 — Succession of world powers","Geopolitics":"King of the north and south","Messiah":"Jesus Christ — the promised Messiah"}
    topic=st.session_state.get("prophecy_topic")
    if topic not in subjects:
        st.markdown("""<style>div[class*="st-key-subject_"] button {border-radius:50%; aspect-ratio:1; width:min(100%,150px); min-height:100px; border:2px solid #c9a568; color:#e8c98d; background:#152b3d; white-space:normal; margin:auto;} div[class*="st-key-subject_"] {text-align:center;} </style>""",unsafe_allow_html=True)
        from globe import globe
        left,center,right=st.columns([1,2,1])
        for col,keys in [(left,["Babylon","Alexander","1914"]),(right,["Future","Woman","Geopolitics"])]:
            with col:
                for key in keys:
                    if st.button(subjects[key],key="subject_"+key,use_container_width=True):
                        st.session_state.prophecy_topic=key
                        st.rerun()
        with center:
            globe(points=[],lat=32,lon=34,zoom=1)
            if st.button(subjects["Messiah"],key="subject_Messiah",type="primary",use_container_width=True):
                st.session_state.prophecy_topic="Messiah"
                st.rerun()
        return
    if st.button("← RETURN TO BIBLE PROPHECY",type="primary",use_container_width=True):
        st.session_state.prophecy_topic=None
        st.rerun()
    st.title(subjects[topic])
    if topic == "Future":
        from geopolitical_prophecy import geopolitical_panel
        geopolitical_panel()
        st.subheader("Future of Earth")
        st.write("Daniel 2:44; Psalm 37:29; Revelation 21:3–4 — Kingdom rule and restoration.")
        return
    if topic == "Woman":
        passages = {"Future":[("Daniel 2:44","God's Kingdom replaces human kingdoms"),("Psalm 37:29","The righteous live on earth"),("Revelation 21:3–4","Death and suffering removed")],"Woman":[("Genesis 3:15","Promise concerning the woman and offspring"),("Galatians 3:16, 29","Christ and those belonging to him"),("Revelation 12:1–17","Symbolic woman and opposition"),("Revelation 20:1–10","Final defeat of Satan")]}[topic]
        from globe import globe
        globe(points=[],lat=32,lon=34,zoom=1)
        for ref,description in passages:
            with st.expander(ref):
                st.write(description)
        st.caption("Interpretive overview; symbolic events are not assigned physical coordinates.")
        return
    if topic == "Alexander":
        from historical_globes import alexander_panel
        alexander_panel()
        topic="World powers"
    if topic == 'Messiah':
        from messiah_research import messiah_panel
        messiah_panel()
        return
    if topic == 'Geopolitics':
        from geopolitical_prophecy import geopolitical_panel
        geopolitical_panel()
        return
    if topic == "1914":
        from daniel_world_powers import world_power_panel
        world_power_panel()
    data=pd.read_csv(ROOT/'prophecy.csv',keep_default_na=False)
    rows=data[data.topic==topic]
    st.subheader(TOPICS[topic])
    left,center,right=st.columns([1,2,1.2])
    if topic == 'Babylon':
        with center:
            from historical_globes import base, territory
            historical=go.Figure()
            territory(historical,'Neo-Babylonian empire — schematic','#c9a568',[(35,31),(35,35),(39,37),(44,36),(48,31),(47,29),(43,30),(39,32),(35,31)])
            historical.add_trace(go.Scattergeo(lat=[32.54,31.78,36.36],lon=[44.42,35.23,43.15],text=['Babylon','Jerusalem','Nineveh'],mode='markers+text',textposition='top center',name='Historical locations'))
            base(historical,40,32)
            st.plotly_chart(historical,use_container_width=True,key='babylon_historical_globe')
            st.caption('Schematic territorial approximation, not a surveyed historical boundary.')
            st.markdown('**Daniel 2:44–45 — God’s Kingdom replaces human kingdoms.**')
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
        if topic in ('1914','World powers','Babylon'):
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
        if topic != 'Babylon':
            st.plotly_chart(fig,use_container_width=True,key='prophecy_map')
        st.caption('Locations are historical context, not locations of symbolic or heavenly events.')
        st.write('Related research: '+{'1914':'Context and authorship; comparative canon','Babylon':'Isaiah; Nabonidus Chronicle; Cyrus Cylinder; Great Isaiah Scroll','World powers':'Josephus, Antiquities 11.8; comparative canon and Hellenistic history'}[topic])
