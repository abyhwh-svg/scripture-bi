import streamlit as st
import plotly.graph_objects as go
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

def world_power_panel():
    st.subheader("Daniel 2:30–44 — World powers")
    left, right = st.columns([1,3])
    with left:
        st.markdown("""<style>
        div[class*="st-key-metal_"] button {min-height:60px;color:#171717;font-weight:bold;border:1px solid #6e6254;}
        .st-key-metal_0 button {background:linear-gradient(110deg,#92701c,#f8df85,#b38b30);width:46%;margin:auto;border-radius:45% 45% 25% 25%;min-height:90px;}
        .st-key-metal_1 button {background:linear-gradient(110deg,#78828e,#f0f4fa,#aab3bd);clip-path:polygon(18% 0,82% 0,100% 25%,86% 100%,14% 100%,0 25%);min-height:100px;}
        .st-key-metal_2 button {background:linear-gradient(110deg,#814321,#e3a779,#ad693b);width:72%;margin:auto;min-height:85px;}
        .st-key-metal_3 button {background:linear-gradient(110deg,#59616a,#c1c7ce,#727b86);width:64%;margin:auto;min-height:120px;}
        .st-key-metal_4 button {background:linear-gradient(110deg,#777e86,#c7a68e,#8b7770);width:82%;margin:auto;}
        </style>""",unsafe_allow_html=True)
        if "daniel_metal" not in st.session_state:
            st.session_state["daniel_metal"] = POWERS[0][0]
        for i, item in enumerate(POWERS):
            if st.button(item[1]+" — "+item[2],key="metal_"+str(i),use_container_width=True):
                st.session_state["daniel_metal"]=item[0]
        selected = st.session_state["daniel_metal"]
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
        base(fig,lon,p[5])
        st.plotly_chart(fig,use_container_width=True,key="daniel_historical_globe")
    st.markdown("**"+p[0]+" — "+p[1]+" — "+p[2]+"**")
    st.write(p[3])
    st.write(p[6])
    st.caption("Ancient boundaries are schematic. Symbol correlations follow Jehovah’s Witness interpretation; the beasts occur in distinct visions.")
    with st.expander("Literal and symbolic Jerusalem"):
        st.write("1 Chronicles 29:23; Luke 21:24; Galatians 4:26; Hebrews 12:22; Revelation 21:2. Distinguish Davidic Jerusalem, Jerusalem above, heavenly Jerusalem and New Jerusalem in their respective contexts.")
    with st.expander("International political organizations"):
        st.write("Revelation 13:14–15; 17:8–11. Jehovah’s Witness interpretation associates the image of the beast with the League of Nations and United Nations.")
