from pathlib import Path
import re
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

ROOT = Path(__file__).resolve().parent
st.set_page_config(page_title="Scripture", page_icon="🌍", layout="wide")
st.markdown("""<style>
.stApp {background: radial-gradient(ellipse at top, #203c50, #0a1725 75%); color: #eef2f5;}
[data-testid="stHeader"] {background: #0a1725;}
h1,h2,h3 {color: #e8c98d !important;}
[data-testid="stMetric"] {background: #172e40; border: 1px solid #385062; border-radius: 10px; padding: 12px;}
[data-testid="stCaptionContainer"] {color: #bacbd8;}
a {color: #91d5ef !important;}
.st-key-timeline_mobile {display:none;}
@media (max-width:700px) {
[data-testid="stHorizontalBlock"] {flex-wrap:wrap!important;}
[data-testid="stHorizontalBlock"] > [data-testid="stColumn"] {flex:1 1 100%!important;width:100%!important;min-width:0!important;}
.st-key-timeline_desktop {display:none!important;}
.st-key-timeline_mobile {display:block!important;}
}
</style>""", unsafe_allow_html=True)


from globe import globe
if "atlas_open" not in st.session_state:
    st.session_state.atlas_open = False
if not st.session_state.atlas_open:
    import base64
    cave = base64.b64encode((ROOT / "welcome_cavern.jpg").read_bytes()).decode()
    st.markdown(f"""<style>
    .stApp {{background: #090807 url('data:image/jpeg;base64,{cave}') center center / cover fixed no-repeat;}}
    [data-testid="stHeader"] {{background:transparent;}}
    [data-testid="stMainBlockContainer"] {{padding-top:1.2rem;padding-bottom:1rem;}}
    [data-testid="stBaseButton-primary"] {{background:linear-gradient(110deg,#b29259,#e1c58c,#b29259);color:#211a10;border:1px solid #dfc48e;box-shadow:0 0 20px #b2925930;}}
    .welcome-topics {{display:flex;justify-content:center;gap:clamp(12px,5vw,70px);color:#e8c98d;flex-wrap:wrap;text-align:center;font-size:clamp(1rem,2vw,1.35rem);}}
    .welcome-topics svg {{display:block;margin:0 auto 5px;width:32px;height:32px;fill:none;stroke:currentColor;stroke-width:1.5;}}
    </style>""", unsafe_allow_html=True)
    st.markdown('<div style="text-align:center;letter-spacing:.2em;color:#c8b58e">AN INTERACTIVE HISTORICAL ATLAS</div><h1 style="text-align:center;letter-spacing:.28em;font-size:clamp(2rem,6vw,4rem)">SCRIPTURE</h1>', unsafe_allow_html=True)
    import streamlit.components.v1 as components
    entrance = components.declare_component("scripture_entrance", path=str(ROOT / "entrance_component"))
    if entrance(config={"lon":34}, texture=base64.b64encode((ROOT / "earth_texture.jpg").read_bytes()).decode(), key="welcome_entrance_"+str(st.session_state.get("entrance_generation",0)), default=False):
        st.session_state.atlas_open = True
        st.rerun()
    st.markdown('<p style="text-align:center;color:#e4cca0">Click the globe to discover the geographical and historical world of the Bible.</p>', unsafe_allow_html=True)
    st.markdown('''<div class="welcome-topics"><span><svg viewBox="0 0 24 24"><path d="M12 5Q6 2 2 5v15q5-3 10 0 5-3 10 0V5q-5-3-10 0v15"/></svg>Scripture</span><span><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"/><ellipse cx="12" cy="12" rx="5" ry="10"/><path d="M2 12h20M5 6h14M5 18h14"/></svg>Geography</span><span><svg viewBox="0 0 24 24"><path d="M2 8l10-6 10 6H2zm2 12h16M2 22h20M6 9v10m6-10v10m6-10v10"/></svg>Archaeology</span></div>''', unsafe_allow_html=True)
    st.stop()

if st.button("← Home", key="atlas_home"):
    st.session_state.atlas_open = False
    st.session_state.entrance_generation = st.session_state.get("entrance_generation",0)+1
    st.rerun()

@st.cache_data
def load():
    books = pd.read_csv(ROOT / "bible_books_combined.csv", encoding="utf-8-sig").fillna("")
    places = pd.read_csv(ROOT / "places.csv").fillna("")
    events = pd.read_csv(ROOT / "events.csv").fillna("")
    return books, places, events

