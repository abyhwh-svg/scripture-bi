from view_only import view_chart
from network_language import translate as t
from geopolitical_localization import locale, tr as geopolitical_tr
from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.graph_objects as go
ROOT=Path(__file__).parent
TOPICS={'1914':'Kingdom, resurrection and restoration','Babylon':'Literal and symbolic Babylon','World powers':'Nebuchadnezzar and Alexander'}
COLORS={'1914':'#b99b60','Babylon':'#a78bfa','World powers':'#60a5fa'}
def prophecy_panel():
    from network_language import TRANSLATIONS
    from scripture_ui_locale import register
    register(TRANSLATIONS)
    st.header(t('Prophecy and fulfillment'))
    st.info(t('Context determines meaning: examine surrounding verses, language, audience, history and related passages. Distinguish explicit explanations from interpretive applications.'))
    subjects = {"Babylon":"Babylon — literal and symbolic","Future":"Future of Earth","Alexander":"Alexander — Daniel 8","Woman":"Woman and offspring — Genesis 3:15","1914":"Daniel 2 — Succession of world powers","Geopolitics":"King of the north and south","Messiah":"Jesus Christ — the promised Messiah"}
    def subject_label(key):
        # Reuse the Daniel 11 catalog for its menu button and page title, not
        # a separate untranslated network string. Keep canonical navigation keys.
        if key == "Geopolitics" and locale() != "en":
            return geopolitical_tr("King of the north and king of the south")
        return t(subjects[key])
    topic=st.session_state.get("prophecy_topic")
    if topic not in subjects:
        from prophecy_art import entrance_style
        st.markdown(entrance_style(ROOT), unsafe_allow_html=True)
        from globe import globe
        left,center,right=st.columns([1,2,1])
        for col,keys in [(left,["Babylon","Alexander","1914"]),(right,["Future","Woman","Geopolitics"])]:
            with col:
                for key in keys:
                    if st.button(subject_label(key),key="subject_"+key,use_container_width=True):
                        st.session_state.prophecy_topic=key
                        st.rerun()
        with center:
            globe(points=[],lat=32,lon=34,zoom=1)
            if st.button(t(subjects["Messiah"]),key="subject_Messiah",type="primary",use_container_width=True):
                st.session_state.prophecy_topic="Messiah"
                st.rerun()
        return
    if st.button(t("← RETURN TO BIBLE PROPHECY"),type="primary",use_container_width=True):
        st.session_state.prophecy_topic=None
        st.rerun()
    st.title(subject_label(topic))
    if topic == "Future":
        from future_of_earth import future_of_earth_panel
        from geopolitical_prophecy import geopolitical_panel

        future_of_earth_panel(ROOT / "assets" / "prophecy" / "Future.jpg")
        st.divider()
        geopolitical_panel()
        return
    if topic == "Woman":
        from woman_offspring import woman_offspring_panel
        woman_offspring_panel(ROOT / "assets" / "prophecy" / "Woman.jpg")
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
        geopolitical_panel(synchronized_history=True)
        return
    if topic == "1914":
        from testament_study import testament_panel
        testament_panel()
        from babylon_captures import babylon_captures_panel
        babylon_captures_panel(key="prophecy_1914_captures")
        from isaiah_cyrus_study import isaiah_cyrus_panel, original_chart_panel
        isaiah_cyrus_panel(key="prophecy_1914_cyrus")
        original_chart_panel()
        from photodrama_study import photodrama_study
        photodrama_study()
        from book_study import exile_study
        exile_study()
    data=pd.read_csv(ROOT/'prophecy.csv',keep_default_na=False)
    rows=data[data.topic==topic]
    st.subheader(t(TOPICS[topic]))
    left,center,right=st.columns([1,2,1.2])
    if topic == "Babylon":
        from babylon_prophecy import babylon_timeline_globe
        from archaeology_photos import BABYLON_ARCHIVE_URL, site_photo
        babylon_timeline_globe(rows, left, center)
        with center:
            site_photo("babylon")
            st.link_button(t("View Babylon in the Archaeology archive"), BABYLON_ARCHIVE_URL)
    else:
        with left:
            st.markdown('**'+t('Vertical timeline')+'**')
            for r in rows.itertuples():
                st.markdown(f'**{t(r.period)}**  \n{t(r.subject)}')
                st.caption(t(r.kind))
    with center:
        st.markdown('**'+t('Scripture connections')+'**')
        for r in rows.itertuples():
            with st.expander(t(r.subject)+' — '+r.reference):
                st.write(t(r.context))
                st.caption(t(r.kind))
                st.write(t(r.application))
    with right:
        if topic in ('1914','World powers','Babylon'):
            st.markdown('**'+t('Daniel 2 — world powers')+'**')
            if (ROOT/'kingdoms.svg').exists():
                st.image(str(ROOT/'kingdoms.svg'),use_container_width=True)
            else:
                st.write(t('Gold — Babylon; silver — Medo-Persia; copper — Greece; iron — Rome; iron and clay — Anglo-American power.'))
            st.caption(t('Identifications follow Jehovah’s Witness interpretation.'))
        else:
            st.markdown('**'+t('Historical Babylon')+'**')
        pts= {'1914':[(31.78,35.23,'Jerusalem'),(32.54,44.42,'Babylon')],'Babylon':[(32.54,44.42,'Babylon, Iraq'),(30.20,52.89,'Pasargadae, Iran')],'World powers':[(32.54,44.42,'Babylon'),(40.76,22.52,'Pella'),(29.93,52.89,'Persepolis')]}[topic]
        fig=go.Figure(go.Scattergeo(lat=[p[0] for p in pts],lon=[p[1] for p in pts],text=[t(p[2]) for p in pts],mode='markers+text',textposition='top center'))
        fig.update_geos(projection_type='orthographic',projection_rotation_lon=38,projection_rotation_lat=32,showland=True)
        fig.update_layout(height=260,margin=dict(l=0,r=0,t=0,b=0))
        if topic != 'Babylon':
            view_chart(fig,use_container_width=True,key='prophecy_map')
        st.caption(t('Locations are historical context, not locations of symbolic or heavenly events.'))
        st.write(t('Related research')+': '+t({'1914':'Context and authorship; comparative canon','Babylon':'Isaiah; Nabonidus Chronicle; Cyrus Cylinder; Great Isaiah Scroll','World powers':'Josephus, Antiquities 11.8; comparative canon and Hellenistic history'}[topic]))
    if topic == "Babylon":
        from babylon_captures import babylon_captures_panel
        st.divider()
        babylon_captures_panel(key="prophecy_babylon_captures")
        from isaiah_cyrus_study import isaiah_cyrus_panel
        isaiah_cyrus_panel(key="prophecy_babylon_cyrus")
        from jeremiah_study import jeremiah_study
        st.divider()
        jeremiah_study("prophecy_babylon")
        from ezekiel_study import ezekiel_study
        st.divider()
        ezekiel_study("prophecy_babylon")

    if topic in ("World powers", "1914"):
        from daniel_study import daniel_study
        from historical_globes import SUCCESSOR_KINGDOMS
        linked = (
            st.session_state.get("alexander_successor")
            if topic == "World powers" and st.session_state.get("alexander_legacy_overview", False)
            and st.session_state.get("alexander_era") == SUCCESSOR_KINGDOMS
            else None
        )
        st.divider()
        daniel_study("prophecy_alexander" if topic == "World powers" else "prophecy_daniel",
                     initial_vision=8 if topic == "World powers" else 2, linked_successor=linked)
