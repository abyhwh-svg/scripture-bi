"""Update 118: a scripture-first comparison with an optional Daniel visual study."""
from functools import lru_cache
from html import escape
import json
from pathlib import Path

BASE = "https://www.jw.org/en/library/bible/study-bible/books/"
ROOT = Path(__file__).resolve().parent
RTL = {"ar", "he", "fa", "ur", "ps"}
DIGITS = {
    "ar": "٠١٢٣٤٥٦٧٨٩", "fa": "۰۱۲۳۴۵۶۷۸۹", "ur": "۰۱۲۳۴۵۶۷۸۹",
    "ps": "۰۱۲۳۴۵۶۷۸۹", "hi": "०१२३४५६७८९", "mr": "०१२३४५६७८९",
    "ne": "०१२३४५६७८९", "bn": "০১২৩৪৫৬৭৮৯", "my": "၀၁၂၃၄၅၆၇၈၉",
    "th": "๐๑๒๓๔๕๖๗๘๙", "km": "០១២៣៤៥៦៧៨៩",
    "gu": "૦૧૨૩૪૫૬૭૮૯", "pa": "੦੧੨੩੪੫੬੭੮੯", "kn": "೦೧೨೩೪೫೬೭೮೯",
}
BOOK_PATHS = {
    "Daniel": "daniel", "1 Chronicles": "1-chronicles", "Ezekiel": "ezekiel",
    "Luke": "luke", "Revelation": "revelation", "2 Thessalonians": "2-thessalonians",
    "2 Peter": "2-peter", "2 Timothy": "2-timothy", "Jude": "jude", "John": "john",
    "Genesis": "genesis", "1 Thessalonians": "1-thessalonians",
}
IDENTITY_TOPIC = "The original serpent and Michael"
IDENTITY_OLD = "In Eden, the serpent opposes the promised offspring. Daniel identifies Michael as a heavenly prince who stands for God’s people."
IDENTITY_NEW = "Revelation 12:7–9 brings the two together: Michael and his angels fight the dragon, explicitly identified as the original serpent, the Devil and Satan. Jehovah’s Witnesses identify Michael with Jesus Christ, comparing Jude 9 and 1 Thessalonians 4:16."
IDENTITY_ROW = (
    IDENTITY_TOPIC,
    (("Genesis", 3, "1–15"), ("Daniel", 12, "1")),
    (("Revelation", 12, "7–9"), ("Jude", 1, "9"), ("1 Thessalonians", 4, "16")),
)
ROWS = (
    ("God’s Kingdom",
     (("Daniel", 9, "1–2"), ("Daniel", 4, "25–26"), ("1 Chronicles", 29, "23"), ("Ezekiel", 4, "6")),
     (("Luke", 21, "24"), ("Revelation", 12, "6, 14"))),
    ("Apostasy",
     (("Daniel", 2, "30–43"),),
     (("2 Thessalonians", 2, "2–3"), ("2 Peter", 3, "16"))),
    ("Trust in Scripture",
     (("Daniel", 2, "44"),),
     (("2 Timothy", 3, "16"), ("Jude", 1, "23–24"), ("John", 17, "3"))),
    IDENTITY_ROW,
)

@lru_cache(maxsize=1)
def catalog():
    return json.loads((ROOT / "testament_translations.json").read_text(encoding="utf-8"))

def translate(phrase, locale, fallback=lambda text: text):
    return catalog().get(locale, {}).get(phrase) or fallback(phrase)

def local_digits(text, locale):
    return str(text).translate(str.maketrans("0123456789", DIGITS[locale])) if locale in DIGITS else str(text)

def reference_html(reference, locale, tr):
    book, chapter, verses = reference
    name = local_digits(tr(book), locale)
    suffix = verses if book == "Jude" else f"{chapter}:{verses}"
    href = f"{BASE}{BOOK_PATHS[book]}/{chapter}/"
    return f'<a href="{href}" target="_blank" rel="noopener noreferrer"><bdi>{escape(name)} {escape(local_digits(suffix, locale))}</bdi></a>'