books, places, events = load()
places_by_id = places.set_index("place_id")

def find_writing_place(raw):
    s = str(raw).lower()
    # Approximate location resolution; do not geocode broad regions as exact sites.
    rules = [
        ("plains of moab", "moab"), ("shushan", "shushan"),
        ("syrian antioch", "antioch"), ("caesarea", "caesarea"),
        ("jerusalem", "jerusalem"), ("near jerusalem", "jerusalem"),
        ("ephesus", "ephesus"), ("corinth", "corinth"),
        ("patmos", "patmos"), ("rome", "rome"),
        ("babylon", "babylon"), ("macedonia", "macedonia"),
        ("samaria", "samaria"), ("egypt", "egypt"),
        ("judah", "judah"), ("israel", "israel"),
        ("canaan", "canaan"),
    ]
    for label, key in rules:
        if label in s:
            return key
    return ""  # Wilderness/unknown location: don't invent a precise point.

books["writer_place_id"] = books["Place Written"].map(find_writing_place)
books["testament"] = books["Scripture Division"].map({"Hebrew Scriptures":"Old Testament / Hebrew Scriptures", "Greek Scriptures":"New Testament / Greek Scriptures"})

st.title("Scripture")
st.caption("Explore scripture, geography and physical evidence • approximate historical coordinates")
areas = ["Context and authorship", "Religious traditions", "Kingdoms and royal history", "Messianic lineage and people", "Comparative canon", "Prophecy", "Bible writers", "Historical sources", "Archaeology"]
page = st.session_state.get("atlas_page","Atlas")
nav_left, nav_mid, nav_right = st.columns(3)
for col,label,target in [(nav_left,"BIBLE PROPHECY","Prophecy"),(nav_mid,"ARCHAEOLOGY","Archaeology"),(nav_right,"ADDITIONAL WRITINGS","Comparative canon")]:
    if col.button(label,use_container_width=True,type="primary"):
        st.session_state.atlas_page=target
        st.rerun()
if page != "Atlas":
    if st.button("← Return to Bible atlas"):
        st.session_state.atlas_page="Atlas"
        st.rerun()
    workspace = st.selectbox("Choose research area", areas, index=areas.index(page))
    if workspace == "Archaeology":
        from archaeology import load_evidence, research_panel
        evidence = load_evidence(ROOT)
        research_panel(evidence,evidence)
    elif workspace == "Context and authorship":
        from context_research import context_panel, authorship_panel
        context_panel()
        authorship_panel()
    elif workspace == "Religious traditions":
        from traditions import traditions_panel
        traditions_panel()
    elif workspace == "Kingdoms and royal history":
        from royal_history import royal_history_panel
        royal_history_panel()
    elif workspace == "Comparative canon":
        from canon import canon_panel
        canon_panel()
    elif workspace == "Prophecy":
        from prophecy import prophecy_panel
        prophecy_panel()
    elif workspace == "Bible writers":
        from writers import writers_panel
        writers_panel()
    elif workspace == "Historical sources":
        from historical_sources import historical_sources_panel
        historical_sources_panel()
    else:
        from people_research import people_panel
        people_panel()
    st.stop()
with st.expander("More research workspaces"):
    for area in areas:
        if st.button(area,key="nav_"+area):
            st.session_state.atlas_page=area
            st.rerun()

a,b,c,d = st.columns(4)
a.metric("Bible books", len(books))
b.metric("Mapped places", len(places))
c.metric("Event records", len(events))
d.metric("Research mode", "Atlas")
filters, map_panel, insights = st.columns([1.15, 3.2, 1.15], gap="medium")
divisions = books["testament"].dropna().unique().tolist()
book_choices, chosen_writers = [], []
for col, division, label in [(filters,"Hebrew Scriptures","Old Testament"),(insights,"Greek Scriptures","New Testament")]:
    subset = books[books["Scripture Division"] == division]
    with col:
        st.subheader(label)
        st.caption(f"{len(subset)} books")
        picked = st.multiselect("Books",subset["Book Name"].tolist(),key="books_"+division)
        pool = subset[subset["Book Name"].isin(picked)] if picked else subset
        writers = sorted({w.strip() for raw in pool["Writer(s)"] for w in re.split(r";| and ",str(raw)) if w.strip()})
        st.caption(f"{len(writers)} listed writer labels")
        chosen = st.multiselect("Writers",writers,key="writers_"+division)
        if picked or chosen:
            pool = pool[pool["Writer(s)"].apply(lambda x: not chosen or any(w in str(x) for w in chosen))]
            book_choices.extend(pool["Book Name"].tolist())
