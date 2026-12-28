"""Update 119: date-synchronized Hellenistic history and additional writings."""
from functools import lru_cache
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
YEARS = tuple(range(-400, 0)) + tuple(range(1, 301))
MILESTONES = (
    (-400, "Persian rule", "Before Alexander, the Achaemenid Empire governed much of the Near East, including Judea."),
    (-336, "Alexander becomes king", "Alexander succeeded Philip II in Macedonia and subsequently campaigned against Persia."),
    (-331, "Persian Empire defeated", "Alexander's conquest transformed the political landscape; the empire's full extent developed during subsequent campaigns."),
    (-323, "Death of Alexander", "Alexander died in Babylon. His successors fought for control; the empire did not instantly become four stable kingdoms."),
    (-301, "Successor kingdoms", "After years of conflict, Cassander held Macedonia, Lysimachus held Thrace and western Anatolia, Seleucus held extensive eastern territories, and Ptolemy ruled Egypt. The arrangement was temporary."),
    (-281, "Successor kingdoms change", "The death of Lysimachus ended his kingdom; rival dynasties continued to reshape the Hellenistic world."),
    (-200, "Seleucid control of Judea", "Following the defeat of Ptolemaic forces around 200 BCE, Judea came under Seleucid rule."),
    (-167, "Maccabean revolt", "Resistance to religious restrictions under Antiochus IV developed into a struggle for Jewish religious and political autonomy."),
    (-164, "Temple rededicated", "The Jerusalem temple was rededicated, commemorated in the Jewish festival of Hanukkah."),
    (-142, "Hasmonean autonomy", "The Hasmonean rulers achieved increasing independence and subsequently expanded their territory."),
    (-63, "Roman control of Judea", "Rome intervened in Judea. The eastern Mediterranean increasingly fell within Roman power."),
    (-30, "Rome annexes Egypt", "Ptolemaic rule ended with Egypt's annexation by Rome."),
    (70, "Jerusalem destroyed by Rome", "The destruction of Jerusalem and its temple forms an important context for later Jewish apocalyptic literature."),
    (300, "Later textual transmission", "The surviving forms and translations of writings continued to develop; manuscript transmission is distinct from original composition."),
)
SOURCES = (
    ("Hellenistic chronology — Metropolitan Museum of Art", "https://www.metmuseum.org/fr/essays/art-of-the-hellenistic-age-and-the-hellenistic-tradition"),
    ("Successor and Seleucid rule — Metropolitan Museum of Art", "https://www.metmuseum.org/essays/the-seleucid-empire-323-64-b-c"),
    ("Historical context — Society of Biblical Literature", "https://www.sbl-site.org/wp-content/uploads/2024/12/9781628375121.pdf#page=534"),
    ("Maccabean history and composition — 1 Maccabees", "https://bible.usccb.org/bible/1maccabees/0"),
    ("Manuscript evidence — Israel Antiquities Authority", "https://www.deadseascrolls.org.il/featured-scrolls"),
    ("Daniel 8:20–22", "https://www.jw.org/en/library/bible/study-bible/books/daniel/8/"),
)

@lru_cache(maxsize=1)
def writings():
    return tuple(json.loads((ROOT / "hellenistic_writings.json").read_text(encoding="utf-8")))

@lru_cache(maxsize=1)
def locale_catalog():
    return json.loads((ROOT / "hellenistic_translations.json").read_text(encoding="utf-8"))

# Every authored UI string and catalog field included in this study.
REQUIRED_UI_LABELS = (
    "Alexander and the additional writings",
    "Writings in this period",
    "All additional writings",
    "Choose a writing",
    "Writer",
    "Writing location",
    "Unknown or disputed",
    "World map",
    "Regional map",
    "Load source boundaries",
    "Choose a year",
    "Year",
    "Composition locations",
    "Undated",
    "Explore the timeline",
    "Historical sources",
    "Language",
    "Previous",
    "Next",
    "Estimated composition window",
    "Broad disputed research window",
    "Probable city",
    "Probable region",
    "Manuscript evidence",
    "Traditions",
    "No dated writings overlap this year.",
    "○ Composition location unknown; no map pin.",
    "Historical boundaries are schematic approximations.",
    "Gold markers show probable composition locations, not narrative settings or manuscript discoveries.",
    "Map view",
    "Show original empire comparison",
    "BCE",
    "CE",
    "Translation of this historical study is incomplete in this language.",
    "Daniel identifies Media-Persia and Greece; the four horns correspond to successor kingdoms in the Witness interpretation.",
    "Loading historical boundaries",
    "Historical source unavailable",
    "Boundaries from the historical Cliopatria dataset; reconstructed, not surveyed.",
    "No matching source boundaries for this year; showing the schematic overview.",
    "Existing catalog entry; source review pending.",
    "Estimated windows are not exact dates; later manuscript evidence is separate. Undated works remain available in the index. These writings are outside the 66-book canon used by Scripture BI; other traditions differ.",
)

