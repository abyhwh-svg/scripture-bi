"""Update 121 — human beginnings, heavenly responsibilities, and the last Adam."""
from functools import lru_cache
from html import escape
from pathlib import Path
import base64
import json

ROOT = Path(__file__).resolve().parent
RTL = {"ar", "he", "fa", "ur", "ps"}
COMPONENT = ROOT / "human_start_component"

@lru_cache(maxsize=1)
def study():
    return json.loads((ROOT / "human_start_study.json").read_text(encoding="utf-8"))

@lru_cache(maxsize=1)
def locale_catalog():
    return json.loads((ROOT / "human_start_translations.json").read_text(encoding="utf-8"))

@lru_cache(maxsize=1)
def sprite_url():
    # Bundled generated asset is stored as text so the project's text-based
    # deployment workflow can preserve the exact WebP bytes.
    encoded = (COMPONENT / "spirit-comparison.webp.b64").read_text(encoding="ascii").strip()
    raw = base64.b64decode(encoded, validate=True)
    if raw[:4] != b"RIFF" or raw[8:12] != b"WEBP":
        raise ValueError("Invalid comparison illustration")
    return "data:image/webp;base64," + encoded

@lru_cache(maxsize=1)
def atlas_locale_catalog():
    return json.loads((ROOT / "human_start_atlas_translations.json").read_text(encoding="utf-8"))

def translator(locale, fallback=lambda text: text):
    from bible_message_timeline import translator as timeline_translate
    timeline_tr = timeline_translate(locale, fallback)
    labels = {**locale_catalog().get(locale, {}), **atlas_locale_catalog().get(locale, {})}
    return lambda text: labels.get(text) or timeline_tr(text)

def translation_complete(locale):
    if locale == "en":
        return True
    labels = locale_catalog().get(locale, {})
    d = study()
    required = [d["intro"], d["rankNote"], d["comparisonNote"], d["ransomIntro"],
                d["reconcile"], d["authorityIntro"]]
    required += [r["description"] for r in d["roles"] + d["ransom"] + d["authority"]]
    required += [s["description"] for p in d["paths"] for s in p["stages"]]
    return all(text in labels for text in required)

def translated_references(refs, tr, locale):
    from bible_message_timeline import reference_label, reference_url
    return [{"label": reference_label(ref,tr,locale), "url": reference_url(ref)} for ref in refs]

def refs_markdown(refs, tr, locale):
    return " · ".join(f"[{r['label']}]({r['url']})" for r in translated_references(refs,tr,locale))

def refs_html(refs,tr,locale):
    return " · ".join(f'<a href="{escape(r["url"],quote=True)}" target="_blank" rel="noopener noreferrer"><bdi>{escape(r["label"])}</bdi></a>' for r in translated_references(refs,tr,locale))

def card_html(row,tr,locale,tone="neutral"):
    def safe(text):
        from testament_study import local_digits
        return escape(local_digits(tr(text),locale))
    return (f'<article class="human-role {tone}" dir="auto">'
            f'<h4>{safe(row["title"])}</h4><div class="human-role-sub">{safe(row["subtitle"])}</div>'
            f'<p>{safe(row["description"])}</p><div class="human-refs">{refs_html(row["refs"],tr,locale)}</div></article>')

