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

def _interactive_statue():
    # One continuous figure; animal silhouettes are etched into each reflective metal.
    parts = [
      ("Babylon","gold","M82 12 Q120 -2 158 12 L154 70 Q120 86 86 70Z","M93 42 Q106 20 126 31 L144 25 137 42 153 50 135 55 125 70 113 57 95 59Z M86 38 L67 27 81 48 91 53"),
      ("Medo-Persia","silver","M65 75 Q120 57 175 75 L194 135 Q120 158 46 135Z","M78 102 Q91 78 113 91 L129 105 151 96 165 113 147 128 115 126 96 133Z"),
      ("Greece","copper","M76 158 Q120 146 164 158 L153 220 Q120 235 87 220Z","M93 181 Q105 164 124 174 L141 168 151 183 140 194 123 190 112 207 98 198Z"),
      ("Rome","iron","M84 237 L116 235 L111 350 L78 350Z M124 235 L156 237 L162 350 L129 350Z","M88 262 L101 247 111 264 103 277 110 293 96 302 84 286Z"),
      ("Anglo-American","clay","M75 355 L112 355 L111 395 L48 395 L48 381Z M128 355 L165 355 L192 381 L192 395 L129 395Z","M64 374 L78 360 93 371 104 363 111 380 95 388 78 382Z")
    ]
    links=[]
    for name,metal,path,animal in parts:
        links.append(f'<a href="?metal={name}" target="_top"><path d="{path}" fill="url(#{metal})" stroke="#f5e6c5" stroke-width="2.5"/><path d="{animal}" fill="#27313b" fill-opacity=".22" stroke="#27313b" stroke-opacity=".78" stroke-width="2.2"/><path d="{animal}" fill="none" stroke="#fff4d0" stroke-opacity=".48" stroke-width="1.1"/></a>')
    return """<svg viewBox="0 0 240 415" style="width:100%;max-height:620px" role="img" aria-label="Clickable Daniel 2 statue with engraved animal silhouettes">
    <defs>
    <linearGradient id="gold"><stop stop-color="#8c681d"/><stop offset=".48" stop-color="#ffe69a"/><stop offset="1" stop-color="#a77e2d"/></linearGradient>
    <linearGradient id="silver"><stop stop-color="#687481"/><stop offset=".48" stop-color="#f4f7fb"/><stop offset="1" stop-color="#9ca7b3"/></linearGradient>
    <linearGradient id="copper"><stop stop-color="#7b4023"/><stop offset=".5" stop-color="#e9b17d"/><stop offset="1" stop-color="#99562f"/></linearGradient>
    <linearGradient id="iron"><stop stop-color="#424b56"/><stop offset=".5" stop-color="#c5ccd3"/><stop offset="1" stop-color="#59636e"/></linearGradient>
    <linearGradient id="clay"><stop stop-color="#776a65"/><stop offset=".5" stop-color="#d4bba8"/><stop offset="1" stop-color="#86736d"/></linearGradient>
    </defs>""" + "".join(links) + """<text x="120" y="413" fill="currentColor" font-size="8" text-anchor="middle">SELECT A METAL SECTION</text></svg>"""

def _add_beast_overlay(fig, power):
    # Stylized translucent outlines placed over the selected schematic territory.
    # These are teaching motifs, not literal geographic or zoological evidence.
    outlines = {
      "Babylon": ([(42,33),(41,34),(42,35),(44,35),(45,34),(46,34),(45,33),(44,32),(43,32),(42,33)],[(42,33),(40,34),(39,35),(40,34),(42,34)],[(44,34),(46,35),(47,35)]),
      "Medo-Persia": ([(48,34),(50,35),(53,35),(55,34),(57,34),(59,35),(57,33),(54,32),(51,32),(48,33),(48,34)],[(49,34),(47,36),(48,34)],[(56,34),(59,36),(58,34)]),
      "Greece": ([(37,35),(39,37),(42,37),(44,36),(47,36),(49,37),(48,34),(45,33),(42,33),(39,34),(37,35)],[(39,35),(36,37),(38,35)],[(44,36),(45,38),(46,36)]),
      "Rome": ([(10,39),(12,41),(15,41),(18,40),(20,39),(18,37),(15,36),(12,37),(10,39)],[(12,39),(9,41),(11,39)],[(18,39),(21,41),(20,39)]),
      "Anglo-American": ([(-103,39),(-100,42),(-96,42),(-93,40),(-90,40),(-93,37),(-98,36),(-103,39)],[(-100,40),(-104,42),(-102,40)],[(-93,40),(-90,42),(-91,40)])
    }
    for segment in outlines.get(power, ()):
        fig.add_trace(go.Scattergeo(
            lon=[v[0] for v in segment], lat=[v[1] for v in segment],
            mode="lines", line=dict(color="rgba(246,224,175,0.88)",width=3),
            showlegend=False, hoverinfo="skip"
        ))

