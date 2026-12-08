from view_only import view_chart
import streamlit as st
import plotly.graph_objects as go

ISRAEL = "Jeroboam I,Nadab,Baasha,Elah,Zimri,Omri,Ahab,Ahaziah,Jehoram,Jehu,Jehoahaz,Jehoash,Jeroboam II,Zechariah,Shallum,Menahem,Pekahiah,Pekah,Hoshea".split(",")
JUDAH = "Rehoboam,Abijah,Asa,Jehoshaphat,Jehoram,Ahaziah,Athaliah,Jehoash,Amaziah,Uzziah,Jotham,Ahaz,Hezekiah,Manasseh,Amon,Josiah,Jehoahaz,Jehoiakim,Jehoiachin,Zedekiah".split(",")

def royal_history_panel():
    st.subheader("Israel and Judah — royal history")
    st.caption("Schematic territories, not surveyed historical borders. Boundaries changed over time.")
    from historical_globes import base, territory
    kingdom=st.radio("Kingdom",["Israel","Judah"],horizontal=True,key="royal_kingdom")
    fig=go.Figure()
    for name,coords,color in [
        ("Israel",[(34.9,32),(35.1,33.2),(35.7,33.2),(36,32.4),(35.5,31.85),(35,31.9),(34.9,32)],"#438dbd"),
        ("Judah",[(35,31.9),(35.5,31.85),(35.45,31.1),(35,30.7),(34.6,31.2),(35,31.9)],"#b68a36")]:
        territory(fig,name,color if name==kingdom else "#777d85",coords)
    fig.add_trace(go.Scattergeo(lon=[35.23,35.19],lat=[31.78,32.28],text=["Jerusalem — Judah","Samaria — Israel"],mode="markers+text",textposition="top center",marker=dict(size=9,color="#fff1bb"),name="Royal capitals"))
    base(fig,35,32)
    fig.update_geos(projection_scale=7)
    view_chart(fig,use_container_width=True,key="royal_spherical")
    ruler=st.selectbox("Ruler",ISRAEL if kingdom=="Israel" else JUDAH,key="ruler_"+kingdom)
    st.write("Selected ruler:",ruler)
    st.caption("Royal accounts: 1 and 2 Kings; for Judah also 2 Chronicles. Individual reign profiles are pending.")
    with st.expander("Historical drama: Athaliah and the preservation of David's line",expanded=kingdom=="Judah" and ruler in ["Athaliah","Ahaziah","Jehoash","Jehoram"]):
        st.graphviz_chart('digraph { rankdir=TB; Ahab [label="House of Ahab"]; Ahab -> Athaliah; Athaliah -> Ahaziah; Jehoram -> Ahaziah; Ahaziah -> Jehoash; Jehoshabeath -> Jehoash [label="rescued",style=dashed]; Jehoiada -> Jehoash [label="protected and crowned",style=dashed]; }')
        st.write("After Ahaziah died, Athaliah seized power. Jehoshabeath rescued Jehoash, who was hidden for six years. Jehoiada arranged his coronation at age seven.")
        st.caption("2 Kings 8:18,26; 11:1–21; 2 Chronicles 22–23.")