def required_translation_keys():
    """Include prose, metadata, map legends and source labels, not just titles."""
    needed = set(REQUIRED_UI_LABELS)
    needed.update(label for _, title, detail in MILESTONES for label in (title, detail))
    needed.update(label for label, _ in SOURCES)
    needed.update(COLORS)
    for record in writings():
        needed.update(record[k] for k in ("name", "range_kind", "author", "language",
                                           "context", "manuscripts", "traditions"))
        if record["point"]:
            needed.update(record["point"][k] for k in ("place", "confidence"))
    return needed

def translation_complete(locale):
    if locale == "en":
        return True
    labels = locale_catalog().get(locale, {})
    return all(labels.get(key, "").strip() for key in required_translation_keys())

def translator(locale, fallback=lambda text: text):
    from photodrama_locale import translate as pd_translate
    labels = locale_catalog().get(locale, {})
    def tr(text):
        return labels.get(text) or pd_translate(text, locale, fallback)
    return tr

def active_writings(year, records=None):
    records = writings() if records is None else records
    return [r for r in records if r["start"] is not None and r["start"] <= year <= r["end"]]

def get_milestone(year):
    return max((m for m in MILESTONES if m[0] <= year), key=lambda m:m[0])

def year_label(year, tr=lambda text:text, locale="en"):
    from testament_study import local_digits
    if year == 0:
        raise ValueError("Historical year zero does not exist")
    number = local_digits(abs(year), locale)
    era = tr("BCE" if year < 0 else "CE")
    if locale in {"ja","zh","zh-Hant","ko"}:
        return era + " " + number + ("년" if locale=="ko" else "年")
    return number + " " + era

def range_label(record, tr=lambda text:text, locale="en"):
    if record["start"] is None:
        return tr("Undated")
    return year_label(record["start"], tr, locale) + " – " + year_label(record["end"], tr, locale)

def composition_markers(year, records=None):
    """Only show records with a defensible composition place during the date range."""
    groups = {}
    for r in active_writings(year, records):
        point = r["point"]
        if point:
            # Group genuinely coincident approximate positions instead of shifting them.
            groups.setdefault((point["lat"], point["lon"]), []).append(r)
    return groups

def midpoint(record):
    if record["start"] is None:
        return None
    year = (record["start"] + record["end"]) // 2
    return 1 if year == 0 else year

# Schematic regional teaching overlays, not surveyed borders or independent
# proof of a date. For source polygons use the separate Cliopatria layer.
# Each stage changes the relevant political landscape, including the shift of Judea.
PERSIA = [(27,36),(30,41),(48,43),(66,36),(74,30),(62,23),(48,25),(36,30),(33,31),(27,36)]
MACEDON = [(20,38),(21,42),(26,42),(27,39),(24,36),(22,36),(20,38)]
ALEXANDER = [(20,39),(22,42),(29,44),(32,41),(45,40),(51,37),(60,38),(68,36),(73,32),(70,25),(62,25),(56,27),(49,29),(43,30),(39,32),(35,29),(33,25),(32,22),(25,22),(25,31),(30,32),(36,37),(30,36),(26,39),(24,37),(20,39)]
THRACE = [(26,39),(26,43),(29,44),(32,41),(36,41),(36,37),(30,36),(26,39)]
SELEUCID_EARLY = [(36,36),(36,41),(45,40),(51,37),(60,38),(68,36),(73,32),(70,25),(62,25),(56,27),(49,29),(43,30),(39,32),(36,36)]
SELEUCID_LATE = [(32,36),(35,39),(44,37),(51,35),(50,30),(44,28),(37,29),(35,31),(32,36)]
EGYPT = [(25,31),(30,32),(34,32),(35,29),(33,25),(32,22),(25,22),(25,31)]
JUDEA = [(34.3,32.6),(35.6,32.6),(35.8,31.0),(34.8,30.9),(34.3,32.6)]
JUDEA_SMALL = [(34.9,32.1),(35.5,32.1),(35.6,31.3),(35.0,31.2),(34.9,32.1)]
ROME_WEST = [(-9,36),(-8,44),(6,47),(15,45),(19,40),(15,33),(4,34),(-9,36)]
ROME_EAST = [(19,35),(21,43),(33,44),(39,39),(41,34),(36,30),(30,32),(25,34),(19,35)]
PARTHIA = [(42,34),(46,40),(62,40),(69,34),(60,26),(49,26),(42,34)]
COLORS = {"Achaemenid Persia":"#aa85ce","Macedonia":"#dc856d","Alexander's empire":"#e1b75d",
          "Contested successor territories":"#b59e73","Cassander":"#dc856d","Lysimachus":"#a68bd4",
          "Seleucus":"#649fd8","Ptolemy":"#77b887","Seleucid kingdom":"#649fd8",
          "Ptolemaic Egypt":"#77b887","Hasmonean Judea":"#efd36f","Roman rule":"#d77e7b",
          "Parthia":"#bb96e7","Other historical polity":"#8798a5"}
