"""1914: synchronized historical geography, Bible study, and Witness chronology."""
import plotly.graph_objects as go
import streamlit as st

from network_language import translate as network_translate
from photodrama_locale import translate as study_translate
from view_only import view_chart

def t(text):
    # Resolve the explicit query locale before the remembered network language.
    locale = st.query_params.get("lang", st.session_state.get("ns_network_language", "en"))
    return study_translate(text, locale, network_translate)


# Historical locations are not coordinates of heavenly events.
EVENTS = {
    "appointed_times": {
        "date": "607 BCE (Witness chronology)",
        "title": "Start of the appointed times",
        "kind": "Jehovah’s Witness interpretation",
        "detail": "Jehovah’s Witnesses date the beginning of the seven times to October 607 BCE in connection with Jerusalem’s desolation. Conventional historical chronology places the destruction in 587/586 BCE.",
        "reference": "Daniel 4:20–26; Luke 21:24",
        "places": [("Jerusalem", 35.23, 31.78)],
    },
    "premiere": {
        "date": "January 11, 1914",
        "title": "Photo-Drama of Creation premieres",
        "kind": "Documented history",
        "detail": "The Bible Students premiered their eight-hour audiovisual Bible education program in New York City. The presentation combined recorded speech and music, color slides and motion pictures, covering the biblical account from creation onward. Its premiere preceded the outbreak of World War I.",
        "reference": "Genesis 1; Matthew 24:14; Daniel 12:4",
        "places": [("New York City", -74.01, 40.71)],
    },
    "britain": {
        "date": "By July 1914",
        "title": "Photo-Drama reaches Great Britain",
        "kind": "Documented history",
        "detail": "Watch Tower archival accounts report showings in London and Glasgow by July. The month-level record does not establish their precise order relative to the July declaration of war.",
        "reference": "Matthew 24:14",
        "places": [("London", -0.13, 51.51), ("Glasgow", -4.25, 55.86)],
    },
    "war": {
        "date": "July 28, 1914",
        "title": "World War I begins",
        "kind": "Documented history",
        "detail": "Austria-Hungary declared war on Serbia, marking the beginning of World War I. This was more than six months after the January premiere. The Witness connection to Matthew 24:7 is a prophetic interpretation of the historical event.",
        "reference": "Matthew 24:7",
        "places": [("Vienna — political context", 16.37, 48.21), ("Serbia — country context", 20.78, 44.02)],
    },
    "september": {
        "date": "September 1914",
        "title": "Further European showings",
        "kind": "Documented history",
        "detail": "Watch Tower archives report that the presentation had reached Denmark, Finland, Germany, Sweden and Switzerland in September. These are country-level locations, not verified individual screening venues.",
        "reference": "Matthew 24:14",
        "places": [("Denmark (country)", 10.0, 56.0), ("Finland (country)", 26.0, 64.0),
                   ("Germany (country)", 10.4, 51.1), ("Sweden (country)", 16.0, 62.0),
                   ("Switzerland (country)", 8.2, 46.8)],
    },
    "kingdom": {
        "date": "October 1914",
        "title": "End of the appointed times",
        "kind": "Jehovah’s Witness interpretation",
        "detail": "Jehovah’s Witnesses understand the seven times to have ended in October 1914 and Christ to have begun ruling as King in heaven. This is a theological interpretation, not the location or date of a geographically observable event.",
        "reference": "Daniel 4:25; Luke 21:24; Daniel 2:44; Revelation 12:10",
        "places": [],
    },
    "oceania": {
        "date": "By October 1914",
        "title": "Photo-Drama reaches Australia and New Zealand",
        "kind": "Documented history",
        "detail": "The archival account records showings in Australia and New Zealand by October. Exact screening dates and venues are not asserted here.",
        "reference": "Matthew 24:14; Daniel 12:4",
        "places": [("Australia (country)", 134.0, -25.0), ("New Zealand (country)", 172.5, -41.2)],
    },
}

SOURCES = {
    "Photo-Drama premiere and international distribution — Watch Tower archives": "https://wol.jw.org/en/wol/d/r1/lp-e/302014025",
    "Photo-Drama production history — Watch Tower archives": "https://wol.jw.org/en/wol/d/r1/lp-e/2014130",
    "World War I historical chronology — Imperial War Museums": "https://www.iwm.org.uk/sites/default/files/press-release/4_August_1914_Factsheet.pdf",
    "Witness explanation of Daniel 4 and 1914": "https://www.jw.org/en/bible-teachings/questions/daniel-4-bible-chronology-1914/",
    "Jerusalem archaeological chronology — PNAS": "https://doi.org/10.1073/pnas.2321024121",
}

SCRIPTURES = {
    "Daniel 4:20–26": ("daniel/4", "Daniel directly explains the tree dream in relation to Nebuchadnezzar; the longer application is a Witness interpretation."),
    "Luke 21:24": ("luke/21", "Jesus refers to Jerusalem and the appointed times of the nations."),
    "Revelation 12:6, 14": ("revelation/12", "The two expressions provide the basis for the 360-day symbolic time in the Witness calculation."),
    "Numbers 14:34; Ezekiel 4:6": ("ezekiel/4", "The day-for-a-year principle is applied to the seven times in Witness interpretation."),
    "Matthew 24:7, 14": ("matthew/24", "War and preaching are discussed in the discourse; Witnesses relate these passages to events and Bible education in 1914."),
    "Daniel 12:4": ("daniel/12", "Witnesses connect the increase in knowledge with expanding Bible understanding and education."),
    "Genesis 1": ("genesis/1", "The creation account provides the starting theme of the educational presentation; Scripture circulated internationally long before 1914."),
}

