from pathlib import Path

import streamlit as st

PHOTO_ROOT = Path(__file__).resolve().parent / "assets" / "archaeology"
BABYLON_ARCHIVE_URL = "https://scripture-bi.streamlit.app/?archaeology=babylon"
PHOTOS = {
    "babylon": (
        "Babylon ruins", "Hilltop view of excavated brick ruins at Babylon in present-day Iraq.",
        "Osama Shukir Muhammed Amin FRCP(Glasg)",
        "Ruins_of_Babylon,_Mesopotamia,_Iraq.jpg", "BY-SA 4.0", "by-sa/4.0",
    ),
    "persepolis": (
        "Persepolis ruins", "Stone columns and architectural remains at Persepolis in present-day Iran.",
        "Joanna Hughes", "Persepolis_Ruins.jpg", "BY-SA 4.0", "by-sa/4.0",
    ),
    "pasargadae": (
        "Pasargadae and the Tomb of Cyrus", "The stepped stone tomb of Cyrus the Great at Pasargadae in present-day Iran.",
        "A. Davey", "Cyrus_the_Great_Tomb,_Pasargadae.jpg", "BY 2.0", "by/2.0",
    ),
}


def site_photo(site):
    title, description, photographer, source, license_name, license_path = PHOTOS[site]
    st.markdown(f"**{title}**")
    st.image(str(PHOTO_ROOT / f"{site}.webp"), caption=description)
    st.caption(
        f"Photo by {photographer}. [Wikimedia Commons photo credit]"
        f"(https://commons.wikimedia.org/wiki/File:{source}) · "
        f"[CC {license_name}](https://creativecommons.org/licenses/{license_path}/) · Resized"
    )


def photo_archive():
    st.subheader("Archaeology photo archive")
    site = st.selectbox(
        "Choose an archaeological site", PHOTOS,
        format_func=lambda site: PHOTOS[site][0], key="archaeology_photo_site",
    )
    site_photo(site)
