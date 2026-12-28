from view_only import view_chart
import pandas as pd
import streamlit as st
import plotly.graph_objects as go
from urllib.parse import quote
import hashlib

@st.cache_data
def load_evidence(root):
    return pd.read_csv(root / 'archaeology.csv', encoding='utf-8-sig').fillna('')

def filter_evidence(data, books, region, event_ids):
    mask = data.books.map(lambda v: bool(set(v.split(';')) & set(books)))
    if region:
        mask &= data.related_places.map(lambda v: region.casefold() in [x.casefold() for x in v.split(';')])
    if event_ids:
        mask &= data.event_ids.map(lambda v: bool(set(v.split(';')) & set(event_ids)))
    return data[mask]

def add_evidence_layer(fig, data):
    if not data.empty:
        fig.add_trace(go.Scattergeo(lat=data.latitude, lon=data.longitude, text=data.name + ' — findspot: ' + data.findspot, hoverinfo='text', mode='markers', name='Archaeological findspot', marker=dict(symbol='square', size=13, color='#42c58a', line=dict(color='white',width=1))))

def research_panel(data):
    st.header('🏛️ Archaeological evidence')
    st.caption('Squares mark approximate discovery sites. The artifact record identifies its current collection and explains the evidence. Archaeological dates are separate from the Bible dataset chronology.')
    st.caption('Photographs are external Wikimedia files, not generated scenes. Follow the photo source if an image does not load.')
    if data.empty:
        st.info('No curated evidence matches these filters. This does not establish that no evidence exists.')
    else:
        evidence_atlas(data)
    # Keep the unconfirmed site separate from curated artifact records.
    from early_human_study import ark_research
    st.divider()
    ark_research("archaeology_ark")


def evidence_atlas(data):
    records = data.set_index("id")
    selection_key = "archaeology_artifact"
    if st.session_state.get(selection_key) not in records.index:
        st.session_state[selection_key] = records.index[0]

    def choose_from_map():
        event = st.session_state.get("archaeology_findspot_map", {})
        points = event.get("selection", {}).get("points", [])
        if points:
            artifact_id = points[-1].get("customdata")
            if artifact_id in records.index:
                st.session_state[selection_key] = artifact_id

    selected_id = st.selectbox(
        "Explore an artifact", records.index.tolist(),
        format_func=lambda artifact_id: records.loc[artifact_id, "name"],
        key=selection_key,
    )
    selected = records.loc[selected_id]
    map_column, details = st.columns([1, 1], gap="large")
    with map_column:
        st.subheader("Discovery sites")
        st.write(f"**Selected findspot:** {selected.findspot or 'Not recorded'}")
        latitudes = pd.to_numeric(records.latitude, errors="coerce")
        longitudes = pd.to_numeric(records.longitude, errors="coerce")
        valid = latitudes.between(-90, 90) & longitudes.between(-180, 180)
        mapped = records.loc[valid]
        if selected_id not in mapped.index:
            st.caption("This record has no mapped discovery coordinates.")
        if not mapped.empty:
            focus = mapped.index == selected_id
            fig = go.Figure(go.Scattergeo(
                lat=latitudes.loc[valid].tolist(),
                lon=longitudes.loc[valid].tolist(),
                text=(mapped["name"] + " — " + mapped.findspot).tolist(),
                customdata=mapped.index.tolist(), mode="markers",
                marker=dict(
                    symbol="square",
                    size=[18 if active else 12 for active in focus],
                    color=["#ffdb85" if active else "#42c58a" for active in focus],
                    line=dict(color="#fff3d5", width=1.5),
                ),
                hovertemplate="%{text}<extra>Discovery site</extra>",
                showlegend=False,
            ))
            lat = latitudes[selected_id] if selected_id in mapped.index else latitudes[valid].mean()
            lon = longitudes[selected_id] if selected_id in mapped.index else longitudes[valid].mean()
            fig.update_geos(
                projection_type="orthographic", projection_scale=3.5,
                projection_rotation=dict(lat=lat, lon=lon),
                showland=True, landcolor="#9da58c", showocean=True, oceancolor="#163b52",
                showcountries=True, countrycolor="#57636b", bgcolor="#0a1725",
            )
            fig.update_layout(
                height=440, margin=dict(l=0, r=0, t=0, b=0),
                paper_bgcolor="#0a1725", clickmode="event+select", dragmode="pan",
                uirevision=selected_id,
            )
            view_chart(
                fig, use_container_width=True, key="archaeology_findspot_map",
                on_select=choose_from_map, selection_mode="points",
            )
            st.caption("Select a square to open its artifact record. The gold square marks the selected findspot.")

    with details:
        st.subheader(selected["name"])
        if selected.photo_file:
            filename = selected.photo_file.replace(" ", "_")
            digest = hashlib.md5(filename.encode()).hexdigest()
            url = f"https://upload.wikimedia.org/wikipedia/commons/{digest[0]}/{digest[:2]}/{quote(filename)}"
            caption = "Modern copy (not original stone)" if selected_id == "a04" else selected["name"]
            st.image(url, caption=caption)
            st.caption(f"Photo: {selected.credit} | {selected.license} | displayed at reduced size")
            st.markdown(f"[Photo source and reuse terms](https://commons.wikimedia.org/wiki/File:{quote(filename)})")
            if selected.license_url:
                st.markdown(f"[License]({selected.license_url})")
        else:
            st.markdown(f"[View original manuscript at museum]({selected.source_url})")
        st.write(f"**Scripture:** {selected.references}")
        st.write(f"**Dating:** {selected.date} | **Discovery:** {selected.discovery}")
        st.write(f"**Collection:** {selected.repository}")
        st.write(f"**Physical evidence:** {selected.evidence}")
        st.write(f"**Limits / interpretation:** {selected.limits}")
        st.markdown(f"[Research documentation]({selected.source_url})")


def featured_evidence(data, *, translator=None):
    # Optional scoped display localization. Callers without a translator keep
    # their original English evidence cards and canonical artifact IDs.
    tr = translator if translator is not None else (lambda value: value)
    if data.empty:
        st.info(tr("No archaeology record is available."))
        return
    r = data.iloc[0]
    if len(data) > 1:
        labels = {row.id: tr(row.name) for row in data.itertuples()}
        choice = st.selectbox(tr("Artifact"), data.id.tolist(), format_func=labels.__getitem__)
        r = data[data.id == choice].iloc[0]
    st.write(f"**{tr(r['name'])}**")
    if r.photo_file:
        filename = r.photo_file.replace(' ', '_')
        h = hashlib.md5(filename.encode()).hexdigest()
        st.image(f'https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{quote(filename)}',
                 caption=tr('Modern copy (not original stone)') if r.id=='a04' else tr(r['name']))
        st.caption(f'{tr("Photo")}: {r.credit} | {r.license}')
        st.markdown(f'[{tr("Photo source")}](https://commons.wikimedia.org/wiki/File:{quote(filename)})')
    st.write(f"**{tr('Scripture')}:** {tr(r.references)}")
    st.write(f"**{tr('Dating')}:** {tr(r.date)}")
    st.write(f"**{tr('Physical evidence')}:** {tr(r.evidence)}")
    st.write(f"**{tr('Limits')}:** {tr(r.limits)}")
    st.markdown(f'[{tr("Research documentation")}]({r.source_url})')