def elapsed_bce_ce(bce, ce):
    """Elapsed years crossing BCE to CE in historical year numbering."""
    if bce < 1 or ce < 1:
        raise ValueError("BCE and CE year numbers must be positive")
    return bce + ce - 1

def timeline_figure(selected, focus=None):
    fig = go.Figure()
    for key, event in EVENTS.items():
        if not event["places"]:
            continue
        places = event["places"]
        active = key == selected
        fig.add_trace(go.Scattergeo(
            lon=[p[1] for p in places], lat=[p[2] for p in places],
            text=[t(p[0]) for p in places], customdata=[key] * len(places),
            mode="markers+text" if active else "markers",
            textposition="top center",
            marker=dict(size=15 if active else 8, color="#f7ca64" if active else "#849ab6",
                        line=dict(width=1, color="#ffffff")),
            hovertemplate="%{text}<br>"+t(event["date"])+"<extra></extra>", showlegend=False,
        ))
    places = EVENTS[selected]["places"]
    lon, lat = focus or ((places[0][1], places[0][2]) if places else (0, 20))
    fig.update_geos(projection_type="orthographic",
                    projection_rotation_lon=lon, projection_rotation_lat=lat,
                    showland=True, landcolor="#263c57", showocean=True, oceancolor="#101e30",
                    showcountries=True, countrycolor="#708399", showframe=False)
    fig.update_layout(height=400, margin=dict(l=0,r=0,t=0,b=0), clickmode="event+select",
                      paper_bgcolor="rgba(0,0,0,0)", uirevision=f"{selected}:{lon}:{lat}")
    return fig

def photodrama_study(key="prophecy_1914"):
    st.subheader(t("1914 — Photo-Drama of Creation, world events and prophecy"))
    st.caption(t("The January premiere came before the July outbreak of war; the October Kingdom milestone is a separate Witness interpretation."))
    for col, event_id in zip(st.columns(3), ("premiere", "war", "kingdom")):
        event = EVENTS[event_id]
        with col:
            with st.container(border=True):
                st.markdown("**"+t(event["date"])+"**")
                st.write(t(event["title"]))
                st.caption(t(event["kind"]))
    st.markdown("#### "+t("The seven times and the BCE–CE calculation"))
    first, second = st.columns(2)
    with first:
        st.latex(r"7\times360=2{,}520")
        st.caption(t("Symbolic days, understood as years by Jehovah’s Witnesses"))
    with second:
        st.latex(r"607+1914-1=2{,}520")
        st.caption(t("Subtract one because historical BCE/CE numbering has no year zero."))
    st.info(t("The arithmetic is correct for the Witness starting date; mainstream historians date Jerusalem’s destruction to 587/586 BCE. The dating and prophetic application are not established by the arithmetic alone."))

    event_key = f"{key}_event"
    globe_key = f"{key}_globe"
    focus_key = f"{key}_focus"
    def choose_event():
        st.session_state[focus_key] = None

    def choose_marker():
        points = st.session_state.get(globe_key, {}).get("selection", {}).get("points", [])
        if points:
            point = points[-1]
            selected = point.get("customdata")
            if isinstance(selected, str) and selected in EVENTS:
                st.session_state[event_key] = selected
                if point.get("lon") is not None and point.get("lat") is not None:
                    st.session_state[focus_key] = (point["lon"], point["lat"])
                else:
                    st.session_state[focus_key] = None

    # Capture localized option strings now; Streamlit can evaluate format_func
    # outside the current script context when serializing widget selections.
    event_labels = {event_id: t(event["date"]) + " — " + t(event["title"])
                    for event_id, event in EVENTS.items()}
    left, right = st.columns([1, 2])
    with left:
        chosen = st.selectbox(t("Explore the timeline"), list(EVENTS), index=1, key=event_key,
                              format_func=event_labels.__getitem__, on_change=choose_event)
        event = EVENTS[chosen]
        st.markdown("**"+t(event["title"])+"**")
        st.caption(t(event["kind"]))
        st.write(t(event["detail"]))
        st.write(t(event["reference"]))
        if not event["places"]:
            st.caption(t("No geographic marker is assigned to this theological event."))
    with right:
        view_chart(timeline_figure(chosen, st.session_state.get(focus_key)), use_container_width=True,
                   key=globe_key, on_select=choose_marker, selection_mode="points")
        st.caption(t("Select a timeline milestone to rotate the globe or select a visible marker to open the related milestone. Gold marks the selected historical geography. Country markers are approximate context, not exact screening venues or historical borders."))
    st.write(t("Watch Tower records report more than nine million viewers in the first year. This was a major step in international audiovisual Bible education, not the first worldwide circulation of Genesis or the beginning of all Bible preaching."))
    with st.expander(t("Scripture connections and interpretation")):
        for reference, (path, explanation) in SCRIPTURES.items():
            st.markdown("**"+t(reference)+"**")
            st.write(t(explanation))
            st.link_button(t("Read the passage"), "https://www.jw.org/en/library/bible/study-bible/books/"+path+"/")
    with st.expander(t("Historical records and chronology sources")):
        for label, url in SOURCES.items():
            st.link_button(t(label), url)