def schematic_regions(year):
    if year < -336:
        return [("Achaemenid Persia",PERSIA),("Macedonia",MACEDON)]
    if year < -331:
        return [("Achaemenid Persia",PERSIA),("Macedonia",MACEDON)]
    if year <= -323:
        return [("Alexander's empire",ALEXANDER)]
    if year < -301:
        return [("Contested successor territories",ALEXANDER)]
    if year < -281:
        return [("Cassander",MACEDON),("Lysimachus",THRACE),("Seleucus",SELEUCID_EARLY),
                ("Ptolemy",EGYPT),("Ptolemy",JUDEA)]
    regions = []
    if year < -63:
        if year < -168:
            regions.append(("Macedonia",MACEDON))
        regions.append(("Seleucid kingdom", SELEUCID_EARLY if year < -200 else SELEUCID_LATE))
        if year >= -200 and year < -142:
            regions.append(("Seleucid kingdom",JUDEA))
        if year < -200:
            regions.append(("Ptolemaic Egypt",JUDEA))
    if year < -30:
        regions.append(("Ptolemaic Egypt",EGYPT))
    if -142 <= year < -63:
        regions.append(("Hasmonean Judea",JUDEA_SMALL if year < -100 else JUDEA))
    if year >= -168:
        regions.append(("Roman rule",ROME_WEST))
    if year >= -63:
        regions.append(("Roman rule",ROME_EAST))
        regions.append(("Roman rule",JUDEA))
    if year >= -30:
        regions.append(("Roman rule",EGYPT))
    if year >= -200:
        regions.append(("Parthia",PARTHIA))
    return regions

POLITIES = {
    "Achaemenid Persia": ("achaemenid",),
    "Alexander's empire": ("alexander", "macedonian empire", "argead"),
    "Cassander": ("cassander",),
    "Lysimachus": ("lysimach",),
    "Seleucid kingdom": ("seleucid", "seleucos", "seleucus"),
    "Ptolemaic Egypt": ("ptolema",),
    "Macedonia": ("macedon", "antigonid"),
    "Hasmonean Judea": ("hasmonean", "judea"),
    "Parthia": ("parthia", "arsacid"),
    "Roman rule": ("roman empire", "roman republic", "rome"),
}

def classify_polity(name):
    n = name.casefold()
    for label, terms in POLITIES.items():
        if any(term in n for term in terms):
            return label
    return "Other historical polity"

def historical_features(dataset, year):
    from historical_data import filter_cliopatria
    keywords = [term for values in POLITIES.values() for term in values]
    return filter_cliopatria(dataset, year, keywords)

