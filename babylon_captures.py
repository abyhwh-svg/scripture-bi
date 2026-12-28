"""Update 122 — separate the two captures and compare absolute dates."""
from functools import lru_cache
from pathlib import Path
from html import escape
import json

ROOT = Path(__file__).resolve().parent
RTL = {"ar", "he", "fa", "ur", "ps"}

@lru_cache(maxsize=1)
def study():
    return json.loads((ROOT / "babylon_captures.json").read_text(encoding="utf-8"))

@lru_cache(maxsize=1)
def catalog():
    return json.loads((ROOT / "babylon_captures_translations.json").read_text(encoding="utf-8"))

def translator(locale, fallback=lambda text: text):
    from bible_message_timeline import translator as timeline_translate
    base = timeline_translate(locale, fallback)
    labels = catalog().get(locale, {})
    return lambda text: labels.get(text) or base(text)

def date_text(value, tr, locale):
    from testament_study import local_digits
    if value is None:
        return tr(study()["undated"])
    year = local_digits(value, locale)
    if locale == "ja":
        return f"{tr(study()['bce'])}{year}年"
    if locale in ("zh", "zh-Hant"):
        return f"{tr(study()['bce'])}{year}年"
    return f"{year} {tr(study()['bce'])}"

def comparison_html(tr, locale):
    d = study()
    direction = "rtl" if locale in RTL else "ltr"
    safe = lambda phrase: escape(tr(phrase))
    parts = [f'<table class="babylon-captures" dir="{direction}"><thead><tr>',
             f'<th scope="col">{safe(d["event"])}</th>',
             f'<th scope="col" class="capture-main">{safe(d["mainstream"])}</th>',
             f'<th scope="col" class="capture-witness">{safe(d["witness"])}</th>',
             '</tr></thead><tbody>']
    for stage in d["stages"]:
        parts.append(f'<tr><th scope="row"><strong>{safe(stage["title"])}</strong><small>{safe(stage["status"])}</small></th>')
        if stage["mainstream"] is None:
            parts.append(f'<td colspan="2" class="capture-undated">{safe(d["undated"])}</td>')
        else:
            for key, tone in (("mainstream", "main"), ("witness", "witness")):
                parts.append(f'<td class="capture-{tone}"><bdi>{escape(date_text(stage[key], tr, locale))}</bdi></td>')
        parts.append('</tr>')
    parts.append('</tbody></table>')
    return "".join(parts)

STYLE = """<style>
table.babylon-captures {width:100%;table-layout:fixed;border-collapse:separate;border-spacing:0;
  overflow:hidden;border-radius:12px;border:1px solid #53677b;background:#15283a;margin:.7rem 0 1.2rem;
  font-size:clamp(.79rem,2.4vw,1rem)}
.babylon-captures th,.babylon-captures td {padding:clamp(.42rem,1.6vw,.9rem);
  border-bottom:1px solid #53677b;overflow-wrap:anywhere;vertical-align:middle;color:#f5f3ec}
.babylon-captures thead th {text-align:center;font-weight:700;background:#263a4b}
.babylon-captures thead th:first-child {width:42%}
.babylon-captures tbody th {text-align:start;font-weight:600;background:#1b3042}
.babylon-captures th small {display:block;color:#ddc69a;font-weight:400;margin-top:.3rem}
.babylon-captures td {text-align:center;font-weight:700;font-variant-numeric:tabular-nums}
.babylon-captures .capture-main {background:#513d22;color:#ffedcc}
.babylon-captures .capture-witness {background:#224765;color:#d0ebff}
.babylon-captures .capture-undated {background:#283b49;font-weight:400}
.babylon-captures tbody tr:last-child>* {border-bottom:0}
</style>"""

def refs_markdown(refs, tr, locale):
    from bible_message_timeline import reference_label, reference_url
    return " · ".join(f"[{reference_label(ref, tr, locale)}]({reference_url(ref)})" for ref in refs)

def babylon_captures_panel(key="babylon_captures"):
    import streamlit as st
    from network_language import translate as network_translate
    from testament_study import local_digits

    locale = st.query_params.get("lang", st.session_state.get("ns_network_language", "en"))
    tr = translator(locale, network_translate)
    d = study()
    stages = {stage["id"]: stage for stage in d["stages"]}
    st.subheader(tr(d["title"]))
    st.write(local_digits(tr(d["intro"]), locale))
    st.markdown(refs_markdown(d["earlier_refs"], tr, locale))
    st.markdown(STYLE + comparison_html(tr, locale), unsafe_allow_html=True)
    selected = st.selectbox(tr(d["choose"]), list(stages),
                            format_func=lambda stage: tr(stages[stage]["title"]),
                            key=f"{key}_event")
    stage = stages[selected]
    with st.container(border=True):
        st.markdown("#### " + tr(stage["title"]))
        st.caption(tr(stage["status"]))
        st.write(local_digits(tr(stage["summary"]), locale))
        st.markdown("**" + tr(d["read_scripture"]) + "** · " + refs_markdown(stage["refs"], tr, locale))
    st.caption(local_digits(tr(d["shared"]), locale))
    with st.expander(tr(d["source_heading"]), expanded=False):
        left, right = st.columns(2)
        with left:
            st.markdown("**" + tr(d["mainstream"]) + "**")
            st.write(local_digits(tr(d["mainstream_method"]), locale))
        with right:
            st.markdown("**" + tr(d["witness"]) + "**")
            st.write(local_digits(tr(d["witness_method"]), locale))
            st.markdown(refs_markdown(d["witness_refs"], tr, locale))
        st.markdown("**" + tr(d["historical_sources"]) + "**")
        for label, url in d["sources"]:
            st.markdown(f"- [{tr(label)}]({url})")