selected_books = books["Book Name"].tolist()
advanced = st.expander("Map and historical layer controls")
with advanced:
    show_writing = st.checkbox("Where books were written", value=True)
    show_events = st.checkbox("Where events occurred", value=True)
    focus = st.selectbox("Focus location", ["Eastern Mediterranean (overview)"] + places["name"].tolist())
    view = st.radio("Map view", ["Globe", "World map"])
    zoom = st.slider("Map zoom", 0.7, 12.0, 1.0, 0.1)
    if st.button("Reset map view"):
        st.session_state["map_reset"] = st.session_state.get("map_reset", 0) + 1

selected = books[books["Book Name"].isin(book_choices or selected_books)].copy()
selected = selected[selected["Writer(s)"].apply(lambda x: not chosen_writers or any(w in str(x) for w in chosen_writers))]
selected_events = events[events["book"].isin(selected["Book Name"])].copy()

if focus == "Eastern Mediterranean (overview)":
    center_lat, center_lon = 32, 34
else:
    row = places[places["name"] == focus].iloc[0]
    center_lat, center_lon = float(row["latitude"]), float(row["longitude"])

from archaeology import load_evidence, filter_evidence, add_evidence_layer, research_panel
arch = load_evidence(ROOT)
with advanced:
    show_arch = st.checkbox("Archaeological evidence", value=True)
    year_min, year_max = int(events.year_sort.min()), int(events.year_sort.max())
    years = st.slider("Event years (negative = BCE)", year_min, year_max, (year_min, year_max))
    selected_events = selected_events[selected_events.year_sort.between(*years)]
    arch_place = st.selectbox("Archaeology region", ["Follow globe focus", "All regions"] + sorted({x for raw in arch.related_places for x in raw.split(";")}))
    arch_event = st.selectbox("Archaeology event connection", ["All linked topics"] + selected_events["event_name"].tolist())
focus_arch = focus.split(" (")[0] if arch_place == "Follow globe focus" else arch_place
if focus_arch in ("Eastern Mediterranean", "All regions"): focus_arch = ""
event_ids = selected_events.loc[selected_events.event_name == arch_event, "event_id"].tolist()
arch_filtered = filter_evidence(arch, selected["Book Name"].tolist(), focus_arch, event_ids)
from history import history_controls, history_timeline
with advanced:
    historical_period = st.slider("Historical period (BCE / CE)", -4100, 100, (-4100, 100))
    local_only = st.checkbox("Historical records near focus")
    historical, historical_markers = history_controls(ROOT, divisions, focus, historical_period, center_lat, center_lon, local_only)
fig = go.Figure()
if show_writing:
    plotted = selected[selected["writer_place_id"].isin(places_by_id.index)].copy()
    if not plotted.empty:
        plotted["latitude"] = plotted["writer_place_id"].map(places_by_id["latitude"])
        plotted["longitude"] = plotted["writer_place_id"].map(places_by_id["longitude"])
        plotted["details"] = plotted.apply(lambda r: f"<b>{r['Book Name']}</b><br>Writer(s): {r['Writer(s)']}<br>Written: {r['Place Written']}<br>Completed: {r['Writing Completed (BCE/CE by division)']} ({'BCE' if r['Scripture Division']=='Hebrew Scriptures' else 'CE'})", axis=1)
        fig.add_trace(go.Scattergeo(lat=plotted["latitude"], lon=plotted["longitude"], text=plotted["details"], hoverinfo="text", mode="markers", name="Writing location", marker=dict(size=9, color="#3cbbe6", opacity=.8, line=dict(width=1, color="white"))))
