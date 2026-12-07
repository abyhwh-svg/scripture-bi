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
def alexander_panel():
    st.subheader("Alexander and the successor kingdoms")
    era=st.radio("Historical territory layer",["United empire — 323 BCE","Four successor kingdoms — schematic later configuration"],horizontal=True,key="alexander_era")
    manuscripts=st.checkbox("Show additional writings and manuscript locations",value=True,key="alexander_manuscripts")
    fig=go.Figure()
    if era.startswith("United"):
        territory(fig,"Alexander — approximate extent","#d3a64f",[(20,39),(22,42),(26,43),(29,44),(32,41),(45,40),(51,37),(60,38),(68,36),(73,32),(70,25),(62,25),(56,27),(49,29),(43,30),(39,32),(35,29),(33,25),(32,22),(25,22),(25,31),(30,32),(34,32),(36,37),(30,36),(26,39),(24,37),(22,36),(20,39)])
    else:
        for name,color,coords in REGIONS:
            territory(fig,name,color,coords)
    if manuscripts:
        fig.add_trace(go.Scattergeo(lon=[29.92,35.46,35.46,35.23],lat=[31.2,31.74,31.74,31.78],text=["Alexandria — Greek translation tradition","Qumran — Sirach fragments","Qumran — Enoch and Jubilees fragments","Jerusalem — Maccabean historical setting"],mode="markers",marker=dict(size=10,color=["#c084fc","#4ade80","#4ade80","#e8c98d"]),name="Writings and historical context",hovertemplate="%{text}<extra></extra>"))
    base(fig)
    st.plotly_chart(fig,use_container_width=True,key="alexander_spherical")
    st.warning("Territories are hand-drawn schematic approximations, not verified historical boundaries. Successor kingdoms emerged through decades of conflict; the four-color view is not a simultaneous division in 323 BCE.")
    st.caption("Daniel 8:20–22; 11:3–4. Manuscript discovery and narrative setting do not establish composition location.")
    with st.expander("Additional writings and historical context"):
        from additional_writings import additional_map
        additional_map()
