import streamlit as st
import plotly.graph_objects as go
import json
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

def _motif_svg(power, cx, cy, width, height):
    strokes = BEAST_MOTIFS[power]
    xs = [x for stroke in strokes for x,y in stroke]
    ys = [y for stroke in strokes for x,y in stroke]
    factor = min(width/(max(xs)-min(xs)), height/(max(ys)-min(ys)))
    return " ".join("M" + " L".join(
        f"{cx+(x-(min(xs)+max(xs))/2)*factor:.2f} {cy-(y-(min(ys)+max(ys))/2)*factor:.2f}"
        for x,y in stroke) for stroke in strokes)

def _interactive_statue(selected=None):
    # One continuous figure; animal silhouettes are etched into each reflective metal.
    parts = [
      ("Babylon","gold","M82 12 Q120 -2 158 12 L154 70 Q120 86 86 70Z","M93 42 Q106 20 126 31 L144 25 137 42 153 50 135 55 125 70 113 57 95 59Z M86 38 L67 27 81 48 91 53"),
      ("Medo-Persia","silver","M65 75 Q120 57 175 75 L194 135 Q120 158 46 135Z","M78 102 Q91 78 113 91 L129 105 151 96 165 113 147 128 115 126 96 133Z"),
      ("Greece","copper","M76 158 Q120 146 164 158 L153 220 Q120 235 87 220Z","M93 181 Q105 164 124 174 L141 168 151 183 140 194 123 190 112 207 98 198Z"),
      ("Rome","iron","M84 237 L116 235 L111 350 L78 350Z M124 235 L156 237 L162 350 L129 350Z","M88 262 L101 247 111 264 103 277 110 293 96 302 84 286Z"),
      ("Anglo-American","clay","M75 355 L112 355 L111 395 L48 395 L48 381Z M128 355 L165 355 L192 381 L192 395 L129 395Z","M64 374 L78 360 93 371 104 363 111 380 95 388 78 382Z")
    ]
    links=[]
    placements = {"Babylon":(120,40,55,49),"Medo-Persia":(120,108,92,48),"Greece":(120,190,65,49),"Rome":(98,290,27,68),"Anglo-American":(83,375,49,28)}
    for name,metal,path,animal in parts:
        animal = _motif_svg(name, *placements[name])
        links.append(f'<a href="?metal={name}" target="_top"><path d="{path}" fill="url(#{metal})" stroke="#f5e6c5" stroke-width="{4 if name == selected else 2.5}"/><path d="{animal}" fill="none" stroke="#27313b" stroke-opacity=".78" stroke-width="2.2"/><path d="{animal}" fill="none" stroke="#fff4d0" stroke-opacity=".48" stroke-width="1.1"/></a>')
    return """<svg viewBox="0 0 240 415" style="width:100%;max-height:620px" role="img" aria-label="Clickable Daniel 2 statue with engraved animal silhouettes">
    <defs>
    <linearGradient id="gold"><stop stop-color="#8c681d"/><stop offset=".48" stop-color="#ffe69a"/><stop offset="1" stop-color="#a77e2d"/></linearGradient>
    <linearGradient id="silver"><stop stop-color="#687481"/><stop offset=".48" stop-color="#f4f7fb"/><stop offset="1" stop-color="#9ca7b3"/></linearGradient>
    <linearGradient id="copper"><stop stop-color="#7b4023"/><stop offset=".5" stop-color="#e9b17d"/><stop offset="1" stop-color="#99562f"/></linearGradient>
    <linearGradient id="iron"><stop stop-color="#424b56"/><stop offset=".5" stop-color="#c5ccd3"/><stop offset="1" stop-color="#59636e"/></linearGradient>
    <linearGradient id="clay"><stop stop-color="#776a65"/><stop offset=".5" stop-color="#d4bba8"/><stop offset="1" stop-color="#86736d"/></linearGradient>
    </defs>""" + "".join(links) + """<text x="120" y="413" fill="currentColor" font-size="8" text-anchor="middle">SELECT A METAL SECTION</text></svg>"""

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

