import streamlit as st
import plotly.graph_objects as go
import json
from time import monotonic

def geopolitical_panel(*, synchronized_history=False):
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
        st.markdown("**Open a country profile from the globe**")
        country_profiles = {
            "Russia": ("RUS","King of the North — current identification in published Jehovah’s Witness interpretation; also a CSTO founding member and party to the 2024 treaty with North Korea.","Prophetic identification is a religious interpretation. Treaty membership and bilateral agreements are separate, verifiable political facts.","https://en.odkb-csto.org/25years/"),
            "United States": ("USA","King of the South — part of the Anglo-American World Power in published Jehovah’s Witness interpretation; NATO founding member and treaty ally of several Indo-Pacific states.","The prophetic designation is an interpretation; NATO and bilateral treaty relationships are political facts.","https://www.nato.int/en/what-we-do/partnerships-and-cooperation/enlargement-and-article-10"),
            "United Kingdom": ("GBR","Part of the Anglo-American World Power in published Jehovah’s Witness interpretation; NATO founding member.","The prophetic designation is an interpretation; NATO membership is a political fact.","https://www.nato.int/en/what-we-do/partnerships-and-cooperation/enlargement-and-article-10"),
            "Belarus": ("BLR","CSTO member and a close Russian security partner; shown in the map's lighter-blue treaty category.","CSTO membership is distinct from being identified as the King of the North itself.","https://en.odkb-csto.org/25years/"),
            "Kazakhstan": ("KAZ","CSTO member; shown in the treaty-framework category rather than as the leading power.","Membership does not mean identical foreign policy on every issue.","https://en.odkb-csto.org/25years/"),
            "Kyrgyzstan": ("KGZ","CSTO member; shown in the treaty-framework category.","Membership does not itself establish a prophetic identity.","https://en.odkb-csto.org/25years/"),
            "Tajikistan": ("TJK","CSTO member; shown in the treaty-framework category.","Membership does not itself establish a prophetic identity.","https://en.odkb-csto.org/25years/"),
            "North Korea": ("PRK","Party to the Russia–North Korea Comprehensive Strategic Partnership Treaty signed in June 2024 and in force from December 2024.","A bilateral treaty relationship is not the same as CSTO membership or a direct prophetic identification.","https://en.yna.co.kr/view/AEN20241205000900315"),
            "China": ("CHN","Shown as a strategic-cooperation relationship in the illustrative map, not as a member of the CSTO or NATO.","Strategic cooperation is not automatically a mutual-defence treaty or exclusive alignment.","https://www.uscc.gov/annual-report/2025/chapter-3-axis-of-autocracy"),
            "Iran": ("IRN","Shown as a strategic-cooperation relationship in the illustrative map.","This category does not mean Iran belongs to a single formal mutual-defence bloc with Russia.","https://www.uscc.gov/annual-report/2025/chapter-3-axis-of-autocracy"),
            "India": ("IND","Shown separately as an independently multi-aligned state with significant relationships with both Russia and the United States.","India is not classified here as an exclusive member of either political camp.","https://www.pib.gov.in/PressNoteDetails.aspx?ModuleId=3&NoteId=156315&lang=1&reg=3"),
            "Germany": ("DEU","NATO member; the historical timeline separately discusses Nazi Germany's role in the published interpretation during World War II.","Present-day Germany and Nazi Germany are different historical political entities; modern borders are not a substitute for historical borders.","https://www.nato.int/en/what-we-do/partnerships-and-cooperation/enlargement-and-article-10")
        }
        selected_country=st.selectbox("Choose a highlighted country",list(country_profiles.keys()),key="prophecy_country_profile")
        selected_iso,selected_category,selected_distinction,selected_source=country_profiles[selected_country]

        relationship_history = {
            "Russia": [
                ("1992","Collective Security Treaty signed","Multilateral security treaty; later developed into the CSTO.","https://en.odkb-csto.org/25years/"),
                ("2002","CSTO established","The Collective Security Treaty was reorganized into an international organization.","https://en.odkb-csto.org/25years/"),
                ("2024-06-19","Russia–North Korea treaty signed","Comprehensive Strategic Partnership Treaty signed in Pyongyang.","https://en.yna.co.kr/view/AEN20241205000900315"),
                ("2024-12-04","Russia–North Korea treaty entered into force","The treaty's entry into force was announced following exchange of ratification instruments.","https://en.yna.co.kr/view/AEN20241205000900315")
            ],
            "United States": [
                ("1949-04-04","North Atlantic Treaty signed","The United States was one of the 12 founding signatories.","https://www.nato.int/en/about-us/organization/founding-treaty"),
                ("1949-08-24","North Atlantic Treaty entered into force","The treaty established the collective-defence framework of NATO.","https://2021-2025.state.gov/north-atlantic-treaty"),
                ("1951-09 / 1952-04","Japan–US Security Treaty","Signed in September 1951 and entered into force in April 1952; superseded by the 1960 treaty.","https://www.mod.go.jp/en/publ/w_paper/wp2024/DOJ2024_EN-Reference.pdf"),
                ("1953-10-01 / 1954-11-17","US–Republic of Korea Mutual Defense Treaty","Signed in 1953; entered into force in 1954.","https://treaties.un.org/Pages/showDetails.aspx?objid=0800000280146bb3")
            ],
            "United Kingdom": [
                ("1949-04-04","North Atlantic Treaty signed","The United Kingdom was one of the 12 founding signatories.","https://www.nato.int/en/about-us/organization/founding-treaty"),
                ("1949-08-24","North Atlantic Treaty entered into force","The treaty established the collective-defence framework of NATO.","https://2021-2025.state.gov/north-atlantic-treaty")
            ],
            "Belarus": [
                ("1993","Joined the Collective Security Treaty","Belarus joined the original treaty framework.","https://en.odkb-csto.org/25years/"),
                ("2002","CSTO established","Belarus became one of the organization’s founding members.","https://en.odkb-csto.org/25years/")
            ],
            "Kazakhstan": [
                ("1992","Collective Security Treaty signed","Kazakhstan was one of the original signatories.","https://en.odkb-csto.org/25years/"),
                ("2002","CSTO established","The treaty framework was reorganized as the CSTO.","https://en.odkb-csto.org/25years/")
            ],
            "Kyrgyzstan": [
                ("1992","Collective Security Treaty signed","Kyrgyzstan was one of the original signatories.","https://en.odkb-csto.org/25years/"),
                ("2002","CSTO established","The treaty framework was reorganized as the CSTO.","https://en.odkb-csto.org/25years/")
            ],
            "Tajikistan": [
                ("1992","Collective Security Treaty signed","Tajikistan was one of the original signatories.","https://en.odkb-csto.org/25years/"),
                ("2002","CSTO established","The treaty framework was reorganized as the CSTO.","https://en.odkb-csto.org/25years/")
            ],
            "North Korea": [
                ("2024-06-19","Russia–North Korea treaty signed","Comprehensive Strategic Partnership Treaty signed in Pyongyang.","https://en.yna.co.kr/view/AEN20241205000900315"),
                ("2024-12-04","Russia–North Korea treaty entered into force","The treaty includes a mutual-assistance provision in the event of armed attack.","https://en.yna.co.kr/view/AEN20241205000900315")
            ],
            "China": [
                ("2001-07-16","China–Russia Treaty of Good-Neighborliness and Friendly Cooperation signed","A bilateral treaty setting out principles for long-term cooperation; it is not a NATO- or CSTO-style collective-defence membership.","https://www.fmprc.gov.cn/eng/zy/gb/202405/t20240531_11367098.html")
            ],
            "Iran": [],
            "India": [],
            "Germany": [
                ("1955-05-05","West Germany joined NATO","The Federal Republic of Germany joined NATO; this is distinct from Nazi Germany's wartime government.","https://www.nato.int/en/what-we-do/partnerships-and-cooperation/enlargement-and-article-10"),
                ("1990-10-03","German reunification","The former East German territory became part of the unified Federal Republic; modern Germany's status is not Nazi Germany's historical role.","https://www.nato.int/en/what-we-do/partnerships-and-cooperation/enlargement-and-article-10")
            ]
        }

        with st.expander("Historical treaty and relationship record for "+selected_country):
            history=relationship_history.get(selected_country,[])
            if history:
                for date,title,detail,url in history:
                    st.markdown("**"+date+" — "+title+"**")
                    st.write(detail)
                    st.markdown("[Supporting record]("+url+")")
            else:
                st.write("No dated treaty milestones have been added to this profile yet. The map's strategic or independent relationship label should not be mistaken for a formal treaty.")
            st.caption("Dates distinguish signature from entry into force where known. A treaty record describes a political relationship; it does not by itself establish a prophetic identity.")

        active={"north":[0,3,4,5],"south":[1,2,6,7],"allies":[3,4,5,6,7],"all":list(range(len(groups)))}[focus]
        for i,(label,codes,color) in enumerate(groups):
            if i not in active:
                color="#555d69"
            fig.add_trace(go.Choropleth(locations=codes,z=[1]*len(codes),locationmode="ISO-3",colorscale=[[0,color],[1,color]],showscale=False,showlegend=True,name=label,hovertemplate="%{location}<extra>"+label+"</extra>",marker_line_width=.65,marker_line_color="#344354"))
        fig.add_trace(go.Choropleth(locations=[selected_iso],z=[1],locationmode="ISO-3",
            colorscale=[[0,"#f2c45c"],[1,"#f2c45c"]],showscale=False,
            marker_line_color="#fff3bf",marker_line_width=2.8,
            showlegend=True,name="Selected country: "+selected_country,
            hovertemplate="%{location}<extra>Selected: "+selected_country+"</extra>"))
        fig.update_geos(projection_type="orthographic",projection_rotation=dict(lon={"north":90,"south":-100,"allies":25,"all":0}[focus],lat=25),showland=True,landcolor="#a5a5a5",showcountries=True,countrycolor="#344354",countrywidth=.65,showcoastlines=True,coastlinecolor="#344354",showocean=True,oceancolor="#142b44",showframe=False)
        fig.update_layout(height=600,margin=dict(l=0,r=0,t=0,b=0),legend=dict(orientation="h",y=-.08),dragmode="pan")
        st.plotly_chart(fig,use_container_width=True,key="daniel_global_globe_"+focus)
        st.caption("Full territorial fills use ISO-3 country polygons, not point markers. Rotate to view the opposite hemisphere.")
        with st.container(border=True):
            st.markdown("### "+selected_country)
            st.write(selected_category)
            st.info(selected_distinction)
            st.markdown("**Source trail:** [Open supporting source]("+selected_source+")")
            st.caption("The gold border on the globe marks the selected country. Choose another country above to update the highlight and profile.")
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
    st.subheader("Historical boundary data — load scholarly GeoJSON")
    st.write("For genuine historical territorial extents, this viewer accepts a GeoJSON FeatureCollection with polygon geometries and per-feature name and date fields. It does not substitute modern country outlines for ancient imperial borders.")
    st.markdown("[Cliopatria historical polity dataset (3400 BCE–2024 CE)](https://www.nature.com/articles/s41597-025-04516-9) — open research dataset; cite the dataset and retain its attribution. Its authors note that many premodern borders are approximate and uncertain.")

    from historical_data import load_cliopatria, filter_cliopatria, CLIOPATRIA_ATTRIBUTION
    if st.button("Load official Cliopatria historical map",key="load_cliopatria_global"):
        with st.spinner("Downloading the official historical polity dataset. The first download may take a little while."):
            try:
                st.session_state["global_cliopatria"]=load_cliopatria()
                st.success("Official historical boundary data loaded.")
            except Exception as exc:
                st.error("Could not load the official dataset: "+str(exc))
    official_data=st.session_state.get("global_cliopatria")
    if official_data is not None:
        official_year=st.select_slider("Explore world political boundaries by year (BCE negative; CE positive)",
            options=[-539,-330,-100,100,500,1000,1500,1800,1900,1945,1991,2024],
            value=2024,key="official_cliopatria_year")
        official_features=filter_cliopatria(official_data,official_year,[""])
        if official_features:
            official_geo={"type":"FeatureCollection","features":official_features}
            official_fig=go.Figure(go.Choropleth(
                geojson=official_geo,locations=[x["id"] for x in official_features],
                z=[1]*len(official_features),featureidkey="id",
                colorscale=[[0,"#b58c55"],[1,"#b58c55"]],showscale=False,
                marker_line_color="#f3dfad",marker_line_width=.35,
                customdata=[x["properties"]["_display_name"] for x in official_features],
                hovertemplate="%{customdata}<extra>Historical polity</extra>"))
            official_fig.update_geos(projection_type="orthographic",projection_rotation=dict(lon=25,lat=30),
                showland=True,landcolor="#929aa2",showocean=True,oceancolor="#142b44",
                showcountries=False,showcoastlines=True,coastlinecolor="#344354",showframe=False)
            official_fig.update_layout(height=560,margin=dict(l=0,r=0,t=0,b=0),
                paper_bgcolor="#0a1725",font_color="#eee4ce")
            st.plotly_chart(official_fig,use_container_width=True,key="official_cliopatria_world_globe")
            st.caption(str(len(official_features))+" polity polygons active in "+str(official_year)+".")
        else:
            st.info("No polygons are recorded for this year in the downloaded dataset.")
        st.caption(CLIOPATRIA_ATTRIBUTION)

    boundary_upload=st.file_uploader("Upload a historical polity GeoJSON file",type=["geojson","json"],key="historical_polity_geojson")
    if boundary_upload is not None:
        try:
            boundary_data=json.load(boundary_upload)
            if boundary_data.get("type")!="FeatureCollection" or not isinstance(boundary_data.get("features"),list):
                st.error("This file is not a GeoJSON FeatureCollection.")
            else:
                raw_features=boundary_data["features"]
                prepared=[]
                def _field(props, names):
                    lookup={str(k).lower():v for k,v in props.items()}
                    for candidate in names:
                        if candidate.lower() in lookup:
                            return lookup[candidate.lower()]
                    return None
                for idx,feature in enumerate(raw_features):
                    props=feature.get("properties") or {}
                    geom=feature.get("geometry") or {}
                    if geom.get("type") not in ("Polygon","MultiPolygon"):
                        continue
                    name=_field(props,["name","polity","entity","name_en","polity_name"])
                    start=_field(props,["start","startyear","start_year","from","year_start"])
                    end=_field(props,["end","endyear","end_year","to","year_end"])
                    if name is None or start is None:
                        continue
                    try:
                        start_year=int(float(start))
                        end_year=int(float(end)) if end not in (None,"", "null") else 9999
                    except (TypeError,ValueError):
                        continue
                    item=dict(feature)
                    item["id"]=str(idx)
                    item["properties"]=dict(props,name=str(name),_start_year=start_year,_end_year=end_year)
                    prepared.append(item)
                if not prepared:
                    st.warning("No polygon features with recognizable name and start/end year fields were found. Check the GeoJSON schema before importing.")
                else:
                    years=sorted({year for feature in prepared for year in (feature["properties"]["_start_year"],feature["properties"]["_end_year"]) if -3400<=year<=2026})
                    if not years:
                        st.warning("No usable dates were found in the imported boundary records.")
                    else:
                        selected_boundary_year=st.select_slider("Historical year for boundary layer",options=years,value=years[-1],key="historical_boundary_year")
                        visible=[feature for feature in prepared if feature["properties"]["_start_year"]<=selected_boundary_year<=feature["properties"]["_end_year"]]
                        if visible:
                            layer_geojson={"type":"FeatureCollection","features":visible}
                            boundary_fig=go.Figure(go.Choropleth(
                                geojson=layer_geojson,locations=[feature["id"] for feature in visible],
                                z=[1]*len(visible),featureidkey="id",
                                colorscale=[[0,"#b58c55"],[1,"#b58c55"]],showscale=False,
                                marker_line_color="#f3dfad",marker_line_width=.55,
                                customdata=[feature["properties"]["name"] for feature in visible],
                                hovertemplate="%{customdata}<extra>Historical polity</extra>"))
                            boundary_fig.update_geos(projection_type="orthographic",
                                projection_rotation=dict(lon=25,lat=30),showland=True,
                                landcolor="#929aa2",showocean=True,oceancolor="#142b44",
                                showcountries=False,showcoastlines=True,coastlinecolor="#344354",
                                showframe=False)
                            boundary_fig.update_layout(height=560,margin=dict(l=0,r=0,t=0,b=0),
                                paper_bgcolor="#0a1725",font_color="#eee4ce")
                            st.plotly_chart(boundary_fig,use_container_width=True,key="uploaded_historical_polity_globe")
                            st.caption(str(len(visible))+" historical polity polygons shown for "+str(selected_boundary_year)+". Historical frontiers are scholarly reconstructions and may be uncertain.")
                        else:
                            st.info("No polity polygons in this file are recorded for the selected year.")
        except (json.JSONDecodeError,TypeError,ValueError) as exc:
            st.error("The GeoJSON could not be read: "+str(exc))

    historical_king_timeline(selected_country, synchronized=synchronized_history)

    st.divider()
    st.subheader("Alliance history — when memberships actually changed")
    st.caption("This is a separate political-history layer. It records treaty and organization dates, not prophetic appointments. NATO membership does not automatically mean every member is individually identified in Daniel as the king of the south's ally.")
    alliance_track = st.radio("Choose an alliance history",["NATO enlargement","Collective Security Treaty / CSTO","Russia–North Korea treaty"],horizontal=True,key="alliance_history_track")
    if alliance_track == "NATO enlargement":
        events = [
            ("1949","Founding — 12 members","Belgium, Canada, Denmark, France, Iceland, Italy, Luxembourg, Netherlands, Norway, Portugal, United Kingdom, United States.",["BEL","CAN","DNK","FRA","ISL","ITA","LUX","NLD","NOR","PRT","GBR","USA"]),
            ("1952","Greece and Türkiye join","Two additional members accede.",["GRC","TUR"]),
            ("1955","West Germany joins","The Federal Republic of Germany joins; reunification in 1990 brings the former East German territory into NATO.",["DEU"]),
            ("1982","Spain joins","Spain becomes a NATO member.",["ESP"]),
            ("1999","First post-Cold War enlargement","Czechia, Hungary and Poland join.",["CZE","HUN","POL"]),
            ("2004","Second post-Cold War enlargement","Bulgaria, Estonia, Latvia, Lithuania, Romania, Slovakia and Slovenia join.",["BGR","EST","LVA","LTU","ROU","SVK","SVN"]),
            ("2009","Albania and Croatia join","Two Western Balkan states accede.",["ALB","HRV"]),
            ("2017","Montenegro joins","Montenegro becomes a member.",["MNE"]),
            ("2020","North Macedonia joins","North Macedonia becomes a member.",["MKD"]),
            ("2023","Finland joins","Finland becomes the 31st member.",["FIN"]),
            ("2024","Sweden joins","Sweden becomes the 32nd member.",["SWE"])
        ]
        source_url="https://www.nato.int/en/what-we-do/partnerships-and-cooperation/enlargement-and-article-10"
        source_label="NATO official enlargement chronology"
    elif alliance_track == "Collective Security Treaty / CSTO":
        events = [
            ("1992","Collective Security Treaty signed","Armenia, Kazakhstan, Kyrgyzstan, Russia, Tajikistan and Uzbekistan sign the treaty.",["ARM","KAZ","KGZ","RUS","TJK","UZB"]),
            ("1993","Additional states join","Azerbaijan, Belarus and Georgia join the treaty.",["AZE","BLR","GEO"]),
            ("1999","Treaty renewal changes membership","Armenia, Belarus, Kazakhstan, Kyrgyzstan, Russia and Tajikistan sign the extension protocol; Azerbaijan, Georgia and Uzbekistan do not renew.",["ARM","BLR","KAZ","KGZ","RUS","TJK"]),
            ("2002","CSTO established","The Collective Security Treaty is reorganized into the Collective Security Treaty Organization.",["ARM","BLR","KAZ","KGZ","RUS","TJK"]),
            ("2006","Uzbekistan resumes membership","Uzbekistan rejoins the organization.",["UZB"]),
            ("2012","Uzbekistan suspends membership","Uzbekistan suspends its participation; the organization’s six other members remain.",["ARM","BLR","KAZ","KGZ","RUS","TJK"])
        ]
        source_url="https://en.odkb-csto.org/25years/"
        source_label="CSTO official history"
    else:
        events = [
            ("2000","Earlier bilateral treaty","The 2000 Russia–North Korea friendship treaty provides an earlier framework for bilateral relations.",["RUS","PRK"]),
            ("2024 — 19 June","Comprehensive Strategic Partnership signed","The two governments sign a new treaty in Pyongyang.",["RUS","PRK"]),
            ("2024 — 4 December","New treaty enters into force","The ratification instruments are exchanged and the new treaty enters into force, including a mutual-assistance clause in the event of armed attack.",["RUS","PRK"])
        ]
        source_url="https://en.yna.co.kr/view/AEN20241205000900315"
        source_label="Yonhap report citing KCNA on entry into force"
    event_labels=[e[0] for e in events]
    selected_event=st.select_slider("Select a membership or treaty milestone",options=event_labels,value=event_labels[-1],key="alliance_history_event")
    event=next(e for e in events if e[0]==selected_event)
    st.markdown("**"+event[0]+" — "+event[1]+"**")
    st.write(event[2])
    hist=go.Figure(go.Choropleth(
        locations=event[3],z=[1]*len(event[3]),locationmode="ISO-3",
        colorscale=[[0,"#b58c55"],[1,"#b58c55"]],showscale=False,
        marker_line_color="#f3dfad",marker_line_width=1.1,
        hovertemplate="%{location}<extra>"+event[1]+"</extra>",name=event[1]))
    hist.update_geos(projection_type="orthographic",
        projection_rotation=dict(lon=15 if alliance_track=="NATO enlargement" else 65,lat=35),
        showland=True,landcolor="#929aa2",showcountries=True,
        countrycolor="#344354",countrywidth=.65,showocean=True,
        oceancolor="#142b44",showcoastlines=True,coastlinecolor="#344354")
    hist.update_layout(height=430,margin=dict(l=0,r=0,t=0,b=0),
        transition=dict(duration=900,easing="cubic-in-out"),
        paper_bgcolor="#0a1725",font_color="#eee4ce")
    st.plotly_chart(hist,use_container_width=True,key="alliance_history_globe_"+str(event_labels.index(selected_event)))
    st.caption("Highlighted countries show the treaty members or parties at the selected milestone. The map uses present-day country outlines for readability; it is not a historical-border reconstruction.")
    with st.expander("Full milestone list"):
        for year,title,detail,codes in events:
            st.markdown("**"+year+" — "+title+"**")
            st.write(detail)
            st.caption("Highlighted ISO country codes: "+", ".join(codes))
    st.markdown("**Source:** ["+source_label+"]("+source_url+")")
    st.info("Keep political membership evidence separate from prophetic interpretation. Treaty membership, strategic partnership, military cooperation and diplomatic alignment are different categories.")

    st.divider()
    st.subheader("Compare historical membership with today's political map")
    st.caption("This comparison is a political-history aid, not a prophetic identification tool. It compares the selected treaty milestone with the current relationship categories above.")
    compare_choice=st.radio("Present-day comparison",[
        "NATO / King of the South relationship category",
        "CSTO and Russia-linked treaty category",
        "Strategic cooperation and independent alignments"
    ],horizontal=False,key="history_current_comparison")
    if compare_choice=="NATO / King of the South relationship category":
        current_codes=["USA","GBR","ALB","BEL","BGR","CAN","HRV","CZE","DNK","EST","FIN","FRA","DEU","GRC","HUN","ISL","ITA","LVA","LTU","LUX","MNE","NLD","MKD","NOR","POL","PRT","ROU","SVK","SVN","ESP","SWE","TUR","AUS","JPN","KOR","PHL","THA"]
        current_title="Selected current US/NATO treaty relationships"
        current_color="#b94b55"
    elif compare_choice=="CSTO and Russia-linked treaty category":
        current_codes=["RUS","BLR","KAZ","KGZ","TJK","PRK"]
        current_title="Selected current Russia-linked treaty relationships"
        current_color="#426eae"
    else:
        current_codes=["CHN","IRN","IND"]
        current_title="Selected strategic / independent relationships"
        current_color="#8ca9c9"
    old_codes=event[3]
    old_col,new_col=st.columns(2)
    with old_col:
        st.markdown("**Historical selection — "+selected_event+"**")
        old_fig=go.Figure(go.Choropleth(
            locations=old_codes,z=[1]*len(old_codes),locationmode="ISO-3",
            colorscale=[[0,"#b58c55"],[1,"#b58c55"]],showscale=False,
            marker_line_color="#f3dfad",marker_line_width=1.1,
            hovertemplate="%{location}<extra>"+event[1]+"</extra>"))
        old_fig.update_geos(projection_type="orthographic",projection_rotation=dict(lon=30,lat=35),
            showland=True,landcolor="#929aa2",showcountries=True,countrycolor="#344354",
            showocean=True,oceancolor="#142b44",showframe=False)
        old_fig.update_layout(height=340,margin=dict(l=0,r=0,t=0,b=0),
            paper_bgcolor="#0a1725",font_color="#eee4ce")
        st.plotly_chart(old_fig,use_container_width=True,key="compare_old_globe")
        st.caption("Membership / treaty parties at the selected historical milestone.")
    with new_col:
        st.markdown("**Present-day selected relationships**")
        new_fig=go.Figure(go.Choropleth(
            locations=current_codes,z=[1]*len(current_codes),locationmode="ISO-3",
            colorscale=[[0,current_color],[1,current_color]],showscale=False,
            marker_line_color="#f3dfad",marker_line_width=1.1,
            hovertemplate="%{location}<extra>"+current_title+"</extra>"))
        new_fig.update_geos(projection_type="orthographic",projection_rotation=dict(lon=30,lat=35),
            showland=True,landcolor="#929aa2",showcountries=True,countrycolor="#344354",
            showocean=True,oceancolor="#142b44",showframe=False)
        new_fig.update_layout(height=340,margin=dict(l=0,r=0,t=0,b=0),
            paper_bgcolor="#0a1725",font_color="#eee4ce")
        st.plotly_chart(new_fig,use_container_width=True,key="compare_current_globe")
        st.caption(current_title+". This is not a complete alliance roster.")
    shared=sorted(set(old_codes).intersection(current_codes))
    st.write("Countries appearing in both selected lists: "+(", ".join(shared) if shared else "None in these selected lists."))
    st.caption("A country's appearance in both lists only indicates overlapping geography or membership in the two selected datasets. It does not establish that its political role or prophetic interpretation remained unchanged.")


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