def figure_for_year(year, tr, locale="en", *, dataset=None, view="regional", selected=None):
    import plotly.graph_objects as go
    fig = go.Figure()
    source = "schematic"
    if dataset is not None:
        features = historical_features(dataset, year)
        if features:
            source = "source"
            groups = {}
            for feature in features:
                label = classify_polity(feature["properties"]["_display_name"])
                groups.setdefault(label, []).append(feature)
            for label, visible in groups.items():
                color=COLORS[label]
                fig.add_trace(go.Choropleth(
                    geojson={"type":"FeatureCollection","features":visible},
                    locations=[f["id"] for f in visible], featureidkey="id",
                    z=[1]*len(visible), colorscale=[[0,color],[1,color]], showscale=False,
                    name=tr(label), showlegend=True,
                    marker_line_color="#eedebd",marker_line_width=.6,
                    customdata=[f["properties"]["_display_name"] for f in visible],
                    hovertemplate="%{customdata}<extra>"+tr(label)+"</extra>"))
    if source == "schematic":
        seen=set()
        for name, coords in schematic_regions(year):
            fig.add_trace(go.Scattergeo(lon=[p[0] for p in coords],lat=[p[1] for p in coords],
                mode="lines",fill="toself",line=dict(color=COLORS[name],width=1.2),fillcolor=COLORS[name],
                opacity=.72,name=tr(name),showlegend=name not in seen,hoverinfo="name"))
            seen.add(name)
    groups=composition_markers(year)
    if groups:
        ids=[]; text=[]; lat=[]; lon=[]; size=[]
        for (y,x), group in groups.items():
            lat.append(y);lon.append(x)
            ids.append([r["id"] for r in group])
            text.append(" · ".join(tr(r["name"]) for r in group)+"<br>"+tr(group[0]["point"]["place"])+" — "+tr(group[0]["point"]["confidence"]))
            size.append(17 if any(r["id"]==selected for r in group) else 12)
        fig.add_trace(go.Scattergeo(lat=lat,lon=lon,text=text,customdata=ids,
            mode="markers",name=tr("Composition locations"),marker=dict(size=size,color="#fff0a0",line=dict(color="#493b22",width=1.5)),
            hovertemplate="%{text}<extra></extra>"))
    if view=="world":
        geo=dict(projection_type="natural earth")
    else:
        geo=dict(projection_type="equirectangular",lonaxis_range=[-15,83],lataxis_range=[12,57])
    fig.update_geos(**geo,showland=True,landcolor="#53616c",showocean=True,oceancolor="#122c42",
                    showcountries=False,showcoastlines=True,coastlinecolor="#8c9ca3",showframe=False,bgcolor="#0a1725")
    fig.update_layout(height=480,margin=dict(l=0,r=0,t=0,b=12),paper_bgcolor="#0a1725",
                      font_color="#eeeeec",legend=dict(orientation="h",y=-.02),clickmode="event+select",
                      uirevision=view,dragmode="pan")
    return fig,source