if show_events and not selected_events.empty:
    mapped = selected_events[selected_events["place_id"].isin(places_by_id.index)].copy()
    mapped["latitude"] = mapped["place_id"].map(places_by_id["latitude"])
    mapped["longitude"] = mapped["place_id"].map(places_by_id["longitude"])
    mapped["details"] = mapped.apply(lambda r: f"<b>{r['event_name']}</b><br>{r['reference']}<br>{r['period_label']}<br>{r['summary']}", axis=1)
    fig.add_trace(go.Scattergeo(lat=mapped["latitude"], lon=mapped["longitude"], text=mapped["details"], hoverinfo="text", mode="markers", name="Event location", marker=dict(size=12, color="#ef9c3d", opacity=.85, symbol="diamond", line=dict(width=1, color="white"))))
if show_arch:
    add_evidence_layer(fig, arch_filtered)
geo = dict(projection_type="natural earth" if view == "World map" else "orthographic", projection_scale=zoom, showland=True, landcolor="#b2b59a", showocean=True, oceancolor="#143e56", showlakes=True, lakecolor="#143e56", showcountries=True, countrycolor="#738779", showcoastlines=True, coastlinecolor="#83938a", bgcolor="#0a1725", showframe=False)
if view == "Globe":
    geo["projection_rotation"] = dict(lon=center_lon, lat=center_lat)
else:
    geo["center"] = dict(lon=center_lon, lat=center_lat)
fig.update_geos(**geo)
fig.update_layout(height=590, margin=dict(l=0,r=0,t=10,b=10), paper_bgcolor="#0a1725", font_color="#eef2f5", legend=dict(orientation="h", x=0,y=-.02,bgcolor="rgba(0,0,0,0)"), dragmode="pan")
fig.add_trace(go.Scattergeo(lat=[center_lat], lon=[center_lon], mode="markers", marker=dict(symbol="star",size=17,color="#f5ce72"),name="Selected focus"))
with map_panel:
    st.subheader("Interactive atlas")
    markers=[]
    for trace in fig.data:
        for i,(la,lo) in enumerate(zip(trace.lat,trace.lon)):
            marker=trace.marker
            txt=trace.text[i] if trace.text is not None else trace.name
            markers.append(dict(lat=float(la),lon=float(lo),color=marker.color if isinstance(marker.color,str) else "#e8c98d",symbol=marker.symbol or "circle",text=re.sub(r"<[^>]+>"," ",str(txt))))
    markers.extend(historical_markers)
    for m in historical_markers:
        fig.add_trace(go.Scattergeo(lat=[m["lat"]],lon=[m["lon"]],text=[m["text"]],mode="markers",marker=dict(color=m["color"],size=10),showlegend=False))
    if view == "Globe":
        globe(points=markers,lat=center_lat,lon=center_lon,zoom=zoom)
    else:
        st.plotly_chart(fig, use_container_width=True)
    if view == "Globe":
        st.caption("Drag with a mouse or finger to turn the globe. It stays where you leave it. Select Rotate globe to resume spinning. Scroll or use + and − to zoom.")
    st.caption("Gold star = selected focus. Hover over markers for details. Coordinates are approximate.")
st.subheader("Entire Bible — horizontal chronology")
from chronology import completion_range
timeline = go.Figure()
for division,label,color in [("Hebrew Scriptures","Hebrew Scriptures","#d4aa52"),("Greek Scriptures","Greek Scriptures","#60a5fa")]:
    points=[]
    for _,r in books[books["Scripture Division"]==division].iterrows():
        bounds=completion_range(r["Writing Completed (BCE/CE by division)"],division=="Hebrew Scriptures")
        if bounds is not None:
            points.append((sum(bounds)/2,r["Book Name"],r["Time Covered"],r["Writer(s)"]))
    timeline.add_trace(go.Scatter(x=[p[0] for p in points],y=[label]*len(points),text=[p[1] for p in points],customdata=[[p[2],p[3]] for p in points],mode="markers",name=label,marker=dict(color=color,size=10),hovertemplate="%{text}<br>Time covered: %{customdata[0]}<br>Writer: %{customdata[1]}<extra></extra>"))
timeline.add_trace(go.Scatter(x=events.year_sort,y=["Recorded events"]*len(events),text=events.event_name,mode="markers",name="Recorded events",marker=dict(color="#ef9c3d",size=10),hovertemplate="%{text}<extra></extra>"))
timeline.update_layout(height=300,xaxis_title="Year (negative = BCE; positive = CE)",paper_bgcolor="#0a1725",plot_bgcolor="#0a1725",font_color="#eef2f5",legend=dict(orientation="h"),margin=dict(l=10,r=10,t=20,b=40))
with st.container(key="timeline_desktop"):
    st.plotly_chart(timeline,use_container_width=True,key="desktop_chronology")
