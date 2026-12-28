from view_only import view_chart
from network_language import translate as t
import base64
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components
import plotly.graph_objects as go
from historical_globes import base, territory

POWERS = [
    ("Babylon","Gold","Winged lion","Daniel 2:32, 38; 7:4",44,32,"Jerusalem destroyed; exile in Babylon.",[(35,31),(35,35),(39,37),(44,36),(48,31),(43,30),(35,31)],"#cba64c"),
    ("Medo-Persia","Silver","Bear and ram","Daniel 7:5; 8:20",53,32,"Babylon conquered in 539 BCE; Jewish exiles permitted to return.",[(26,30),(30,40),(48,43),(67,37),(72,27),(48,24),(26,30)],"#b6bec8"),
    ("Greece","Copper","Four-headed leopard and goat","Daniel 7:6; 8:21–22",35,35,"Persia defeated in 331 BCE; successor kingdoms influenced Judea.",[(20,39),(29,44),(45,40),(73,32),(70,25),(35,29),(25,22),(20,39)],"#b77b46"),
    ("Rome","Iron","Fourth beast","Daniel 7:7",15,38,"Roman control of Judea from 63 BCE; Jesus and early Christians lived under Roman rule.",[(-9,36),(-5,52),(20,48),(35,40),(36,31),(15,30),(-9,36)],"#717b88"),
    ("Anglo-American","Iron and clay","Two-horned beast","Revelation 13:11–15",-85,40,"Modern world power in Jehovah’s Witness interpretation.",[],"#998477"),
]

BEAST_MOTIFS = {
    "Babylon": [[(1,3),(2,4),(4,4),(5,5),(6,5),(7,4),(6,3),(5,3),(5,1),(4,1),(4,3),(2,3),(2,1),(1,1),(1,3),(0,4),(0,5)],[(2,4),(1,7),(4,6),(5,4)],[(3,4),(3,6),(5,5)],[(6,4),(6.3,4.2)]],
    "Medo-Persia": [[(0,3),(1,4),(2,5),(4,5),(5,4),(6,5),(7,4),(7,3),(6,2),(6,0),(5,0),(5,2),(2,2),(2,0),(1,0),(1,2),(0,3)],[(5,4),(5,5.5),(6,5.5),(6,4.5)],[(6,3.8),(6.3,4)]],
    "Greece": [[(0,4),(1,5),(3,4),(5,4),(6,3),(6,1),(5,1),(5,3),(2,3),(2,1),(1,1),(1,3),(0,4)],[(2,4),(1,7),(4,6),(4,4)],[(4,4),(4,5),(3.5,6),(4.5,6),(5,5),(5,4)],[(5,4),(5,6),(6,7),(7,6),(6,5),(6,4)],[(3,4),(3,5),(2,6),(3,7),(4,6)],[(6,4),(7,5),(8,5),(8,4),(7,3),(6,4)],[(2.5,3.5),(2.7,3.7)],[(4,3.5),(4.2,3.7)]],
    "Rome": [[(0,3),(1,5),(2,4),(3,6),(4,4),(5,6),(6,4),(7,5),(8,3),(7,1),(6,2),(5,1),(4,2),(3,1),(2,2),(1,1),(0,3)],[(2,3),(3,2),(4,3),(5,2),(6,3)],[(2,4),(3,4)],[(5,4),(6,4)]],
    "Anglo-American": [[(0,3),(1,4),(2,4),(3,5),(4,4),(6,4),(7,3),(6,2),(6,0),(5,0),(5,2),(2,2),(2,0),(1,0),(1,2),(0,3)],[(3,5),(2,7),(4,6),(5,7),(4,5)]]
}

ROOT = Path(__file__).resolve().parent
statue_picker = components.declare_component(
    "daniel_statue", path=str(ROOT / "daniel_statue_component")
)


@st.cache_data
def _statue_art():
    path = ROOT / "assets" / "prophecy" / "daniel-statue.jpg"
    return "data:image/jpeg;base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def _add_beast_overlay(fig, power):
    p = next(p for p in POWERS if p[0] == power)
    ring = p[7] or [(-112,34),(-104,46),(-91,46),(-84,35),(-95,31),(-112,34)]
    _engrave_territory(fig, [{"geometry":{"type":"Polygon","coordinates":[ring]}}], power)