STYLE = """<style>
.human-role-chart,.human-ransom-grid{margin:.45rem 0 1.1rem;display:grid;gap:10px;align-items:stretch}
.human-role-chart .wide{width:min(100%,820px);margin:auto}
.human-role-chart .pair,.human-ransom-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.human-role-chart .tier-separator{width:2px;height:15px;background:#a28b56;margin:auto}
.human-role{border:1px solid #4b6176;padding:clamp(12px,2vw,19px);background:#192c3e;border-radius:12px;min-width:0;overflow-wrap:anywhere;text-align:start;color:#e8edf1}
.human-role h4{font-size:clamp(1.03rem,2vw,1.2rem);margin:0;color:#f0cd88!important;line-height:1.25}
.human-role .human-role-sub{font-size:.84rem;font-weight:650;color:#b9cfdd;margin:5px 0}
.human-role p{font-size:.93rem;line-height:1.45;margin:.45rem 0 .65rem}
.human-role.creator{border-color:#d1b170;background:linear-gradient(135deg,#463b28,#172d40)}
.human-role.teal{border-color:#589e9c;background:linear-gradient(135deg,#143b42,#162b3b)}
.human-role.teal h4{color:#a4e9e3!important}
.human-role.red{border-color:#ab6b58;background:linear-gradient(135deg,#432b2d,#192b3b)}
.human-role.red h4{color:#f1b49e!important}
.human-refs{font-size:.83rem;line-height:1.65}
.human-refs a{color:#a6dafe!important;text-decoration:underline;text-underline-offset:2px}
.human-refs a:focus-visible{outline:2px solid #ffdb89;outline-offset:3px}
@media(max-width:650px){.human-role-chart .pair,.human-ransom-grid{grid-template-columns:1fr}}
</style>"""

def role_chart(tr,locale):
    rows = {row["id"]:row for row in study()["roles"]}
    direction = "rtl" if locale in RTL else "ltr"
    # The tiers describe responsibilities, not a chain of command; no
    # relative order is asserted between cherubs and seraphs.
    return (STYLE + f'<div class="human-role-chart" dir="{direction}">'
            f'<div class="wide">{card_html(rows["creator"],tr,locale,"creator")}</div>'
            '<div class="tier-separator" aria-hidden="true"></div>'
            f'<div class="wide">{card_html(rows["son"],tr,locale,"teal")}</div>'
            '<div class="tier-separator" aria-hidden="true"></div>'
            f'<div class="pair">{card_html(rows["seraph"],tr,locale)}{card_html(rows["cherub"],tr,locale)}</div>'
            f'<div class="wide">{card_html(rows["angel"],tr,locale)}</div></div>')

def comparison_payload(tr, locale):
    from testament_study import local_digits
    d = study()
    return {
        "locale": locale, "label": tr("Explore the comparison"), "readLabel": tr("Read Scripture"),
        "artLabel": tr("Original symbolic illustration"), "sprite": sprite_url(),
        "paths": [
            {"id":p["id"], "title":tr(p["title"]),
             "stages":[{"title":tr(s["title"]), "description":local_digits(tr(s["description"]),locale),
                        "action":tr(s["action"]), "refs":translated_references(s["refs"],tr,locale)}
                       for s in p["stages"]]}
            for p in d["paths"]
        ],
    }

ATLAS_COMPONENT = ROOT / "human_start_atlas_component"

@lru_cache(maxsize=1)
def atlas_study():
    return json.loads((ROOT / "human_start_atlas.json").read_text(encoding="utf-8"))

def human_atlas_payload(tr, locale):
    """The visual introduction uses the same cited study records and local map data."""
    from testament_study import local_digits
    d = atlas_study()
    original = study()
    def text(value):
        return local_digits(tr(value), locale)
    def record(row):
        return {"id": row["id"], "title": text(row["title"]),
                "description": text(row["description"]),
                "refs": translated_references(row["refs"], tr, locale)}
    return {
        "locale": locale,
        "labels": {key: text(value) for key, value in d["labels"].items()},
        "rivers": [{"id": row["id"], "name": text(row["name"]), "note": text(row["note"])} for row in d["rivers"]],
        "heavenly": record(d["heavenly"]),
        "roles": [record(row) for row in original["roles"]],
        "roleNote": text(original["rankNote"]),
        "spiritNote": text(original["comparisonNote"]),
        "human": [record(row) for row in d["human"]],
        "restoration": [record(row) for row in d["restoration"]],
        "paths": comparison_payload(tr, locale)["paths"],
        "sprite": sprite_url(),
        "gardenRefs": translated_references(d["gardenRefs"], tr, locale),
        "countries": json.loads((ATLAS_COMPONENT / "turkey-region.geojson").read_text(encoding="utf-8"))["features"],
        "modernRivers": json.loads((ROOT / "assets/study/eden-rivers.json").read_text(encoding="utf-8")),
        "sources": [{"title": text(title), "url": url} for title, url in d["sources"]],
    }