def historical_king_timeline(selected_country, *, synchronized):
    st.divider()
    st.subheader("Historical progression — how the two roles developed")
    st.caption("This timeline summarizes the published Jehovah’s Witness explanation. It distinguishes earlier occupants of the king-of-the-north role from the current identification; it is not a claim that one modern country occupied the role continuously.")
    milestones = [
        ("World War I era","Britain and the United States form a special partnership","The Anglo-American alliance develops as the king-of-the-south power. The 2024 study material describes the alliance as coming into existence during World War I.","Daniel 11:5, 6 (historical background); Daniel 2:41–43 (later symbolic application)","https://wol.jw.org/en/wol/s/r1/lp-e?q=Anglo-American+alliance+World+War+I"),
        ("World War II","Nazi Germany fills the king-of-the-north role","The May 2020 Watchtower explains that Nazi Germany filled this role, particularly during World War II, and persecuted God’s people.","Daniel 11: Nazi Germany discussion in the May 2020 study article","https://wol.jw.org/en/wol/d/r1/lp-e/2020401"),
        ("After World War II","The Soviet Union takes the role","The same article describes the Soviet Union taking the role after the war, persecuting and exiling Jehovah’s Witnesses. NATO is described in that article as the rival king’s military alliance formed in response to Soviet influence.","Daniel 11:40–43; May 2020 Watchtower, paragraphs 6 and 8","https://wol.jw.org/en/wol/d/r1/lp-e/2020401"),
        ("1991","The Soviet Union collapses","Witnesses in the former Soviet region experience a period of greater freedom, described in the article as “a little help.” The current role is not assigned to Russia immediately at this point; the article says it emerged gradually.","Daniel 11:34; May 2020 Watchtower, paragraph 3","https://wol.jw.org/en/wol/d/r1/lp-e/2020401"),
        ("2017","Russia bans the work of Jehovah’s Witnesses","The article records the ban, imprisonment of some Witnesses, and confiscation of branch and meeting properties as part of the evidence considered in identifying the current king of the north.","Daniel 11:41; May 2020 Watchtower, paragraph 9","https://wol.jw.org/en/wol/d/r1/lp-e/2020401"),
        ("2018","Current identification is stated","The May 2020 article says that after the 2017 actions, the Governing Body identified Russia and its allies as the king of the north in 2018.","Daniel 11:40–45; May 2020 Watchtower, paragraph 9","https://wol.jw.org/en/wol/d/r1/lp-e/2020401"),
        ("2023–2025 published explanations","Current identification reaffirmed","Published explanations identify Russia and its allies as the king of the north and the Anglo-American World Power as the king of the south. The articles also caution that some future details are not yet understood.","Daniel 11:40; Daniel 12:8, 9; August 2023 Watchtower, paragraph 15; 2025 daily text","https://www.jw.org/en/library/magazines/watchtower-study-august-2023/Learn-From-Bible-Prophecy/")
    ]
    labels=[m[0] for m in milestones]
    if synchronized:
        render_synchronized_history(selected_country, milestones, labels)
    else:
        chosen = st.select_slider("Move through the historical timeline", options=labels, value="2018")
        render_historical_period(selected_country, milestones, labels, chosen, synchronized=False)


