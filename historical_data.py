"""On-demand access to the open Cliopatria historical polity GeoJSON dataset.

Dataset: Seshat Global History Databank, Cliopatria.
Source: https://github.com/Seshat-Global-History-Databank/cliopatria
Paper: Bennett et al., Scientific Data 12, 247 (2025), DOI 10.1038/s41597-025-04516-9.
License: CC BY 4.0; preserve attribution and disclose modifications.
"""
from __future__ import annotations
import io
import json
import urllib.request
import zipfile
import streamlit as st

CLIOPATRIA_ZIP_URL = (
    "https://github.com/Seshat-Global-History-Databank/cliopatria/"
    "raw/refs/heads/main/cliopatria.geojson.zip"
)
CLIOPATRIA_ATTRIBUTION = (
    "Bennett, J.S., Mutch, E., Tollefson, A. et al. (2025). "
    "Cliopatria – A geospatial database of world-wide political entities "
    "from 3400BCE to 2024CE. Scientific Data 12, 247. "
    "https://doi.org/10.1038/s41597-025-04516-9. "
    "Dataset source: Seshat Global History Databank, CC BY 4.0."
)

@st.cache_data(show_spinner=False, ttl=86400)
def load_cliopatria():
    request = urllib.request.Request(
        CLIOPATRIA_ZIP_URL,
        headers={"User-Agent": "Scripture-BI historical-boundary viewer"}
    )
    with urllib.request.urlopen(request, timeout=90) as response:
        archive_bytes = response.read()
    with zipfile.ZipFile(io.BytesIO(archive_bytes)) as archive:
        candidates = [name for name in archive.namelist()
                      if name.lower().endswith(".geojson")]
        if not candidates:
            raise ValueError("The Cliopatria archive did not contain a GeoJSON file.")
        with archive.open(candidates[0]) as source:
            data = json.load(source)
    if data.get("type") != "FeatureCollection" or not isinstance(data.get("features"), list):
        raise ValueError("Cliopatria file is not a GeoJSON FeatureCollection.")
    return data

def _property(properties, candidates):
    lowered = {str(key).lower(): value for key, value in properties.items()}
    for candidate in candidates:
        if candidate.lower() in lowered:
            return lowered[candidate.lower()]
    return None

def filter_cliopatria(data, year, keywords):
    """Return matching POLITY polygons active in the requested BCE-negative/CE-positive year."""
    result = []
    terms = [term.casefold() for term in keywords]
    for index, feature in enumerate(data.get("features", [])):
        properties = feature.get("properties") or {}
        geometry = feature.get("geometry") or {}
        if geometry.get("type") not in ("Polygon", "MultiPolygon"):
            continue
        entity_type = _property(properties, ["Type"])
        if entity_type and str(entity_type).upper() not in ("POLITY", "POLITY "):
            continue
        name = _property(properties, ["Name", "Polity", "Entity", "name_en"])
        start = _property(properties, ["FromYear", "Start", "StartYear", "Start_Year", "From"])
        end = _property(properties, ["ToYear", "End", "EndYear", "End_Year", "To"])
        if name is None or start is None:
            continue
        try:
            start_year = int(float(start))
            end_year = int(float(end)) if end not in (None, "", "null") else 9999
        except (TypeError, ValueError):
            continue
        if start_year <= int(year) <= end_year and any(term in str(name).casefold() for term in terms):
            item = dict(feature)
            item["id"] = str(index)
            item["properties"] = dict(properties, _display_name=str(name))
            result.append(item)
    return result
