import streamlit as st
import plotly.graph_objects as go

def geopolitical_panel():
    st.subheader("King of the north and king of the south")
    st.caption("Illustrative geopolitical layer; not a live or exhaustive alliance register. Prophetic identification follows Jehovah's Witness interpretation. Political relationships are not themselves prophetic identifications.")
    st.markdown("**Interactive relationship chart — select a node to focus the globe**")
    nodes = [("🔵 King of the north", "north"), ("🔴 King of the south", "south"), ("🌐 Allies", "allies")]
    if "prophecy_globe_focus" not in st.session_state:
        st.session_state.prophecy_globe_focus = "all"
    if st.session_state.prophecy_globe_focus not in ("north","south","allies","all"):
        st.session_state.prophecy_globe_focus="all"
    top=st.columns(3)
    for col,(label,value) in zip(top,nodes):
        with col:
            if st.button(label,key="focus_"+value,use_container_width=True):
                st.session_state.prophecy_globe_focus=value
    focus=st.session_state.prophecy_globe_focus
    st.caption("Daniel 11:40–45 → associated powers → Daniel 2:44 and Revelation 16:14,16 (worldwide scope)")
    left,center,right=st.columns([1,5,1])
    with left:
        st.markdown("**Daniel 11:40–45**")
        st.write("Rival kings in the time of the end.")
        st.markdown("**Daniel 12:1**")
        st.write("Michael stands up.")
    with center:
        fig=go.Figure()
        groups=[
            ("King of the north — Russia",["RUS"],"#123c83"),
            ("King of the south — Anglo-American",["USA"],"#991b24"),
            ("King of the south — Britain",["GBR"],"#c44950"),
            ("Russia-led CSTO members — treaty framework",["BLR","KAZ","KGZ","TJK"],"#3668ac"),
            ("Russia–North Korea mutual defence treaty",["PRK"],"#527fba"),
            ("Strategic cooperation — China and Iran",["CHN","IRN"],"#7da6d8"),
            ("India — independent multi-alignment",["IND"],"#c0d3ed"),
            ("NATO members — collective defence treaty",["ALB","BEL","BGR","CAN","HRV","CZE","DNK","EST","FIN","FRA","DEU","GRC","HUN","ISL","ITA","LVA","LTU","LUX","MNE","NLD","MKD","NOR","POL","PRT","ROU","SVK","SVN","ESP","SWE","TUR"],"#df8388"),
            ("US treaty allies outside NATO",["AUS","JPN","KOR","PHL","THA"],"#f2c1c4")]
        active={"north":[0,3,4,5],"south":[1,2,6,7],"allies":[3,4,5,6,7],"all":list(range(len(groups)))}[focus]
        for i,(label,codes,color) in enumerate(groups):
            if i not in active:
                color="#555d69"
            fig.add_trace(go.Choropleth(locations=codes,z=[1]*len(codes),locationmode="ISO-3",colorscale=[[0,color],[1,color]],showscale=False,showlegend=True,name=label,hovertemplate="%{location}<extra>"+label+"</extra>",marker_line_width=.65,marker_line_color="#344354"))
        fig.update_geos(projection_type="orthographic",projection_rotation=dict(lon={"north":90,"south":-100,"allies":25,"all":0}[focus],lat=25),showland=True,landcolor="#a5a5a5",showcountries=True,countrycolor="#344354",countrywidth=.65,showcoastlines=True,coastlinecolor="#344354",showocean=True,oceancolor="#142b44",showframe=False)
        fig.update_layout(height=600,margin=dict(l=0,r=0,t=0,b=0),legend=dict(orientation="h",y=-.08),dragmode="pan")
        st.plotly_chart(fig,use_container_width=True,key="daniel_global_globe_"+focus)
        st.caption("Full territorial fills use ISO-3 country polygons, not point markers. Rotate to view the opposite hemisphere.")
        with st.expander("Country-by-country map key"):
            for label,codes,color in groups:
                st.markdown(f"**{label}** — " + ", ".join(codes))
        if focus in ("all","allies"):
            st.info("Worldwide scope includes all governments, including unclassified countries; colors describe relationships, not exemption.")
        if focus == "allies":
            st.info("Allying governments include associated powers and overlapping partnerships. Unclassified governments remain within the broader prophetic scope; gray does not imply an alliance.")
        st.caption("Dark blue identifies Russia; dark red identifies the United States; Britain is shown in lighter red. Different lighter shades distinguish treaty frameworks from strategic cooperation. India is shown separately as an independently multi-aligned state, not as an exclusive member of either bloc. Gray countries are not classified in this illustrative map.")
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


    with st.expander("How to read the alliance colors and evidence"):
        st.markdown("**Formal treaty / collective-defence relationships**")
        st.write("NATO membership, the CSTO framework, the Russia–North Korea comprehensive strategic partnership treaty, and US bilateral treaty alliances are shown separately. Treaty membership does not mean identical foreign policy or automatic agreement on every issue.")
        st.markdown("**Strategic cooperation**")
        st.write("China and Iran are displayed as strategic partners in selected areas, not as members of a single mutual-defence alliance with Russia.")
        st.markdown("**Independent or overlapping relationships**")
        st.write("India maintains significant defence and strategic relationships with Russia and the United States while pursuing an independent foreign policy. Its pale-blue category is deliberately distinct from formal bloc membership.")
        st.markdown("**Unclassified / gray**")
        st.write("Gray means this map does not assign the country to one of these selected relationship categories. It does not mean neutral, uninvolved, or outside the worldwide scope of the prophecy discussion.")
        st.caption("These are present-day political relationship categories, not direct identifications stated by Daniel. Membership and treaty status should be checked against current official records before publication.")
    st.divider()
    st.subheader("Daniel 12:1 — Worldwide setting")
    st.write("Daniel 12:1 specifically describes Michael standing up and a time of distress. This globe is a separate worldwide-context view; it does not claim that Daniel 12:1 itself names modern states or assigns each country to either king.")
    world=go.Figure()
    for label,codes,color in groups:
        world.add_trace(go.Choropleth(
            locations=codes,z=[1]*len(codes),locationmode="ISO-3",
            colorscale=[[0,color],[1,color]],showscale=False,name=label,
            showlegend=True,hovertemplate="%{location}<extra>"+label+"</extra>",
            marker_line_width=.8,marker_line_color="#344354"))
    world.update_geos(
        projection_type="orthographic",
        projection_rotation=dict(lon=0,lat=18),
        showland=True,landcolor="#929aa2",
        showcountries=True,countrycolor="#344354",countrywidth=.7,
        showcoastlines=True,coastlinecolor="#344354",
        showocean=True,oceancolor="#142b44",showframe=False)
    world.update_layout(
        height=570,margin=dict(l=0,r=0,t=0,b=0),
        legend=dict(orientation="h",y=-.08),
        transition=dict(duration=1100,easing="cubic-in-out"),
        dragmode="pan")
    st.plotly_chart(world,use_container_width=True,key="daniel_12_worldwide_context")
    st.caption("This is a separate global overview from the rotating King of the North / King of the South / Allies focus map. Colors show the illustrative relationship categories described above; gray countries are not classified here.")