with st.container(key="timeline_mobile"):
    vertical=go.Figure()
    for trace in timeline.data:
        vertical.add_trace(go.Scatter(x=list(trace.y),y=list(trace.x),text=trace.text,customdata=trace.customdata,mode="markers",name=trace.name,marker=trace.marker,hovertemplate=trace.hovertemplate))
    vertical.update_layout(height=720,yaxis=dict(title="Year (BCE / CE)",autorange="reversed"),xaxis=dict(side="top",tickangle=-25),paper_bgcolor="#0a1725",plot_bgcolor="#0a1725",font_color="#eef2f5",showlegend=False,margin=dict(l=45,r=10,t=100,b=20))
    st.plotly_chart(vertical,use_container_width=True,key="mobile_chronology")
st.caption("All books with parseable completion dates; hover for time covered and writers. Event coverage is currently partial.")
with st.expander("Detailed historical timeline"):
    history_timeline(historical,selected_events,period=historical_period,writing=selected)
with st.expander("Historical people, nations and events"):
    st.dataframe(historical,hide_index=True,use_container_width=True)
with st.expander("Location insights"):
    st.subheader("Location insights")
    st.write(f"**{focus}**")
    st.caption(f"{len(arch_filtered)} matching archaeological records")
    if not arch_filtered.empty:
        st.markdown("**Featured evidence**")
        from archaeology import featured_evidence
        featured_evidence(arch_filtered)
    else:
        st.caption("No curated evidence matches these filters.")
    with st.expander("Book / writer details", expanded=False):
        if selected.empty:
            st.warning("No books match these filters.")
        else:
            detail_book = st.selectbox("Inspect a book", selected["Book Name"].tolist())
            row = selected[selected["Book Name"] == detail_book].iloc[0]
            st.write(f"**Writer(s):** {row['Writer(s)']}")
            st.write(f"**Writing location:** {row['Place Written'] or 'Not specified'}")
            st.write(f"**Writing completed:** {row['Writing Completed (BCE/CE by division)']}")
            st.write(f"**Time covered:** {row['Time Covered'] or 'Not specified'}")
            if detail_book == "Hebrews":
                st.caption("The supplied JW.org table attributes Hebrews to Paul; authorship is disputed in broader scholarship.")
with st.expander("Event detail / video"):
    st.subheader("Event detail / video")
    if selected_events.empty:
        st.write("No event records for the current selection. Add more rows to events.csv.")
    else:
        local_events = selected_events[selected_events["place_id"] == places.loc[places["name"] == focus, "place_id"].iloc[0]] if focus in places["name"].values else selected_events
        event_options = local_events if not local_events.empty else selected_events
        event_name = st.selectbox("Choose an event", event_options["event_name"].tolist())
        event = selected_events[selected_events["event_name"] == event_name].iloc[0]
        st.write(f"**Scripture:** {event['reference']}")
        st.write(f"**When:** {event['period_label']}")
        st.write(f"**What happened:** {event['summary']}")
        st.write(f"**Location confidence:** {event['location_confidence']}")
        if str(event["video_url"]).strip().startswith(("https://", "http://")):
            st.video(event["video_url"])
        elif str(event["video_url"]).strip() and (ROOT / str(event["video_url"])).is_file():
            st.video(str(ROOT / event["video_url"]))
            st.caption("Animated study presentation, not photorealistic reenactment. Use the player fullscreen control.")
        else:
            st.caption("No video attached.")

st.subheader("📊 Research tables")
with st.expander("Bible books — filterable data", expanded=False):
    st.dataframe(selected.drop(columns=["writer_place_id", "testament"]), use_container_width=True, hide_index=True)
with st.expander("Events — editable in events.csv", expanded=False):
    st.dataframe(selected_events, use_container_width=True, hide_index=True)
st.download_button("Download filtered books CSV", selected.drop(columns=["writer_place_id", "testament"]).to_csv(index=False).encode("utf-8-sig"), "filtered_bible_books.csv", "text/csv")
st.caption("Starter project: the source book table has 66 records, but the event layer currently has only 9 examples. Dates follow the supplied source's chronology and are not independent historical verification.")