def _engrave_territory(fig, features, power):
    """Fit a symbolic line drawing to the largest polygon and clip every stroke."""
    from shapely.geometry import shape, LineString
    from shapely.ops import unary_union
    from shapely.affinity import scale, translate
    from shapely import make_valid
    polygons = []
    for feature in features:
        geom = make_valid(shape(feature["geometry"]))
        polygons.extend([geom] if geom.geom_type == "Polygon" else [g for g in getattr(geom,"geoms",[]) if g.geom_type == "Polygon"])
    if not polygons:
        return
    region = max(polygons, key=lambda g:g.area)
    x0,y0,x1,y1 = region.bounds
    center = region.representative_point()
    lines = [LineString(s) for s in BEAST_MOTIFS[power]]
    bounds = unary_union(lines).bounds
    factor = min((x1-x0)/(bounds[2]-bounds[0]),(y1-y0)/(bounds[3]-bounds[1]))*.65
    # Shrink the whole motif before clipping, preserving recognizable anatomy.
    def positioned(line, size):
        return translate(scale(line,xfact=size,yfact=size,origin=(0,0)),xoff=center.x-size*(bounds[0]+bounds[2])/2,yoff=center.y-size*(bounds[1]+bounds[3])/2)
    for _ in range(12):
        if all(region.covers(positioned(line,factor)) for line in lines):
            break
        factor *= .8
    for line in lines:
        line = translate(scale(line,xfact=factor,yfact=factor,origin=(0,0)),xoff=center.x-factor*(bounds[0]+bounds[2])/2,yoff=center.y-factor*(bounds[1]+bounds[3])/2)
        clipped = line if region.covers(line) else line.intersection(region)
        for segment in ([clipped] if clipped.geom_type=="LineString" else getattr(clipped,"geoms",[])):
            if segment.geom_type!="LineString" or segment.is_empty:
                continue
            xs,ys=segment.xy
            fig.add_trace(go.Scattergeo(lon=list(xs),lat=list(ys),mode="lines",line=dict(color="rgba(255,239,195,0.65)",width=2.5),hoverinfo="skip",showlegend=False))

