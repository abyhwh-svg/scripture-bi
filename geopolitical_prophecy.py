import streamlit as st
import plotly.graph_objects as go

def geopolitical_panel():
    st.subheader("King of the north and king of the south")
    st.caption("Illustrative geopolitical layer; not a live or exhaustive alliance register. Prophetic identification follows Jehovah's Witness interpretation. Political relationships are not themselves prophetic identifications.")
    st.markdown("**Interactive relationship chart — select a node to focus the globe**")
    nodes = [("🔴 King of the north", "north"), ("🔵 King of the south", "south"), ("🌐 Allying governments", "allies")]
    if "prophecy_globe_focus" not in st.session_state:
        st.session_state.prophecy_globe_focus = "all"
    if st.session_state.prophecy_globe_focus not in ("north","south","allies","all"):
        st.session_state.prophecy_globe_focus="all"
    top=st.columns(2)
    for col,(label,value) in zip([top[0],top[1],st.container()],nodes):
        with col:
            if st.button(label,key="focus_"+value,use_container_width=True):
                st.session_state.prophecy_globe_focus=value
    if st.button("All human political rulership — worldwide view",key="focus_all",use_container_width=True):
        st.session_state.prophecy_globe_focus="all"
    focus=st.session_state.prophecy_globe_focus
    st.caption("Daniel 11:40–45 → associated powers → Daniel 2:44 and Revelation 16:14,16 (worldwide scope)")
    left,center,right=st.columns([1,3,1])
    with left:
        st.markdown("**Daniel 11:40–45**")
        st.write("Rival kings in the time of the end.")
        st.markdown("**Daniel 12:1**")
        st.write("Michael stands up.")
    with center:
        fig=go.Figure()
        groups=[
            ("King of the north — Russia",["RUS"],"#a51d35"),
            ("King of the south — Anglo-American",["USA","GBR"],"#1955ac"),
            ("Selected Russian security partners",["BLR","KAZ","KGZ","TJK","PRK"],"#cf6575"),
            ("Selected Russian strategic partners",["CHN","IRN"],"#edb5bd"),
            ("Overlapping strategic partnerships — India",["IND"],"#b9a7c5"),
            ("Other NATO members",["ALB","BEL","BGR","CAN","HRV","CZE","DNK","EST","FIN","FRA","DEU","GRC","HUN","ISL","ITA","LVA","LTU","LUX","MNE","NLD","MKD","NOR","POL","PRT","ROU","SVK","SVN","ESP","SWE","TUR"],"#6798d6"),
            ("Selected US treaty allies outside NATO",["AUS","JPN","KOR","PHL","THA"],"#b9d9fa")]
        active={"north":[0,2,3],"south":[1,5,6],"allies":[2,3,4,5,6],"all":list(range(len(groups)))}[focus]
        for i,(label,codes,color) in enumerate(groups):
            if i not in active:
                color="#555d69"
            fig.add_trace(go.Choropleth(locations=codes,z=[1]*len(codes),locationmode="ISO-3",colorscale=[[0,color],[1,color]],showscale=False,showlegend=True,name=label,hovertemplate="%{location}<extra>"+label+"</extra>",marker_line_width=.65,marker_line_color="#344354",marker_opacity=1))
        fig.update_geos(projection_type="orthographic",projection_rotation=dict(lon={"north":85,"south":-55,"allies":0,"all":0}[focus],lat=25),showland=True,landcolor="#a5a5a5",showcountries=True,countrycolor="#344354",countrywidth=.65,showcoastlines=True,coastlinecolor="#344354",showocean=True,oceancolor="#142b44",showframe=False)
        fig.update_layout(height=600,margin=dict(l=0,r=0,t=0,b=0),legend=dict(orientation="h",y=-.08),dragmode="pan")
        st.plotly_chart(fig,use_container_width=True,key="daniel_global_globe_"+focus)
        st.caption("Full territorial fills use ISO-3 country polygons, not point markers. Rotate to view the opposite hemisphere.")
        with st.expander("Country-by-country map key"):
            for label,codes,color in groups:
                st.markdown(f"**{label}** — " + ", ".join(codes))
        if focus == "all":
            st.info("Worldwide scope includes all governments, including unclassified countries; colors describe relationships, not exemption.")
        elif focus == "allies":
            st.info("Allying governments include associated powers and overlapping partnerships. Unclassified governments remain within the broader prophetic scope; gray does not imply an alliance.")
        st.caption("Dark red and blue identify the leading powers; lighter shades identify documented security relationships and strategic partnerships. Shades are categorical, not numerical measures of allegiance. Mixed and gray colors do not imply prophetic exemption.")
        st.caption("Drag to rotate the globe. Gray indicates countries not classified in this illustrative selection. Membership and partnership details require current verification; India maintains strategic partnerships with both Russia and the United States.")
        st.markdown("**Relationship evidence:** [India–Russia partnership (2025)](https://www.pib.gov.in/PressNoteDetails.aspx?ModuleId=3&NoteId=156315&lang=1&reg=3) · [India’s multiple defence partnerships (2026)](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2273854&lang=2&reg=48) · [China, Russia, Iran and North Korea (2025)](https://www.uscc.gov/annual-report/2025/chapter-3-axis-of-autocracy)")
    with right:
        st.markdown("**Revelation 12:7–12**")
        st.write("Heavenly conflict and consequences for the earth.")
        st.markdown("**Research distinction**")
        st.write("Daniel and Revelation do not explicitly name modern countries. The map illustrates an interpretation and selected political relationships.")


    st.divider()
    st.subheader("Allies, political relationships and the scope of prophecy")
    st.markdown("**Level 1 — Leading powers and associated nations**")
    st.write("Daniel 11:40–45 describes rival kings and their conflict. Daniel 11:43 mentions the Libyans and Ethiopians following the king of the north. Allies is a research label for associated powers, not a claim that every modern country is explicitly named in these verses.")
    st.write("An ally may be a treaty partner; strategic cooperation, economic ties and diplomatic support are distinct relationships. China, India, the Korean peninsula and Middle Eastern countries should be considered individually rather than treated as a single bloc.")
    st.markdown("**Level 2 — All human political rulership**")
    st.write("Daniel 2:44 describes God's Kingdom replacing the other kingdoms. Revelation 16:14,16 describes the kings of the entire inhabited earth gathering; Revelation 19:19 describes the kings of the earth and their armies. Revelation 12:9,12 supplies the wider context of Satan's activity and its consequences for the earth. In Jehovah's Witness interpretation, the scope extends beyond the two leading powers.")
    st.info("Gray or mixed map colors describe uncertain or overlapping political relationships only. They do not indicate exemption from the broader prophetic application. Political governments and individual inhabitants must not be conflated.")
    st.markdown("**Research references:** Daniel 2:44; 11:40–45; 12:1; Revelation 12:9–12; 16:14,16; 19:19; Acts 10:34–35.")
    st.markdown("[Read the Bible passages](https://www.jw.org/en/library/bible/)")
