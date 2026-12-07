import streamlit as st
import plotly.graph_objects as go

ISRAEL = "Jeroboam I,Nadab,Baasha,Elah,Zimri,Omri,Ahab,Ahaziah,Jehoram,Jehu,Jehoahaz,Jehoash,Jeroboam II,Zechariah,Shallum,Menahem,Pekahiah,Pekah,Hoshea".split(",")
JUDAH = "Rehoboam,Abijah,Asa,Jehoshaphat,Jehoram,Ahaziah,Athaliah,Jehoash,Amaziah,Uzziah,Jotham,Ahaz,Hezekiah,Manasseh,Amon,Josiah,Jehoahaz,Jehoiakim,Jehoiachin,Zedekiah".split(",")

def royal_history_panel():
    st.subheader("Israel and Judah — royal history")
    st.caption("Schematic territories, not surveyed historical borders. Boundaries changed over time.")
    fig=go.Figure()
    for name,x,y,color in [
        ("Israel",[0,2,3,2.5,1,0,0],[3,3.2,5,7,7.5,5,3],"#438dbd"),
        ("Judah",[0,1,2.5,2,1,-0.5,0],[3,3,3.2,1.5,0,0.5,3],"#b68a36")]:
        fig.add_trace(go.Scatter(x=x,y=y,fill="toself",mode="lines+markers",name=name,line=dict(color=color),fillcolor=color,hoveron="fills+points",hoverinfo="name"))
    fig.update_layout(height=360,clickmode="event+select",dragmode="select",xaxis=dict(visible=False),yaxis=dict(visible=False,scaleanchor="x"),margin=dict(l=5,r=5,t=5,b=5))
    selection=st.plotly_chart(fig,on_select="rerun",key="royal_map",selection_mode="points")
    points=selection.selection.points
    initial=int(points[0].get("curve_number",0)) if points else 0
    kingdom=st.radio("Kingdom",["Israel","Judah"],index=min(initial,1),horizontal=True,key="royal_kingdom_"+str(initial))
    ruler=st.selectbox("Ruler",ISRAEL if kingdom=="Israel" else JUDAH,key="ruler_"+kingdom)
    st.write("Selected ruler:",ruler)
    st.caption("Royal accounts: 1 and 2 Kings; for Judah also 2 Chronicles. Individual reign profiles are pending.")
    with st.expander("Historical drama: Athaliah and the preservation of David's line",expanded=kingdom=="Judah" and ruler in ["Athaliah","Ahaziah","Jehoash","Jehoram"]):
        st.graphviz_chart('digraph { rankdir=TB; Ahab [label="House of Ahab"]; Ahab -> Athaliah; Athaliah -> Ahaziah; Jehoram -> Ahaziah; Ahaziah -> Jehoash; Jehoshabeath -> Jehoash [label="rescued",style=dashed]; Jehoiada -> Jehoash [label="protected and crowned",style=dashed]; }')
        st.write("After Ahaziah died, Athaliah seized power. Jehoshabeath rescued Jehoash, who was hidden for six years. Jehoiada arranged his coronation at age seven.")
        st.caption("2 Kings 8:18,26; 11:1–21; 2 Chronicles 22–23.")
