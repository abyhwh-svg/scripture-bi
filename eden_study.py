"""Genesis 2 geography using modern river courses as reference points."""

import json
from pathlib import Path

import plotly.graph_objects as go
import streamlit as st

from view_only import view_chart

RIVER_DATA = Path(__file__).parent / "assets" / "study" / "eden-rivers.json"


def eden_map(north):
    rivers = json.loads(RIVER_DATA.read_text(encoding="utf-8"))
    fig = go.Figure()
    colors = {"Euphrates": "#67dcff", "Tigris": "#82f4bc", "Murat": "#67dcff", "Shatt al Arab": "#a3c3d8"}
    for name, segments in rivers.items():
        lon, lat = [], []
        for segment in segments:
            x, y = zip(*segment)
            lon.extend((*x, None))
            lat.extend((*y, None))
        fig.add_trace(go.Scattergeo(
            lon=lon, lat=lat, mode="lines", line=dict(color=colors[name], width=3),
            hovertemplate=f"{name}<extra></extra>", showlegend=False,
        ))

    labels = [
        (38.5, 38.5, "Euphrates", colors["Euphrates"]),
        (41.0, 36.8, "Tigris (Hiddekel)", colors["Tigris"]),
        (43.0, 38.7, "Lake Van", "#d3e5f7"),
        (44.3, 39.6, "Mount Ararat", "#d3e5f7"),
        (43.7, 40.35, "Ararat region (Genesis 8:4)", "#f3a974"),
    ] if north else [
        (43.9, 31.6, "Euphrates", colors["Euphrates"]),
        (45.2, 33.4, "Tigris (Hiddekel)", colors["Tigris"]),
        (49.4, 29.0, "Persian Gulf", "#d3e5f7"),
    ]
    for lon, lat, label, color in labels:
        fig.add_trace(go.Scattergeo(
            lon=[lon], lat=[lat], mode="text", text=[label],
            textfont=dict(color=color, size=13), hoverinfo="skip", showlegend=False,
        ))

    lon, lat = ((42.7, 37.85) if north else (47.45, 31.0))
    fig.add_trace(go.Scattergeo(
        lon=[lon], lat=[lat], mode="markers+text", text=["Proposed area"],
        textposition="bottom center", textfont=dict(color="#f6cd75", size=13), marker=dict(
            symbol="circle-open", size=45, color="#f6cd75", line=dict(width=2),
        ),
        hovertemplate="Approximate area discussed in the sources<extra></extra>",
        showlegend=False,
    ))
    fig.update_geos(
        projection_type="mercator", lonaxis_range=[36.3, 46.3] if north else [42, 51.6],
        lataxis_range=[36.0, 41.0] if north else [28.5, 34.5],
        resolution=50, showland=True, landcolor="#263d40", showocean=True,
        oceancolor="#112a42", showlakes=True, lakecolor="#497895",
        showcountries=True, countrycolor="#65797e", bgcolor="#0a1725",
    )
    fig.update_layout(height=340, margin=dict(l=0, r=0, t=0, b=0), paper_bgcolor="#0a1725")
    return fig


def eden_study(key):
    st.subheader("The Garden of Eden and the four rivers")
    st.markdown("[Read Genesis 2:10–14](https://www.jw.org/en/library/bible/study-bible/books/genesis/2/#v1002010)")
    region = st.radio(
        "Map close-up", ["Eastern Türkiye", "Lower Mesopotamia"], key=f"{key}_eden_region",
        horizontal=True,
    )
    north = region == "Eastern Türkiye"
    view_chart(eden_map(north), key=f"{key}_eden_map", config={"displayModeBar": False})
    if north:
        st.caption("Gold ring marks the traditional area south of Lake Van discussed in Insight on the Scriptures.")
    else:
        st.caption("Gold ring marks the vicinity where the Tigris and Euphrates meet, near the head of the Persian Gulf. Insight on the Scriptures discusses this as an alternative proposal.")
    st.caption("The blue and green lines trace modern rivers. The gold ring marks a broad area for comparison. Eden’s exact location is unknown.")
    st.markdown(
        "- **Euphrates (Perath)** and **Tigris (Hiddekel)** are the two rivers identifiable today. "
        "The blue northern map also shows the Murat, a modern headstream of the Euphrates.\n"
        "- **Pishon** is associated with Havilah in Genesis 2:11–12. Its course is unidentified.\n"
        "- **Gihon** is associated with Cush in Genesis 2:13. Its course is unidentified."
    )
    if north:
        st.markdown(
            "**Noah’s ark** came to rest in the **mountains of Ararat** "
            "according to [Genesis 8:4](https://wol.jw.org/en/wol/dx/r1/lp-e/1001070105/187). "
            "The map labels the general region. The verse leaves the exact resting place unspecified."
        )
    with st.expander("Geography and reference notes"):
        st.markdown(
            "- [Insight on the Scriptures, “Eden”](https://wol.jw.org/en/wol/d/r1/lp-e/1200001256) "
            "describes both regional proposals and favors the mountainous region north of Mesopotamia.\n"
            "- [E. A. Speiser, *Genesis* (The Anchor Bible, 1964)](https://openlibrary.org/books/OL32347526M/Genesis), "
            "note on Genesis 2:10. As cited in *Insight*, Speiser reads the Hebrew term for “heads” as referring to upper courses and compares Akkadian usage.\n"
            "- [John Calvin, *Commentary on Genesis*, 2:10–14](https://www.ccel.org/ccel/c/calvin/calcom01/cache/calcom01.pdf#page=79), "
            "discusses the two known rivers and their confluence.\n"
            "- [Franz Delitzsch, *A New Commentary on Genesis*, vol. 1](https://commons.ptsem.edu/id/newcommentaryong01deli). "
            "*Insight* names Delitzsch among proponents of the Lower Mesopotamia proposal.\n"
            "- [Natural Earth, rivers and lake centerlines](https://www.naturalearthdata.com/downloads/10m-physical-vectors/10m-rivers-lake-centerlines/) "
            "supplies the modern river lines."
        )
