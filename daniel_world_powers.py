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