def world_power_panel():
    st.subheader("Daniel 2:30–44 — World powers")
    names = [p[0] for p in POWERS]
    if st.session_state.get("daniel_metal") not in names:
        st.session_state["daniel_metal"] = names[0]
    def choose_from_globe():
        event = st.session_state.get("daniel_power_picker", {})
        points = event.get("selection", {}).get("points", [])
        if points:
            value = points[-1].get("customdata")
            if isinstance(value, (list, tuple)):
                value = value[0]
            if value in names:
                st.session_state["daniel_metal"] = value
    left, right = st.columns([1,3],gap="large")
    def choose_from_statue():
        points = st.session_state.get("daniel_statue_picker", {}).get("selection", {}).get("points", [])
        if points:
            value = points[-1].get("customdata")
            if value in names:
                st.session_state["daniel_metal"] = value
    with left:
        import base64
        svg = _interactive_statue(st.session_state["daniel_metal"])
        svg = svg.replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ')
        import re
        svg = re.sub(r'<a href="[^"]+" target="_top">|</a>', '', svg)
        source = "data:image/svg+xml;base64," + base64.b64encode(svg.encode()).decode()
        statue = go.Figure()
        statue.add_layout_image(dict(source=source,x=0,y=415,sizex=240,sizey=415,xref="x",yref="y",sizing="stretch",layer="below"))
        # Transparent selectable points cover each metal region, not just its label.
        bands = [(86,154,345,400),(65,175,280,338),(82,158,195,255),(82,158,70,175),(55,185,20,55)]
        for name,(x0,x1,y0,y1) in zip(names,bands):
            coords=[(x,y) for x in range(x0,x1+1,12) for y in range(y0,y1+1,12)]
            statue.add_trace(go.Scatter(x=[v[0] for v in coords],y=[v[1] for v in coords],mode="markers",
                customdata=[name]*len(coords),marker=dict(size=24,color="rgba(255,230,160,0.015)"),
                hovertemplate=name+"<extra></extra>",showlegend=False))
        statue.update_xaxes(range=[0,240],visible=False,fixedrange=True)
        statue.update_yaxes(range=[0,415],visible=False,fixedrange=True,scaleanchor="x")
        statue.update_layout(height=620,margin=dict(l=0,r=0,t=0,b=0),paper_bgcolor="#0a1725",plot_bgcolor="#0a1725",clickmode="event+select",dragmode=False)
        st.plotly_chart(statue,use_container_width=True,key="daniel_statue_picker",on_select=choose_from_statue,selection_mode="points",config={"displayModeBar":False})
        st.radio("Select a statue metal", names, key="daniel_metal",
                 format_func=lambda name: next(p[1]+" — "+p[0] for p in POWERS if p[0]==name))
    selected=st.session_state["daniel_metal"]
    p = next(p for p in POWERS if p[0]==selected)
    with right:
        fig = go.Figure()
        lon = p[4]
        if p[7]:
            territory(fig,p[0],p[8],p[7])
        else:
            location = st.radio("Globe focus",["United States","Britain"],horizontal=True,key="daniel_atlantic")
            lon = -95 if location=="United States" else -2
            fig.add_trace(go.Choropleth(locations=["USA","GBR"],locationmode="ISO-3",z=[1,1],colorscale=[[0,p[8]],[1,p[8]]],showscale=False))
        if selected != "Anglo-American" or location == "United States":
            _add_beast_overlay(fig, selected)
        fig.add_trace(go.Scattergeo(lon=[v[4] for v in POWERS],lat=[v[5] for v in POWERS],
            customdata=names,text=names,mode="markers",marker=dict(size=13,color=[v[8] for v in POWERS],line=dict(color="#fff1c5",width=2)),
            hovertemplate="%{text}<extra>Select kingdom</extra>",showlegend=False))
        base(fig,lon,p[5])
        fig.update_layout(clickmode="event+select",uirevision=selected,transition=dict(duration=900,easing="cubic-in-out"))
        st.plotly_chart(fig,use_container_width=True,key="daniel_power_picker",on_select=choose_from_globe,selection_mode="points")
        st.caption("Select a kingdom marker on the globe or a metal in the statue controls.")
    st.markdown("**"+p[0]+" — "+p[1]+" — "+p[2]+"**")
    st.write(p[3])
    st.write(p[6])
    st.caption("Ancient boundaries are schematic. Symbol correlations follow Jehovah’s Witness interpretation; the beasts occur in distinct visions.")
    st.divider()
    st.subheader("Explore the selected kingdom's historical territory")
    st.caption("The statue selection determines which historical polity names are searched. The official open Cliopatria dataset is loaded on demand; uploaded GeoJSON remains available as an alternative.")
    st.markdown("[Cliopatria research paper](https://www.nature.com/articles/s41597-025-04516-9) · [Official dataset repository](https://github.com/Seshat-Global-History-Databank/cliopatria)")
    from historical_data import load_cliopatria, filter_cliopatria, CLIOPATRIA_ATTRIBUTION
    if st.button("Load official historical boundaries",key="load_cliopatria_daniel"):
        with st.spinner("Downloading and preparing the historical polity dataset. The first download may take a little while."):
            try:
                st.session_state["daniel_cliopatria"]=load_cliopatria()
                st.success("Official Cliopatria data loaded.")
            except Exception as exc:
                st.error("The official dataset could not be loaded: "+str(exc))
    historical_file=st.file_uploader("Or upload a GeoJSON file",type=["geojson","json"],key="daniel_empire_geojson")
    dataset=st.session_state.get("daniel_cliopatria")
    if historical_file is not None:
        try:
            uploaded=json.load(historical_file)
            if uploaded.get("type")=="FeatureCollection":
                dataset=uploaded
            else:
                st.error("Please upload a GeoJSON FeatureCollection.")
        except (json.JSONDecodeError,TypeError,ValueError) as exc:
            st.error("The uploaded GeoJSON could not be read: "+str(exc))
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
            stage=st.radio("Greek historical stage",["Alexander's empire","Successor kingdoms"],horizontal=True,key="daniel_greek_stage")
            if stage=="Alexander's empire":
                first,last,default_year=-336,-323,-323
                keyword_map["Greece"]=["macedon","alexander"]
            else:
                first,last,default_year=-322,-30,-300
                keyword_map["Greece"]=["macedon","seleucid","ptolemaic","antigonid","lysimach","cassander"]
        else:
            stage="main"
        year=st.slider("Historical year (BCE negative; CE positive)",first,last,default_year,key="daniel_empire_year_"+selected+"_"+stage)
        st.caption("Exploration windows are selected historical periods, not exact prophetic reign dates.")
        visible=filter_cliopatria(dataset,year,keyword_map[selected])
        if visible:
            layer={"type":"FeatureCollection","features":visible}
            empire_fig=go.Figure(go.Choropleth(
                geojson=layer,locations=[feature["id"] for feature in visible],
                featureidkey="id",z=[1]*len(visible),
                colorscale=[[0,p[8]],[1,p[8]]],showscale=False,
                marker_line_color="#f5e6c5",marker_line_width=.8,
                customdata=[feature["properties"]["_display_name"] for feature in visible],
                hovertemplate="%{customdata}<extra>"+selected+" historical polity</extra>"))
            _engrave_territory(empire_fig, visible, selected)
            empire_fig.update_geos(projection_type="orthographic",
                projection_rotation=dict(lon=p[4],lat=p[5]),showland=True,
                landcolor="#929aa2",showocean=True,oceancolor="#142b44",
                showcountries=False,showcoastlines=True,coastlinecolor="#344354",
                showframe=False)
            empire_fig.update_layout(height=520,margin=dict(l=0,r=0,t=0,b=0),
                paper_bgcolor="#0a1725",font_color="#eee4ce")
            st.plotly_chart(empire_fig,use_container_width=True,key="statue_linked_historical_territory")
            st.caption(str(len(visible))+" matching polity polygons for "+selected+" in "+str(year)+". Historical boundaries are source reconstructions, not exact surveyed borders.")
        else:
            st.info("No matching historical polity polygons were found for "+selected+" in "+str(year)+". Try a nearby year or inspect the source dataset's polity names.")
        st.caption(CLIOPATRIA_ATTRIBUTION)

    with st.expander("Literal and symbolic Jerusalem"):
        st.write("1 Chronicles 29:23; Luke 21:24; Galatians 4:26; Hebrews 12:22; Revelation 21:2. Distinguish Davidic Jerusalem, Jerusalem above, heavenly Jerusalem and New Jerusalem in their respective contexts.")
    with st.expander("International political organizations"):
        st.write("Revelation 13:14–15; 17:8–11. Jehovah’s Witness interpretation associates the image of the beast with the League of Nations and United Nations.")