def render_synchronized_history(selected_country, milestones, labels):
    playing_key = "daniel11_history_playing"
    period_key = "daniel11_history_period"
    tick_key = "daniel11_history_tick"
    if period_key not in st.session_state:
        st.session_state[period_key] = "2018"
        st.session_state[playing_key] = False
    is_playing = st.session_state.get(playing_key, False)
    titles = {period: title for period, title, *_ in milestones}

    def toggle_playback():
        playing = not st.session_state.get(playing_key, False)
        if playing:
            if st.session_state[period_key] == labels[-1]:
                st.session_state[period_key] = labels[0]
            st.session_state[tick_key] = monotonic()
        st.session_state[playing_key] = playing

    def select_period():
        st.session_state[playing_key] = False

    @st.fragment(run_every=3 if is_playing else None)
    def timeline():
        if is_playing != st.session_state.get(playing_key, False):
            st.rerun()
        if is_playing and monotonic() - st.session_state[tick_key] >= 2.8:
            index = labels.index(st.session_state[period_key])
            if index == len(labels) - 1:
                st.session_state[playing_key] = False
                st.rerun()
            st.session_state[period_key] = labels[index + 1]
            st.session_state[tick_key] = monotonic()

        selector, playback = st.columns([4, 1], vertical_alignment="bottom")
        with selector:
            chosen = st.selectbox(
                "Daniel 11 timeline period", labels,
                format_func=lambda period: f"{period} — {titles[period]}",
                key=period_key, on_change=select_period,
            )
        with playback:
            st.button("Pause timeline" if is_playing else "Play timeline",
                      key="daniel11_timeline_play", on_click=toggle_playback)
        render_historical_period(selected_country, milestones, labels, chosen, synchronized=True)

    timeline()