def world_power_panel(inside_expander=False):
    st.subheader(t("Daniel 2:30–44 — World powers"))
    st.caption(t("Tap or click a metal on the statue to see its kingdom on the globe."))
    names = [power[0] for power in POWERS]
    labels = {power[0]: f"{t(power[1])} — {t(power[0])}" for power in POWERS}
    if st.session_state.get("daniel_metal") not in names:
        st.session_state["daniel_metal"] = names[0]

    def choose_kingdom(kingdom):
        if kingdom in names:
            st.session_state["daniel_metal"] = kingdom

    def choose_from_globe():
        event = st.session_state.get("daniel_power_picker", {})
        points = event.get("selection", {}).get("points", [])
        if points:
            choose_kingdom(points[-1].get("customdata"))

    def choose_from_radio():
        choose_kingdom(st.session_state["daniel_metal_radio"])

    left, right = st.columns([2, 3], gap="large")
    selected = st.session_state["daniel_metal"]
    with left:
        event = statue_picker(art=_statue_art(), selected=selected, labels=labels, motifs=BEAST_MOTIFS, title=t("Daniel 2 statue"), locale=st.query_params.get("lang", "en"), key="daniel_statue_picker")
        if event and event["event"] != st.session_state.get("daniel_statue_event"):
            st.session_state["daniel_statue_event"] = event["event"]
            choose_kingdom(event["kingdom"])
            st.rerun()
        st.session_state["daniel_metal_radio"] = selected
        st.radio(t("Select a statue metal"), names, key="daniel_metal_radio",
                 format_func=labels.__getitem__, on_change=choose_from_radio)
    p = next(p for p in POWERS if p[0]==selected)
    with right:
        fig = go.Figure()
        lon = p[4]
        if p[7]:
            territory(fig,t(p[0]),p[8],p[7])
        else:
            location = st.radio(t("Globe focus"),["United States","Britain"],format_func=t,horizontal=True,key="daniel_atlantic")
            lon = -95 if location=="United States" else -2
            fig.add_trace(go.Choropleth(locations=["USA","GBR"],locationmode="ISO-3",z=[1,1],colorscale=[[0,p[8]],[1,p[8]]],showscale=False))
        if selected != "Anglo-American" or location == "United States":
            _add_beast_overlay(fig, selected)
        fig.add_trace(go.Scattergeo(lon=[v[4] for v in POWERS],lat=[v[5] for v in POWERS],
            customdata=names,text=[t(name) for name in names],mode="markers",marker=dict(size=[19 if name == selected else 13 for name in names],
                color=[v[8] for v in POWERS],line=dict(color="#fff1c5",width=2)),
            hovertemplate="%{text}<extra>"+t("Select kingdom")+"</extra>",showlegend=False))
        base(fig,lon,p[5])
        fig.update_layout(clickmode="event+select",uirevision=selected,transition=dict(duration=900,easing="cubic-in-out"))
        view_chart(fig,use_container_width=True,key="daniel_power_picker",on_select=choose_from_globe,selection_mode="points")
        st.caption(t("Select a kingdom marker on the globe or a metal on the statue."))
    st.markdown("**"+t(p[0])+" — "+t(p[1])+" — "+t(p[2])+"**")
    st.write(p[3])
    st.write(t(p[6]))
    st.caption(t("Ancient boundaries are schematic. Symbol correlations follow Jehovah’s Witness interpretation; the beasts occur in distinct visions."))
    st.divider()
    st.subheader(t("Explore the selected kingdom's historical territory"))
    st.caption(t("The statue selection determines which historical polity names are searched. The viewer loads the official open Cliopatria dataset on demand."))
    st.markdown("["+t("Cliopatria research paper")+"](https://www.nature.com/articles/s41597-025-04516-9) · ["+t("Official dataset repository")+"](https://github.com/Seshat-Global-History-Databank/cliopatria)")
    from historical_data import load_cliopatria, filter_cliopatria, CLIOPATRIA_ATTRIBUTION
    if st.button(t("Load official historical boundaries"),key="load_cliopatria_daniel"):
        with st.spinner(t("Downloading and preparing the historical polity dataset. The first download may take a little while.")):
            try:
                st.session_state["daniel_cliopatria"]=load_cliopatria()
                st.success(t("Official Cliopatria data loaded."))
            except Exception as exc:
                st.error(t("The official dataset could not be loaded:")+" "+str(exc))
    dataset=st.session_state.get("daniel_cliopatria")
    if dataset is not None:
        keyword_map={
            "Babylon":["babylon"],
            "Medo-Persia":["achaemenid","persian"],
            "Greece":["macedon","alexander","seleucid","ptolemaic","antigonid","lysimach"],
            "Rome":["roman empire","roman republic","rome"],
            "Anglo-American":["united kingdom","british empire","united states","united states of america"]
        }
        periods={
            "Babylon":(-626,-539,-560),
            "Medo-Persia":(-550,-330,-450),
            "Greece":(-336,-30,-323),
            "Rome":(-63,476,100),
            "Anglo-American":(1914,2024,2000)
        }
        first,last,default_year=periods[selected]
        if selected=="Greece":
            stage=st.radio(t("Greek historical stage"),["Alexander's empire","Successor kingdoms"],format_func=t,horizontal=True,key="daniel_greek_stage")
            if stage=="Alexander's empire":
                first,last,default_year=-336,-323,-323
                keyword_map["Greece"]=["macedon","alexander"]
            else:
                first,last,default_year=-322,-30,-300
                keyword_map["Greece"]=["macedon","seleucid","ptolemaic","antigonid","lysimach","cassander"]
        else:
            stage="main"
        year=st.slider(t("Historical year (BCE negative; CE positive)"),first,last,default_year,key="daniel_empire_year_"+selected+"_"+stage)
        st.caption(t("Exploration windows are selected historical periods, not exact prophetic reign dates."))
        visible=filter_cliopatria(dataset,year,keyword_map[selected])
        if visible:
            layer={"type":"FeatureCollection","features":visible}
            empire_fig=go.Figure(go.Choropleth(
                geojson=layer,locations=[feature["id"] for feature in visible],
                featureidkey="id",z=[1]*len(visible),
                colorscale=[[0,p[8]],[1,p[8]]],showscale=False,
                marker_line_color="#f5e6c5",marker_line_width=.8,
                customdata=[feature["properties"]["_display_name"] for feature in visible],
                hovertemplate="%{customdata}<extra>"+t(selected)+" "+t("historical polity")+"</extra>"))
            _engrave_territory(empire_fig, visible, selected)
            empire_fig.update_geos(projection_type="orthographic",
                projection_rotation=dict(lon=p[4],lat=p[5]),showland=True,
                landcolor="#929aa2",showocean=True,oceancolor="#142b44",
                showcountries=False,showcoastlines=True,coastlinecolor="#344354",
                showframe=False)
            empire_fig.update_layout(height=520,margin=dict(l=0,r=0,t=0,b=0),
                paper_bgcolor="#0a1725",font_color="#eee4ce")
            view_chart(empire_fig,use_container_width=True,key="statue_linked_historical_territory")
            st.caption(t("{count} matching polity polygons for {kingdom} in {year}. Historical boundaries are source reconstructions, not exact surveyed borders.").format(count=len(visible), kingdom=t(selected), year=year))
        else:
            st.info(t("No matching historical polity polygons were found for {kingdom} in {year}. Try a nearby year or inspect the source dataset's polity names.").format(kingdom=t(selected), year=year))
        st.caption(CLIOPATRIA_ATTRIBUTION)

    # Avoid nested Streamlit expanders inside the comparison disclosure.
    with (st.container() if inside_expander else st.expander(t("Literal and symbolic Jerusalem"))):
        if inside_expander:
            st.markdown("**"+t("Literal and symbolic Jerusalem")+"**")
        st.write("1 Chronicles 29:23; Luke 21:24; Galatians 4:26; Hebrews 12:22; Revelation 21:2. "+t("Distinguish Davidic Jerusalem, Jerusalem above, heavenly Jerusalem and New Jerusalem in their respective contexts."))
    with (st.container() if inside_expander else st.expander(t("International political organizations"))):
        if inside_expander:
            st.markdown("**"+t("International political organizations")+"**")
        st.write("Revelation 13:14–15; 17:8–11. "+t("Jehovah’s Witness interpretation associates the image of the beast with the League of Nations and United Nations."))
