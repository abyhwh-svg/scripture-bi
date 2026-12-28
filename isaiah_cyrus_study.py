"""Update 123: Scripture-first Cyrus study and the submitted teaching chart."""
import base64
from functools import lru_cache
from hashlib import sha256
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CHART_SHA256 = "23362316583e50bec83e4b8cdce351025b473f2712519296f47a061aab8f4ea6"
RTL = {"ar", "he", "fa", "ur", "ps"}

@lru_cache(maxsize=1)
def study():
    return json.loads((ROOT / "isaiah_cyrus_study.json").read_text(encoding="utf-8"))

@lru_cache(maxsize=1)
def catalog():
    return json.loads((ROOT / "isaiah_cyrus_translations.json").read_text(encoding="utf-8"))

@lru_cache(maxsize=1)
def original_chart_bytes():
    data = base64.b64decode((ROOT / "assets/study/1914-apostasy-trust-in-scripture.webp.b64").read_text(encoding="ascii").strip(), validate=True)
    if not data.startswith(b"RIFF") or data[8:12] != b"WEBP" or sha256(data).hexdigest() != CHART_SHA256:
        raise ValueError("The supplied chart bytes do not match the verified original")
    return data

def translator(locale, fallback=lambda text: text):
    from babylon_captures import translator as captures_translate
    base = captures_translate(locale, fallback)
    labels = catalog().get(locale, {})
    return lambda text: labels.get(text) or base(text)

def refs_html(refs, tr, locale):
    from bible_message_timeline import reference_label, reference_url
    return " · ".join(f'<a href="{escape(reference_url(r),quote=True)}" target="_blank" rel="noopener noreferrer"><bdi>{escape(reference_label(r,tr,locale))}</bdi></a>' for r in refs)

def testament_connection(tr, locale):
    from testament_study import local_digits
    d = study()
    direction = "rtl" if locale in RTL else "ltr"
    safe = lambda s: escape(local_digits(tr(s),locale))
    parts = [f'<div class="cyrus-testaments" dir="{direction}">']
    for tone, label, title, detail, refs in [
        ("old", d["old"], d["prophecy"], d["prophecy_desc"], d["old_refs"]),
        ("new", d["new"], d["faith"], d["faith_desc"], d["new_refs"])
    ]:
        parts.append(f'<article class="cyrus-{tone}"><h4>{safe(label)}</h4><h5>{safe(title)}</h5>'
                     f'<p>{safe(detail)}</p><p>{refs_html(refs,tr,locale)}</p></article>')
    parts.append("</div>")
    return "".join(parts)

STYLE = """<style>
.cyrus-testaments{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:.7rem 0 1rem}
.cyrus-testaments article{border-radius:12px;padding:clamp(.7rem,2vw,1.1rem);overflow-wrap:anywhere}
.cyrus-testaments .cyrus-old{background:#41341f;border:1px solid #bd9955;color:#ffedc7}
.cyrus-testaments .cyrus-new{background:#1d3e59;border:1px solid #78b1db;color:#e5f5ff}
.cyrus-testaments h4{font-size:1rem;margin:0 0 .5rem;color:inherit}
.cyrus-testaments h5{font-size:1.13rem;margin:.5rem 0;color:inherit}
.cyrus-testaments p{font-size:.98rem;margin:.5rem 0;color:inherit}
.cyrus-testaments a{color:inherit!important;text-decoration:underline}
@media(max-width:540px){.cyrus-testaments{grid-template-columns:1fr}}
</style>"""

def original_chart_panel():
    import streamlit as st
    from network_language import translate as network_translate

    locale = st.query_params.get("lang", st.session_state.get("ns_network_language", "en"))
    tr = translator(locale, network_translate)
    d = study()
    with st.expander(tr(d["chart_label"]), expanded=False):
        st.image(original_chart_bytes(), use_container_width=True, caption=tr(d["chart_note"]))

def isaiah_cyrus_panel(key="isaiah_cyrus"):
    import streamlit as st
    from network_language import translate as network_translate
    from testament_study import local_digits
    from babylon_captures import refs_markdown

    locale = st.query_params.get("lang", st.session_state.get("ns_network_language", "en"))
    tr = translator(locale, network_translate)
    loc = lambda text: local_digits(tr(text),locale)
    d = study()
    st.subheader(tr(d["title"]))
    st.write(loc(d["intro"]))
    st.markdown(STYLE + testament_connection(tr, locale), unsafe_allow_html=True)
    st.markdown("#### " + tr(d["date_heading"]))
    a,b = st.columns(2)
    for col, name, date, detail in [
        (a,"trad_label","trad_date","trad_desc"),
        (b,"academic_label","academic_date","academic_desc")
    ]:
        with col:
            with st.container(border=True):
                st.markdown("**" + tr(d[name]) + "**")
                st.markdown("### " + loc(d[date]))
                st.write(loc(d[detail]))
    with st.container(border=True):
        st.markdown("**" + loc(d["fall_date"]) + " — " + tr(d["fall_label"]) + "**")
        st.write(loc(d["fall_desc"]))
    records = {item["id"]:item for item in d["evidence"]}
    selected = st.selectbox(tr(d["choose"]), list(records),
                            format_func=lambda value: tr(records[value]["title"]),
                            key=key+"_evidence")
    item = records[selected]
    with st.container(border=True):
        st.markdown("#### " + tr(item["title"]))
        st.caption(loc(item["date"]))
        st.write(loc(item["detail"]))
        if item.get("refs"):
            st.markdown("**" + tr(d["read_scripture"]) + "** · " + refs_markdown(item["refs"],tr,locale))
        if item.get("source"):
            label,url = item["source"]
            st.markdown("**" + tr(d["source_label"]) + ":** " + f"[{tr(label)}]({url})")
    with st.expander(tr(d["source_heading"]), expanded=False):
        for label,url in d["sources"]:
            st.markdown(f"- [{tr(label)}]({url})")
    st.markdown("#### " + tr(d["connection_heading"]))
    st.write(loc(d["connection"]))
    st.markdown(refs_markdown(d["connection_refs"],tr,locale))