def world_power_panel():
    st.subheader("Daniel 2:30–44 — World powers")
    q=st.query_params.get("metal")
    if q in [p[0] for p in POWERS]:
        st.session_state["daniel_metal"]=q
    if "daniel_metal" not in st.session_state:
        st.session_state["daniel_metal"]="Babylon"
    left, right = st.columns([1,3],gap="large")
    with left:
        import streamlit.components.v1 as components
        components.html(_interactive_statue(),height=630,scrolling=False)
        st.caption("Select a metal. Animal silhouettes are engraved into the reflective metal surface.")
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
        base(fig,lon,p[5])
        fig.update_layout(transition=dict(duration=900,easing="cubic-in-out"))
        st.plotly_chart(fig,use_container_width=True,key="daniel_historical_globe")
    st.markdown("**"+p[0]+" — "+p[1]+" — "+p[2]+"**")
    st.write(p[3])
    st.write(p[6])
    st.caption("Ancient boundaries are schematic. Symbol correlations follow Jehovah’s Witness interpretation; the beasts occur in distinct visions.")
    st.divider()
    st.subheader("Explore the selected kingdom's historical territory")
    st.caption("This explorer is linked to the statue selection above. Upload a scholarly historical GeoJSON dataset to display reconstructed territorial polygons for the selected period.")
    st.markdown("[Cliopatria historical polity dataset and research paper](https://www.nature.com/articles/s41597-025-04516-9)")
    historical_file=st.file_uploader("Upload historical polity GeoJSON",type=["geojson","json"],key="daniel_empire_geojson")
    if historical_file is not None:
        try:
            dataset=json.load(historical_file)
            if dataset.get("type")!="FeatureCollection" or not isinstance(dataset.get("features"),list):
                st.error("Please upload a GeoJSON FeatureCollection.")
            else:
                keyword_map={
                    "Babylon":["babylon","neo-babylon"],
                    "Medo-Persia":["achaemenid","persian","medo-pers"],
                    "Greece":["macedon","alexander","seleucid","ptolemaic","antigonid","lys machid"],
                    "Rome":["roman","rome","byzantine"],
                    "Anglo-American":["united kingdom","british","united states","usa","american"]
                }
                keywords=keyword_map[selected]
                year=st.slider("Historical year (BCE negative; CE positive)",-1000,2026,
                    -539 if selected=="Babylon" else -330 if selected in ("Medo-Persia","Greece") else 100 if selected=="Rome" else 2024,
                    key="daniel_empire_year")
                visible=[]
                for idx,feature in enumerate(dataset["features"]):
                    props=feature.get("properties") or {}
                    geom=feature.get("geometry") or {}
                    if geom.get("type") not in ("Polygon","MultiPolygon"):
                        continue
                    normalized={str(k).lower():v for k,v in props.items()}
                    name=next((normalized[k] for k in ("name","polity","entity","name_en","polity_name") if k in normalized),None)
                    start=next((normalized[k] for k in ("start","startyear","start_year","from","year_start") if k in normalized),None)
                    end=next((normalized[k] for k in ("end","endyear","end_year","to","year_end") if k in normalized),None)
                    if name is None or start is None:
                        continue
                    try:
                        start_year=int(float(start));end_year=int(float(end)) if end not in (None,"","null") else 9999
                    except (TypeError,ValueError):
                        continue
                    if start_year<=year<=end_year and any(word in str(name).lower() for word in keywords):
                        item=dict(feature);item["id"]=str(idx)
                        item["properties"]=dict(props,name=str(name))
                        visible.append(item)
                if visible:
                    layer={"type":"FeatureCollection","features":visible}
                    empire_fig=go.Figure(go.Choropleth(
                        geojson=layer,locations=[feature["id"] for feature in visible],
                        featureidkey="id",z=[1]*len(visible),
                        colorscale=[[0,p[8]],[1,p[8]]],showscale=False,
                        marker_line_color="#f5e6c5",marker_line_width=.8,
                        customdata=[feature["properties"]["name"] for feature in visible],
                        hovertemplate="%{customdata}<extra>"+selected+" historical polity</extra>"))
                    empire_fig.update_geos(projection_type="orthographic",
                        projection_rotation=dict(lon=p[4],lat=p[5]),showland=True,
                        landcolor="#929aa2",showocean=True,oceancolor="#142b44",
                        showcountries=False,showcoastlines=True,coastlinecolor="#344354",
                        showframe=False)
                    empire_fig.update_layout(height=520,margin=dict(l=0,r=0,t=0,b=0),
                        paper_bgcolor="#0a1725",font_color="#eee4ce")
                    st.plotly_chart(empire_fig,use_container_width=True,key="statue_linked_historical_territory")
                    st.caption(str(len(visible))+" matching historical polity polygons for "+selected+" in "+str(year)+". Dataset boundaries are scholarly reconstructions and may be uncertain.")
                else:
                    st.info("No matching polygons were found for "+selected+" in "+str(year)+". Check the dataset's name and date fields; no modern borders have been substituted.")
        except (json.JSONDecodeError,TypeError,ValueError) as exc:
            st.error("The historical GeoJSON could not be read: "+str(exc))

    with st.expander("Literal and symbolic Jerusalem"):
        st.write("1 Chronicles 29:23; Luke 21:24; Galatians 4:26; Hebrews 12:22; Revelation 21:2. Distinguish Davidic Jerusalem, Jerusalem above, heavenly Jerusalem and New Jerusalem in their respective contexts.")
    with st.expander("International political organizations"):
        st.write("Revelation 13:14–15; 17:8–11. Jehovah’s Witness interpretation associates the image of the beast with the League of Nations and United Nations.")