def render_historical_period(selected_country, milestones, labels, chosen, *, synchronized):
    item=next(m for m in milestones if m[0]==chosen)

    country_period_notes = {
        "Russia": {
            "World War I era":"The Russian Empire was a distinct political entity in this period. The published timeline here identifies Britain and the United States in the King of the South role; it does not identify the Russian Empire as the later Soviet or present-day Russian role.",
            "World War II":"The cited Witness explanation identifies Nazi Germany, not the Soviet Union, as the King of the North during this period. The Soviet Union was a separate wartime state.",
            "After World War II":"The Soviet Union is identified in the cited Witness explanation as taking the King of the North role after World War II. Russia was its largest constituent republic, but the USSR and the Russian Federation are not interchangeable state names.",
            "1991":"The Soviet Union dissolved. The cited explanation says the current identification with Russia emerged gradually, rather than automatically on the date of dissolution.",
            "2017":"The Russian government's ban on Jehovah's Witness activity is part of the historical reasoning discussed in the May 2020 Watchtower article.",
            "2018":"The published explanation says the Governing Body identified Russia and its allies as the current King of the North in 2018.",
            "2023–2025 published explanations":"The published identification remains Russia and its allies. Individual treaty partners are not thereby all assigned a prophetic role."
        },
        "Germany": {
            "World War II":"The May 2020 Watchtower explanation identifies Nazi Germany as the King of the North during World War II. This is a historical interpretation; modern Germany's borders are only a locator.",
            "After World War II":"West Germany joined NATO in 1955. Present-day Germany's NATO membership must not be confused with Nazi Germany's wartime government.",
            "2023–2025 published explanations":"Modern Germany is a NATO member. That political fact does not make it the King of the South or transfer Nazi Germany's historical identification to today's state."
        },
        "United States": {
            "World War I era":"The United States and Britain are presented in the published interpretation as the developing Anglo-American King of the South power.",
            "After World War II":"The United States was one of NATO's 12 founding members in 1949. This is a political treaty fact, distinct from the prophetic interpretation.",
            "2023–2025 published explanations":"The United States remains part of the Anglo-American World Power in the published Jehovah's Witness identification."
        },
        "United Kingdom": {
            "World War I era":"Britain and the United States are presented as the developing Anglo-American King of the South power.",
            "After World War II":"The United Kingdom was one of NATO's 12 founding members in 1949.",
            "2023–2025 published explanations":"Britain remains part of the Anglo-American World Power in the published Jehovah's Witness identification."
        },
        "Belarus": {
            "After World War II":"Belarus was part of the Soviet Union as the Byelorussian Soviet Socialist Republic; it was not then an independent CSTO member.",
            "1991":"Belarus became an independent state following the dissolution of the Soviet Union.",
            "2018":"Belarus is one example of a close Russian security partner, but the published identification of the King of the North is Russia and its allies as a group, not a separate prophetic title for Belarus."
        },
        "Kazakhstan": {
            "After World War II":"Kazakhstan was part of the Soviet Union as the Kazakh Soviet Socialist Republic; it was not then an independent CSTO member.",
            "1991":"Kazakhstan became independent as the Soviet Union dissolved.",
            "2023–2025 published explanations":"Kazakhstan's CSTO membership is a treaty fact; it does not by itself assign Kazakhstan a distinct prophetic identity."
        },
        "Kyrgyzstan": {
            "After World War II":"Kyrgyzstan was part of the Soviet Union as the Kirghiz Soviet Socialist Republic.",
            "1991":"Kyrgyzstan became independent as the Soviet Union dissolved.",
            "2023–2025 published explanations":"Kyrgyzstan's CSTO membership is a treaty fact, not a separate prophetic designation."
        },
        "Tajikistan": {
            "After World War II":"Tajikistan was part of the Soviet Union as the Tajik Soviet Socialist Republic.",
            "1991":"Tajikistan became independent as the Soviet Union dissolved.",
            "2023–2025 published explanations":"Tajikistan's CSTO membership is a treaty fact, not a separate prophetic designation."
        },
        "China": {
            "After World War II":"China was a separate state from the Soviet Union. Later political cooperation should not be projected backward onto the immediate postwar period.",
            "2023–2025 published explanations":"China is shown in the current map as a strategic-cooperation relationship, not as a member of the CSTO or as a country expressly named in Daniel's prophecy."
        },
        "India": {
            "2023–2025 published explanations":"India is represented as independently multi-aligned. Its relationships with Russia and the United States do not make it an exclusive member of either camp."
        },
        "North Korea": {
            "2023–2025 published explanations":"The Russia–North Korea Comprehensive Strategic Partnership Treaty entered into force in December 2024. That treaty is a documented bilateral relationship, not a direct prophetic identification."
        }
    }
    historical_views = {
        "World War I era": ("Anglo-American partnership",
            [("King of the South — Britain and United States",["USA","GBR"],"#991b24")], -45, 35,
            "The red territories show the Anglo-American power in the published interpretation. Modern borders are geographic references, not 1914 boundaries."),
        "World War II": ("Nazi Germany",
            [("King of the North — Nazi Germany",["DEU"],"#123c83")], 15, 51,
            "Blue marks the historical power identified in the cited Witness explanation. The present-day Germany outline is only a locator, not a reconstruction of Nazi-era borders."),
        "After World War II": ("Soviet Union and rival powers",
            [("King of the North — Soviet Union (approximate territory)",["RUS","UKR","BLR","MDA","EST","LVA","LTU","GEO","ARM","AZE","KAZ","UZB","TKM","KGZ","TJK"],"#123c83"),
             ("Rival Western alliance — NATO founding members",["USA","GBR","CAN","BEL","DNK","FRA","ISL","ITA","LUX","NLD","NOR","PRT"],"#991b24")], 30, 48,
            "Blue approximates the former Soviet Union's territory; red shows NATO's 12 founding members. These are modern country outlines, not exact historical borders."),
        "1991": ("Former Soviet region during transition",
            [("Former Soviet republics — historical territory, not a current bloc",["RUS","UKR","BLR","MDA","EST","LVA","LTU","GEO","ARM","AZE","KAZ","UZB","TKM","KGZ","TJK"],"#8b929b")], 60, 52,
            "Gray marks the former Soviet republics as a historical grouping during dissolution; it does not assign every successor state to either present-day king."),
        "2017": ("Russia and the 2017 ban",
            [("Russia — current role emerging in published explanation",["RUS"],"#123c83")], 90, 58,
            "Blue highlights Russia in connection with the 2017 ban discussed in the cited publication. It is not an exhaustive list of allies."),
        "2018": ("Russia and its allies — current identification",
            [("King of the North — Russia",["RUS"],"#123c83"),
             ("Associated ally shown separately — Belarus",["BLR"],"#6f91c5")], 70, 55,
            "Dark blue marks Russia; lighter blue marks one selected associated relationship for illustration. This is not a permanent or exhaustive ally roster."),
        "2023–2025 published explanations": ("Current identifications — both leading powers",
            [("King of the North — Russia",["RUS"],"#123c83"),
             ("Associated relationship — Belarus",["BLR"],"#6f91c5"),
             ("King of the South — United States and Britain",["USA","GBR"],"#991b24")], 5, 35,
            "The map distinguishes the two leading powers with dark blue and dark red, with a lighter blue for the selected associated relationship. The current ally roster is not exhaustively defined here.")
    }
    view_title, view_layers, view_lon, view_lat, view_note = historical_views[chosen]
    if synchronized:
        details, globe_column = st.columns([1, 2], gap="large")
    else:
        details = globe_column = st.container()
    with details:
        country_period_detail=country_period_notes.get(selected_country,{}).get(chosen)
        st.markdown("**Country + period research connection**")
        st.markdown("**"+selected_country+" · "+chosen+"**")
        if country_period_detail:
            st.write(country_period_detail)
        else:
            st.write("No country-specific historical note has been entered for this combination yet. The country profile and period summary remain available separately; no relationship is inferred where the source record does not support one.")
        st.caption("This combined view separates the cited Jehovah's Witness prophetic explanation from independently dated political and treaty history.")

        st.markdown("### "+item[0])
        st.markdown("**"+item[1]+"**")
        st.write(item[2])
        st.caption("Scripture / publication context: "+item[3])
        st.markdown("[Open the supporting publication]("+item[4]+")")
    with globe_column:
        st.markdown("**Historical globe focus: " + view_title + "**")
        boundary_context = st.checkbox(
            "Overlay historical territorial context (approximate modern-country outlines)",
            value=False, key="historical_boundary_context")
    historical_fig = go.Figure()
    # Fixed three trace slots let Plotly animate changing numbers of geopolitical groups.
    for slot in range(3):
        if slot < len(view_layers):
            layer_label,layer_codes,layer_color=view_layers[slot]
        else:
            layer_label,layer_codes,layer_color="No additional category",[],"#8b929b"
        historical_fig.add_trace(go.Choropleth(
            locations=layer_codes,z=[1]*len(layer_codes),locationmode="ISO-3",
            colorscale=[[0,layer_color],[1,layer_color]],showscale=False,
            marker_line_color="#f3dfad",marker_line_width=1.2,
            name=layer_label,hovertemplate="%{location}<extra>"+layer_label+"</extra>"))
    if not synchronized:
        frames=[]
        for frame_name,(frame_title,frame_layers,frame_lon,frame_lat,frame_note) in historical_views.items():
            frame_data=[]
            for slot in range(3):
                if slot < len(frame_layers):
                    label,codes,color=frame_layers[slot]
                else:
                    label,codes,color="No additional category",[],"#8b929b"
                frame_data.append(go.Choropleth(
                    locations=codes,z=[1]*len(codes),locationmode="ISO-3",
                    colorscale=[[0,color],[1,color]],showscale=False,
                    marker_line_color="#f3dfad",marker_line_width=1.2,
                    name=label,hovertemplate="%{location}<extra>"+label+"</extra>"))
            frames.append(go.Frame(name=frame_name,data=frame_data,
                traces=[0,1,2],
                layout=go.Layout(geo=dict(projection=dict(
                    type="orthographic",rotation=dict(lon=frame_lon,lat=frame_lat))))))
        historical_fig.frames = frames
    if boundary_context:
        context_codes = {
            "World War I era":["GBR","USA"],
            "World War II":["DEU"],
            "After World War II":["RUS","UKR","BLR","MDA","EST","LVA","LTU","GEO","ARM","AZE","KAZ","UZB","TKM","KGZ","TJK"],
            "1991":["RUS","UKR","BLR","MDA","EST","LVA","LTU","GEO","ARM","AZE","KAZ","UZB","TKM","KGZ","TJK"],
            "2017":["RUS"],
            "2018":["RUS","BLR"],
            "2023–2025 published explanations":["RUS","BLR","USA","GBR"]
        }.get(chosen,[])
        historical_fig.add_trace(go.Choropleth(
            locations=context_codes,z=[1]*len(context_codes),locationmode="ISO-3",
            colorscale=[[0,"rgba(246,211,128,0.08)"],[1,"rgba(246,211,128,0.08)"]],
            showscale=False,marker_line_color="#f6d380",marker_line_width=2.8,
            name="Historical territorial context (approximate)",
            hovertemplate="%{location}<extra>Approximate historical context</extra>"))

    historical_fig.update_geos(
        projection_type="orthographic",
        projection_rotation=dict(lon=view_lon,lat=view_lat),
        showland=True,landcolor="#929aa2",
        showcountries=True,countrycolor="#344354",countrywidth=.65,
        showocean=True,oceancolor="#142b44",
        showcoastlines=True,coastlinecolor="#344354",showframe=False)
    historical_fig.update_layout(
        height=500, margin=dict(l=0, r=0, t=12, b=0),
        paper_bgcolor="#0a1725", font_color="#eee4ce")
    if synchronized:
        historical_fig.update_layout(uirevision=chosen)
    else:
        historical_fig.update_layout(
            updatemenus=[dict(type="buttons",showactive=False,
                x=0.02,y=0.02,xanchor="left",yanchor="bottom",
                buttons=[
                    dict(label="▶ Play timeline",method="animate",
                        args=[None,{"frame":{"duration":1300,"redraw":True},
                                    "transition":{"duration":850},
                                    "fromcurrent":True,"mode":"immediate"}]),
                    dict(label="Ⅱ Pause",method="animate",
                        args=[[None],{"frame":{"duration":0,"redraw":False},
                                      "mode":"immediate","transition":{"duration":0}}])
                ])],
            sliders=[dict(active=labels.index(chosen),x=0.12,y=0.02,len=.84,
                currentvalue=dict(prefix="Historical period: "),
                steps=[dict(label=label,method="animate",
                    args=[[label],{"frame":{"duration":700,"redraw":True},
                                   "transition":{"duration":700},
                                   "mode":"immediate"}]) for label in labels])])
    with globe_column:
        st.plotly_chart(historical_fig, use_container_width=True, key="historical_kings_animated_globe")
        st.caption(view_note if synchronized else view_note + " Select another timeline period above to change the globe's focus.")

    with st.expander("View all historical milestones"):
        for date,title,detail,refs,url in milestones:
            st.markdown("**"+date+" — "+title+"**")
            st.write(detail)
            st.caption(refs)
            st.markdown("[Supporting publication]("+url+")")
    st.info("Interpretive boundary: this timeline presents the published identification and its historical reasoning. It does not assign every modern country to a prophetic king, and it does not turn today’s treaty or strategic partners into a permanent prophetic roster.")