def atlas_translation_complete(locale):
    if locale == "en":
        return True
    d = atlas_study()
    catalog = {**locale_catalog().get(locale, {}), **atlas_locale_catalog().get(locale, {})}
    required = list(d["labels"].values())
    required += [v for row in [d["heavenly"], *d["human"], *d["restoration"]] for v in (row["title"], row["description"])]
    required += [v for row in d["rivers"] for v in (row["name"], row["note"])]
    required += [row[0] for row in d["sources"]]
    old = study()
    required += [old["rankNote"], old["comparisonNote"]]
    required += [v for row in old["roles"] for v in (row["title"], row["description"])]
    required += [s["description"] for path in old["paths"] for s in path["stages"]]
    records = [d["heavenly"], *d["human"], *d["restoration"], *old["roles"],
               *(s for path in old["paths"] for s in path["stages"])]
    required += [ref[0] for ref in d["gardenRefs"]]
    required += [ref[0] for row in records for ref in row["refs"]]
    return all(catalog.get(value) for value in required)

def human_start_panel(key="human_start"):
    import streamlit as st
    import streamlit.components.v1 as components
    from network_language import translate as network_translate
    from testament_study import local_digits

    locale = st.query_params.get("lang",st.session_state.get("ns_network_language","en"))
    tr = translator(locale,network_translate)
    text = lambda value: local_digits(tr(value),locale)
    d = study()
    # The cinematic entrance comes first; detailed, sourced studies remain below.
    atlas = components.declare_component("human_start_atlas", path=str(ATLAS_COMPONENT))
    atlas(content=human_atlas_payload(tr, locale), key=f"{key}_cinematic_atlas", default=None)
    if not atlas_translation_complete(locale):
        st.caption(tr("Translation of the new Human Start study is incomplete in this language."))
    st.divider()
    st.subheader(tr(d["title"]))
    st.write(text(d["intro"]))
    st.markdown(refs_markdown(d["intro_refs"],tr,locale))
    st.markdown("### "+tr(d["rankTitle"]))
    st.markdown(role_chart(tr,locale),unsafe_allow_html=True)
    st.caption(text(d["rankNote"]))
    st.divider()

    st.subheader(tr(d["comparisonTitle"]))
    st.caption(text(d["comparisonNote"]))
    component = components.declare_component("human_start_comparison",path=str(COMPONENT))
    component(**comparison_payload(tr,locale),key=f"{key}_art",default=None)
    st.subheader(tr(d["ransomTitle"]))
    st.write(text(d["ransomIntro"]))
    st.markdown(STYLE + '<div class="human-ransom-grid">' +
                card_html(d["ransom"][0],tr,locale,"red") +
                card_html(d["ransom"][1],tr,locale,"teal") + '</div>',unsafe_allow_html=True)
    st.info(text(d["reconcile"]))
    st.divider()

    st.subheader(tr(d["authorityTitle"]))
    st.caption(text(d["authorityIntro"]))
    st.markdown("**"+tr("Follow the sequence")+"**")
    steps = {step["id"]:step for step in d["authority"]}
    selected_key=f"{key}_authority_selected"
    if st.session_state.get(selected_key) not in steps:
        st.session_state[selected_key]="raised"
    def choose(step_id):
        st.session_state[selected_key]=step_id
    for col, step in zip(st.columns(4),steps.values()):
        with col:
            st.button(tr(step["title"]), key=f"{key}_authority_{step['id']}",
                      on_click=choose,args=(step["id"],),
                      type="primary" if st.session_state[selected_key]==step["id"] else "secondary",
                      use_container_width=True)
    selected=steps[st.session_state[selected_key]]
    with st.container(border=True):
        st.markdown("#### "+tr(selected["title"]))
        st.write(text(selected["description"]))
        st.markdown(refs_markdown(selected["refs"],tr,locale))
    if locale!="en":
        st.caption(tr("Bible chapter links open the English study edition."))
    with st.expander(tr("Official study sources")):
        for title,url in d["sources"]:
            st.link_button(tr(title),url)
    if not translation_complete(locale):
        st.caption(tr("Translation of the new Human Start study is incomplete in this language."))