def chart_html(locale, fallback=lambda text: text, interpretation_label="", *, rows=ROWS):
    from bible_message_timeline import locale_catalog
    timeline_labels = locale_catalog().get(locale, {})
    def tr(phrase):
        return translate(phrase, locale, lambda text: timeline_labels.get(text) or fallback(text))
    def safe(phrase):
        return escape(local_digits(tr(phrase), locale))
    direction = "rtl" if locale in RTL else "ltr"
    parts = [f'<table class="testament-study" dir="{direction}"><thead><tr>',
             f'<th scope="col" class="testament-old">{safe("Old Testament")}<small>{safe("Hebrew Scriptures")} · {local_digits(39, locale)}</small></th>',
             f'<th scope="col" class="testament-new">{safe("New Testament")}<small>{safe("Christian Greek Scriptures")} · {local_digits(27, locale)}</small></th>',
             '</tr></thead><tbody>']
    for topic, old, new in rows:
        heading = safe(topic)
        if topic == "God’s Kingdom":
            heading = local_digits(1914, locale) + " — " + heading
            if interpretation_label:
                heading += "<small>" + escape(interpretation_label) + "</small>"
        parts += [f'<tr><th colspan="2" class="testament-topic">{heading}</th></tr><tr>']
        for side, refs in (("old", old), ("new", new)):
            summary = ""
            if topic == IDENTITY_TOPIC:
                summary = f'<p>{safe(IDENTITY_OLD if side == "old" else IDENTITY_NEW)}</p>'
            parts.append(f'<td class="testament-{side}">' + summary + "<div>" + "</div><div>".join(
                reference_html(ref, locale, tr) for ref in refs) + "</div></td>")
        parts.append("</tr>")
    parts.append("</tbody></table>")
    if any(row[0] == IDENTITY_TOPIC for row in rows) and locale != "en" and IDENTITY_NEW not in timeline_labels:
        parts.append(f'<p dir="{direction}">{safe("Translation of new timeline text is incomplete in this language.")}</p>')
    return "".join(parts)

STYLE = """
<style>
table.testament-study { width:100%; table-layout:fixed; border-collapse:separate;
    border-spacing:0; overflow:hidden; border-radius:12px; border:1px solid #496078;
    font-size:clamp(.78rem, 2.6vw, 1.02rem); background:#15283a; margin:.4rem 0 1rem; }
table.testament-study th,table.testament-study td { padding:clamp(.55rem, 2vw, 1rem);
    text-align:start; overflow-wrap:anywhere; vertical-align:top; color:#f5f3ec; }
table.testament-study thead th {text-align:center; font-weight:700; font-size:1.12em}
table.testament-study thead .testament-old { background:#755322; }
table.testament-study thead .testament-new { background:#254e79; }
table.testament-study th small {display:block;font-size:.83em;font-weight:400;margin-top:.25rem;color:#fff1d2;}
table.testament-study th.testament-topic {background:#1e3448;text-align:center;color:#e8c98d;border-top:1px solid #496078;}
table.testament-study td.testament-old {border-inline-end:2px solid #927347;background:#3b3025;}
table.testament-study td.testament-new {background:#223e5b;}
table.testament-study td div+div { margin-top:.36rem; }
table.testament-study td a {color:#fff1d2!important;text-decoration:underline;text-underline-offset:.15em;}
table.testament-study td.testament-new a {color:#cde9ff!important}
table.testament-study td a:focus-visible {outline:2px solid #ffdb8a;outline-offset:3px}
</style>
"""

def testament_panel():
    """Default to the scripture chart; retain the full existing visual in a disclosure."""
    import streamlit as st
    from network_language import translate as network_translate
    from photodrama_locale import translate as study_translate
    from daniel_world_powers import world_power_panel

    locale = st.query_params.get("lang", st.session_state.get("ns_network_language", "en"))
    tr = lambda phrase: translate(phrase, locale, network_translate)
    st.subheader(tr("Two Testaments — One Unified Message"))
    attribution = study_translate("Jehovah’s Witness interpretation", locale, network_translate)
    st.markdown(STYLE + chart_html(locale, network_translate, attribution), unsafe_allow_html=True)
    with st.expander(tr("Explore Daniel’s prophecy"), expanded=False):
        world_power_panel(inside_expander=True)