def hellenistic_panel(key="hellenistic"):
    import streamlit as st
    import streamlit.components.v1 as components
    from network_language import translate as network_translate
    from view_only import view_chart
    from historical_data import load_cliopatria, CLIOPATRIA_ATTRIBUTION
    locale = st.query_params.get("lang", st.session_state.get("ns_network_language","en"))
    tr=translator(locale,network_translate)
    yl=lambda y:year_label(y,tr,locale)
    year_key=f"{key}_year"
    book_key=f"{key}_book"
    event_key=f"{key}_event"
    map_key=f"{key}_map"
    if st.session_state.get(year_key) not in YEARS:
        st.session_state[year_key]=-323
    records=writings()
    by_id={r["id"]:r for r in records}
    st.subheader(tr("Alexander and the additional writings"))
    if not translation_complete(locale):
        st.caption(tr("Translation of this historical study is incomplete in this language."))
    st.caption(tr("Daniel 8:20–22") + " · " + tr("Daniel identifies Media-Persia and Greece; the four horns correspond to successor kingdoms in the Witness interpretation."))
    timeline=components.declare_component("hellenistic_timeline",path=str(ROOT/"hellenistic_timeline_component"))
    year_labels={y:yl(y) for y in YEARS}
    years=[{"year":y,"label":year_labels[y]} for y in YEARS]
    milestones=[{"year":y,"label":yl(y),"title":tr(title)} for y,title,_ in MILESTONES]
    def apply_event(event):
        if isinstance(event,dict) and event.get("event")!=st.session_state.get(event_key) and event.get("year") in YEARS:
            st.session_state[event_key]=event["event"]
            st.session_state[year_key]=event["year"]
            st.session_state[book_key]=""
            return True
        return False
    apply_event(st.session_state.get(f"{key}_strip"))
    event=timeline(years=years,milestones=milestones,selected=st.session_state[year_key],
                   title=tr("Explore the timeline"),previous=tr("Previous"),following=tr("Next"),
                   locale=locale,key=f"{key}_strip",default=None)
    if apply_event(event):
        st.rerun()
    year=st.session_state[year_key]
    with st.expander(tr("Choose a year"), expanded=False):
        # Keyboard-accessible fallback to the scrolling component; zero cannot be selected.
        choice=st.select_slider(tr("Year"),options=YEARS,value=year,
                               format_func=year_labels.__getitem__,key=f"{key}_fallback_{year}")
        if choice!=year:
            st.session_state[year_key]=choice
            st.session_state[book_key]=""
            st.rerun()
    milestone=get_milestone(year)
    st.markdown("**"+yl(year)+" · "+tr(milestone[1])+"**")
    st.write(tr(milestone[2]))
    left,right=st.columns([3,2],gap="large")
    with left:
        options={"regional":tr("Regional map"),"world":tr("World map")}
        view=st.radio(tr("Map view"),list(options),format_func=options.__getitem__,horizontal=True,key=f"{key}_view")
        if st.button(tr("Load source boundaries"),key=f"{key}_load"):
            try:
                with st.spinner(tr("Loading historical boundaries")):
                    st.session_state[f"{key}_dataset"]=load_cliopatria()
            except Exception as exc:
                st.error(tr("Historical source unavailable")+" — "+str(exc))
        dataset=st.session_state.get(f"{key}_dataset")
        def choose_marker():
            event=st.session_state.get(map_key,{})
            for point in reversed(event.get("selection",{}).get("points",[])):
                ids=point.get("customdata")
                if isinstance(ids,list) and ids and ids[0] in by_id:
                    st.session_state[book_key]=ids[0]
                    break
        fig,source=figure_for_year(year,tr,locale,dataset=dataset,view=view,selected=st.session_state.get(book_key))
        view_chart(fig,key=map_key,use_container_width=True,on_select=choose_marker,selection_mode="points")
        st.caption(tr("Historical boundaries are schematic approximations.") if source=="schematic" else tr("Boundaries from the historical Cliopatria dataset; reconstructed, not surveyed."))
        if dataset is not None and source=="schematic":
            st.warning(tr("No matching source boundaries for this year; showing the schematic overview."))
        if dataset is not None:
            st.caption(CLIOPATRIA_ATTRIBUTION)
        st.caption(tr("Gold markers show probable composition locations, not narrative settings or manuscript discoveries."))
    with right:
        active=active_writings(year,records)
        st.markdown("#### "+tr("Writings in this period"))
        if not active:
            st.caption(tr("No dated writings overlap this year."))
        for r in active:
            marker="●" if r["point"] else "○"
            st.write(f"{marker} {tr(r['name'])} · {range_label(r,tr,locale)}")
        st.caption(tr("○ Composition location unknown; no map pin."))
        options=["",*[r["id"] for r in records]]
        labels={"":tr("Choose a writing"),**{r["id"]:tr(r["name"]) for r in records}}
        def choose_book():
            entry=by_id.get(st.session_state.get(book_key))
            if entry and entry["start"] is not None and not entry["start"]<=st.session_state[year_key]<=entry["end"]:
                st.session_state[year_key]=midpoint(entry)
        entry_id=st.selectbox(tr("All additional writings"), options, format_func=labels.__getitem__,
                              key=book_key,on_change=choose_book)
        entry=by_id.get(entry_id)
        if entry:
            st.markdown("### "+tr(entry["name"]))
            st.caption(range_label(entry,tr,locale)+" · "+tr(entry["range_kind"]))
            st.write("**"+tr("Writer")+":** "+tr(entry["author"]))
            st.write("**"+tr("Language")+":** "+tr(entry["language"]))
            if entry["point"]:
                p=entry["point"]
                st.write("**"+tr("Writing location")+":** "+tr(p["place"])+" — "+tr(p["confidence"]))
            else:
                st.write("**"+tr("Writing location")+":** "+tr("Unknown or disputed"))
            st.write(tr(entry["context"]))
            st.write("**"+tr("Manuscript evidence")+":** "+tr(entry["manuscripts"]))
            st.write("**"+tr("Traditions")+":** "+tr(entry["traditions"]))
            if entry["source"]:
                st.link_button(tr("Historical sources"),entry["source"])
            else:
                st.caption(tr("Existing catalog entry; source review pending."))
    st.caption(tr("Estimated windows are not exact dates; later manuscript evidence is separate. Undated works remain available in the index. These writings are outside the 66-book canon used by Scripture BI; other traditions differ."))
    st.markdown("**"+tr("Historical sources")+"**")
    for title,url in SOURCES:
        st.markdown("["+tr(title)+"]("+url+")")
