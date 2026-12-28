from view_only import view_chart
import streamlit as st
import plotly.graph_objects as go

# Hand-drawn regional approximations, not surveyed historical borders.
REGIONS=[
("Cassander","#d87b69",[(20,39),(22,42),(26,41),(26,39),(24,37),(22,36),(20,39)]),
("Lysimachus","#a68bd4",[(26,39),(26,43),(29,44),(32,41),(36,41),(36,37),(30,36),(26,39)]),
("Seleucus","#649fd8",[(36,37),(36,41),(45,40),(51,37),(60,38),(68,36),(73,32),(70,25),(62,25),(56,27),(49,29),(43,30),(39,32),(36,37)]),
("Ptolemy","#77b887",[(25,31),(30,32),(34,32),(36,34),(36,37),(39,32),(35,29),(33,25),(32,22),(25,22),(25,31)])]
def territory(fig,name,color,coords):
    fig.add_trace(go.Scattergeo(lon=[p[0] for p in coords],lat=[p[1] for p in coords],mode="lines",fill="toself",fillcolor=color,line=dict(color=color,width=1),name=name,hoverinfo="name"))
def base(fig,lon=40,lat=30):
    fig.update_geos(projection_type="orthographic",projection_rotation=dict(lon=lon,lat=lat),showland=True,landcolor="#a5ac96",showocean=True,oceancolor="#163b52",showcountries=False,showcoastlines=True,bgcolor="#0a1725")
    fig.update_layout(height=620,margin=dict(l=0,r=0,t=0,b=0),paper_bgcolor="#0a1725",font_color="#eee4ce",legend=dict(orientation="h"),dragmode="pan")
UNITED_EMPIRE = "United empire — 323 BCE"
SUCCESSOR_KINGDOMS = "Four successor kingdoms — schematic later configuration"
SUCCESSOR_OVERVIEW = "All successor kingdoms"
SUCCESSOR_FOCUS = {
    "Cassander": (22.5, 39),
    "Lysimachus": (30, 40),
    "Seleucus": (49, 35),
    "Ptolemy": (29, 27),
}


def _legacy_alexander_panel():
    st.subheader("Alexander and the successor kingdoms")
    era = st.radio("Historical territory layer", [UNITED_EMPIRE, SUCCESSOR_KINGDOMS],
                   horizontal=True, key="alexander_era")
    manuscripts = st.checkbox("Show additional writings and manuscript locations", value=True,
                              key="alexander_manuscripts")
    fig = go.Figure()
    center = (40, 30)
    focus = "Alexander"
    if era == UNITED_EMPIRE:
        territory(fig,"Alexander — approximate extent","#d3a64f",[(20,39),(22,42),(26,43),(29,44),(32,41),(45,40),(51,37),(60,38),(68,36),(73,32),(70,25),(62,25),(56,27),(49,29),(43,30),(39,32),(35,29),(33,25),(32,22),(25,22),(25,31),(30,32),(34,32),(36,37),(30,36),(26,39),(24,37),(22,36),(20,39)])
    else:
        focus = st.radio("Focus a successor kingdom", [SUCCESSOR_OVERVIEW, *SUCCESSOR_FOCUS],
                         horizontal=True, key="alexander_successor")
        center = SUCCESSOR_FOCUS.get(focus, center)
        for name, color, coordinates in REGIONS:
            territory(fig, name, color, coordinates)
            if name == focus:
                fig.data[-1].line.update(color="#ffe8ad", width=3)
    if manuscripts:
        import pandas as pd
        from pathlib import Path
        catalog=pd.read_csv(Path(__file__).with_name("writing_catalog.csv"),sep="|")
        catalog=catalog[catalog.Department=="Jewish"]
        choice=st.selectbox("Highlight an ancient writing",["All ancient writings"]+catalog.Writing.tolist(),key="alexander_writing")
        locations=[
            ("Greek translation tradition","Alexandria",31.2,29.92,"Translation","#c084fc"),
            ("Sirach","Qumran",31.74,35.46,"Manuscript discovery","#4ade80"),
            ("1 Enoch","Qumran",31.74,35.46,"Manuscript discovery","#4ade80"),
            ("Jubilees","Qumran",31.74,35.46,"Manuscript discovery","#4ade80"),
            ("1 Maccabees","Jerusalem",31.78,35.23,"Narrative setting","#e8c98d"),
            ("2 Maccabees","Jerusalem",31.78,35.23,"Narrative setting","#e8c98d"),
            ("Sirach","Jerusalem",31.78,35.23,"Probable composition context","#60a5fa")]
        if choice!="All ancient writings":
            for label,value in catalog[catalog.Writing==choice].iloc[0].items():
                if label not in ("Department","Writing"):
                    st.write(f"**{label}:** {value}")
            locations=[p for p in locations if p[0]==choice]
        if not locations:
            st.info("No sufficiently established location in this preliminary catalog.")
        for kind in dict.fromkeys(p[4] for p in locations):
            group=[p for p in locations if p[4]==kind]
            fig.add_trace(go.Scattergeo(lat=[p[2] for p in group],lon=[p[3] for p in group],text=[p[0]+" — "+p[1]+" — "+kind for p in group],mode="markers",marker=dict(size=12,color=group[0][5],line=dict(color="white",width=1)),name=kind,hovertemplate="%{text}<extra></extra>"))
        st.caption("Writing locations may postdate the displayed empire. Markers are preliminary historical associations, not evidence of simultaneous events.")
    base(fig, *center)
    if era == SUCCESSOR_KINGDOMS:
        names = [name for name, _, _ in REGIONS]
        fig.add_trace(go.Scattergeo(
            lon=[SUCCESSOR_FOCUS[name][0] for name in names],
            lat=[SUCCESSOR_FOCUS[name][1] for name in names],
            customdata=names, text=names, mode="markers",
            marker=dict(size=[19 if name == focus else 13 for name in names],
                        color=[color for _, color, _ in REGIONS],
                        line=dict(color="#fff1c5", width=2)),
            hovertemplate="%{text}<extra>Select kingdom</extra>", showlegend=False,
        ))
        fig.update_layout(clickmode="event+select", uirevision=focus)

        def choose_from_globe():
            event = st.session_state.get("alexander_spherical", {})
            points = event.get("selection", {}).get("points", [])
            if points:
                kingdom = points[-1].get("customdata")
                if kingdom in SUCCESSOR_FOCUS:
                    st.session_state["alexander_successor"] = kingdom

        view_chart(fig, use_container_width=True, key="alexander_spherical",
                        on_select=choose_from_globe, selection_mode="points")
        st.caption("Select a kingdom marker to center the globe and highlight its territory.")
    else:
        view_chart(fig, use_container_width=True, key="alexander_united_globe")
    st.warning("Territories are hand-drawn schematic approximations, not verified historical boundaries. Successor kingdoms emerged through decades of conflict; the four-color view is not a simultaneous division in 323 BCE.")
    st.caption("Daniel 8:20–22; 11:3–4. Manuscript discovery and narrative setting do not establish composition location.")
    with st.expander("Additional writings and historical context"):
        from additional_writings import additional_map
        additional_map()


def alexander_panel():
    """Primary synchronized chronology; retain the previous atlas as an optional view."""
    from network_language import translate
    from hellenistic_timeline import hellenistic_panel, translator
    locale=st.query_params.get("lang",st.session_state.get("ns_network_language","en"))
    tr=translator(locale,translate)
    hellenistic_panel("alexander_chronology")
    if st.toggle(tr("Show original empire comparison"),value=False,key="alexander_legacy_overview"):
        _legacy_alexander_panel()
