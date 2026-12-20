from view_only import view_chart
from network_language import translate as t
"""Link Babylon's prophecy timeline to its historical geography."""

import plotly.graph_objects as go
import streamlit as st

from historical_globes import base, territory

OVERVIEW = "All timeline events"
LOCATIONS = {"Babylon": (44.42, 32.54), "Jerusalem": (35.23, 31.78)}
EVENT_LOCATIONS = {
    "Historical city": ("Babylon",),
    "Isaiah and Cyrus": ("Babylon", "Jerusalem"),
    "Persian conquest": ("Babylon",),
    "Decline of Babylon": ("Babylon",),
}


def babylon_timeline_globe(rows, left, center):
    events = {event.subject: event for event in rows.itertuples(index=False)}
    locations_by_event = {
        name: EVENT_LOCATIONS.get(name, ()) for name in events
    }
    events_by_location = {
        location: [name for name, places in locations_by_event.items() if location in places]
        for location in LOCATIONS
    }

    def choose_event():
        locations = locations_by_event.get(st.session_state["babylon_timeline_event"], ())
        st.session_state["babylon_map_focus"] = locations[0] if locations else None

    def choose_location():
        event = st.session_state.get("babylon_historical_globe", {})
        points = event.get("selection", {}).get("points", [])
        if points:
            location = points[-1].get("customdata")
            related = events_by_location.get(location)
            if related:
                st.session_state["babylon_map_focus"] = location
                if st.session_state.get("babylon_timeline_event") not in related:
                    st.session_state["babylon_timeline_event"] = related[0]

    with left:
        st.markdown("**"+t("Vertical timeline")+"**")

        def event_label(name):
            return f"{t(events[name].period)} — {t(name)}" if name in events else t(name)

        selected = st.radio(
            t("Timeline event"), [OVERVIEW, *events], format_func=event_label,
            key="babylon_timeline_event", on_change=choose_event,
        )
        if selected in events:
            event = events[selected]
            st.caption(t(event.kind))
            st.markdown(f"**{event.reference}**")
            st.write(t(event.context))
            st.write(t(event.application))
            if not locations_by_event[selected]:
                st.caption(t("This symbolic entry has no assigned map location."))

    focus = st.session_state.get("babylon_map_focus") if selected != OVERVIEW else None
    with center:
        fig = go.Figure()
        territory(fig, t("Neo-Babylonian empire — schematic"), "#c9a568", [
            (35, 31), (35, 35), (39, 37), (44, 36), (48, 31),
            (47, 29), (43, 30), (39, 32), (35, 31),
        ])
        fig.add_trace(go.Scattergeo(
            lon=[43.15], lat=[36.36], text=[t("Nineveh")], mode="markers+text",
            textposition="top center", marker=dict(size=9, color="#a5ac96"),
            hovertemplate=t("Nineveh")+" · "+t("Regional context")+"<extra></extra>", showlegend=False,
        ))
        names = list(LOCATIONS)
        fig.add_trace(go.Scattergeo(
            lon=[LOCATIONS[name][0] for name in names],
            lat=[LOCATIONS[name][1] for name in names],
            customdata=names, text=[t(name) for name in names], mode="markers+text",
            textposition="top center",
            marker=dict(
                size=[20 if name == focus else 13 for name in names],
                color=["#ffe292" if name == focus else "#b87845" for name in names],
                line=dict(color="#fff1c5", width=2),
            ),
            hovertemplate="%{text}<extra>"+t("Show related timeline events")+"</extra>",
            showlegend=False,
        ))
        base(fig, *LOCATIONS.get(focus, (40, 32)))
        fig.update_layout(clickmode="event+select", uirevision=f"{selected}:{focus}")
        view_chart(
            fig, use_container_width=True, key="babylon_historical_globe",
            on_select=choose_location, selection_mode="points",
        )
        st.caption(t("Select a Babylon or Jerusalem marker to see related timeline events. The empire outline is schematic."))
        if focus:
            st.markdown("**"+t("Timeline events related to")+" "+t(focus)+"**")
            for name in events_by_location[focus]:
                st.write(event_label(name))
        st.markdown("**"+t("Daniel 2:44–45 — God’s Kingdom replaces human kingdoms.")+"**")
