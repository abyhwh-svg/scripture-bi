"""Human health: scripture, informed consent, blood management, and care resources."""
from html import escape
from pathlib import Path
import json

from testament_study import local_digits, RTL

ROOT = Path(__file__).resolve().parent
BIBLE = "https://www.jw.org/en/library/bible/study-bible/books/"
JW_FAITH = "https://www.jw.org/en/jehovahs-witnesses/faq/jehovahs-witnesses-blood-transfusions/"
JW_MEDICAL = "https://www.jw.org/en/medical-library"
JW_OWN = "https://www.jw.org/en/library/series/more-topics/jehovahs-witnesses-view-use-of-own-blood/"
BLOOD_TESTS = "https://medlineplus.gov/lab-tests/what-you-need-to-know-about-blood-testing/"
CBC = "https://medlineplus.gov/lab-tests/complete-blood-count-cbc/"
HLC = "https://www.jw.org/en/medical-library/hospital-liaison-committee-hlc-contacts"
HLC_INTERNATIONAL = HLC + "/international-general-questions/"
WHO = "https://www.who.int/teams/health-product-policy-and-standards/standards-and-specifications/blood-and-products-of-human-origin/patient-blood-management-and-clinical-use-of-blood"
NICE = "https://www.ncbi.nlm.nih.gov/books/NBK619883/"
NIA = "https://www.nia.nih.gov/health/advance-care-planning/advance-care-planning-advance-directives-health-care"
PA_FORM = "https://www.legis.state.pa.us/WU01/LI/LI/CT/HTM/20/00.054.071.000..HTM"
MILK = "https://pmc.ncbi.nlm.nih.gov/articles/PMC9382412/"
ALBUMIN = "https://medlineplus.gov/lab-tests/albumin-blood-test/"
EPO = "https://medlineplus.gov/druginfo/meds/a692034.html"
TRANSFUSION = "https://medlineplus.gov/ency/patientinstructions/000431.htm"
LANGUAGE_LABELS = json.loads((ROOT / "health_nav.json").read_text(encoding="utf-8"))

# Each released locale has a complete catalog. Missing locales explicitly fall
# back to English; no external translation service receives study text.
HEALTH_LOCALES = {
    path.stem: json.loads(path.read_text(encoding="utf-8"))
    for path in sorted((ROOT / "health_locales").glob("*.json"))
}

def health_translate(value, locale):
    return HEALTH_LOCALES.get(locale, {}).get(value, value)


OLD = (
    ("Genesis 9:4", "genesis/9/", "After the Flood, the command distinguishes flesh from its life, represented by blood."),
    ("Leviticus 17:11, 14", "leviticus/17/", "Life is associated with blood; blood had a sacred role in Israel's sacrificial worship."),
    ("Deuteronomy 12:23–24", "deuteronomy/12/", "Israelites were instructed not to eat blood and to pour it out."),
    ("1 Samuel 14:32–34", "1-samuel/14/", "The account treats eating meat with its blood as a sin against Jehovah."),
)
NEW = (
    ("Acts 15:20, 28–29", "acts/15/", "The apostles and elders direct Christians to abstain from blood."),
    ("Acts 21:25", "acts/21/", "The instruction is reiterated to believers from the nations."),
    ("Luke 5:31", "luke/5/", "Jesus acknowledges the need for physicians among people who are sick."),
)
OPTIONS = (
    ("Patient blood management", "A coordinated clinical approach to diagnosing and treating anemia, limiting avoidable blood loss, and using transfusion appropriately. Individual plans depend on the underlying condition.", WHO),
    ("Iron deficiency and anemia", "When tests show iron deficiency, a clinician may consider oral or intravenous iron. Other causes of anemia need different treatment; iron is not an immediate substitute for lost blood.", NICE),
    ("Erythropoietin (EPO) and related medicines", "These medicines stimulate production of red blood cells in selected patients. They take time to work and may raise the risk of serious blood clots or other complications; they require medical supervision.", EPO),
    ("Cell salvage", "In suitable surgery, equipment collects and processes the patient's own lost blood for return. It is a personal conscience decision; availability and suitability vary.", NICE),
    ("Reducing blood loss", "Clinicians may consider methods to control bleeding, including meticulous surgical hemostasis, appropriate use of tranexamic acid and blood-conserving techniques. Each has indications and risks.", NICE),
)
FUTURE_ART = (
    ("Professions of Purpose in Paradise", "en", "professions-of-purpose.webp"),
    ("Scientists and Researchers", "en", "scientists-and-researchers.webp"),
    ("Judges and Lawyers", "ja", "judges-and-lawyers-ja.webp"),
    ("Government Officials and Administrators", "ko", "governance-and-service-ko.webp"),
)

def navigation_label(locale):
    return LANGUAGE_LABELS.get(locale) or "Human Health"

def _refs(items, locale):
    return "".join(
        f'<li><a href="{BIBLE}{slug}" target="_blank" rel="noopener noreferrer">{escape(local_digits(health_translate(label, locale), locale))}</a>'
        f'<p>{escape(health_translate(detail, locale))}</p></li>' for label, slug, detail in items
    )

def study_html(locale="en", old_heading="Old Testament", new_heading="New Testament", *, include_scriptures=True, include_categories=True):
    t = lambda value: health_translate(value, locale)
    direction = "rtl" if locale in RTL else "ltr"
    style = f"""
<style>
.health-scriptures{{display:grid;grid-template-columns:minmax(0,1fr) minmax(130px,.55fr) minmax(0,1fr);gap:12px;align-items:stretch;margin:12px 0 20px}}
.health-scriptures article,.health-center,.health-category{{padding:18px;border:1px solid #8c9aaa;border-radius:13px;overflow-wrap:anywhere}}
.health-old{{background:#3b3025;color:#f5ebd9}}
.health-new{{background:#223e5b;color:#edf6ff}}
.health-scriptures a{{color:inherit!important;text-decoration:underline}}
.health-scriptures h3{{color:inherit}}
.health-scriptures ul{{padding-inline-start:20px}}
.health-scriptures li p{{font-size:.94rem;margin:4px 0 12px}}
.health-center{{text-align:center;display:flex;flex-direction:column;justify-content:center;align-items:center}}
.health-blood-symbol{{position:relative;width:108px;height:108px;border:6px solid #d43c42;border-radius:50%;display:grid;place-items:center;margin:12px auto}}
.health-blood-symbol::after{{position:absolute;content:"";width:103px;height:7px;background:#d43c42;transform:rotate(45deg);border-radius:4px;z-index:2}}
.health-bag{{position:relative;border:2px solid #c9c9c9;border-radius:9px;background:linear-gradient(#f3e5e5 12%,#a92a38 12%);width:45px;height:65px;display:grid;place-items:center;color:white;font-weight:bold;font-size:22px}}
.health-bag::after{{content:"";position:absolute;bottom:-12px;width:5px;height:12px;border-radius:0 0 3px 3px;background:#b7b8b9}}
.health-categories{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:12px 0 20px}}
.health-category strong{{display:block;font-size:1.08rem}}
.health-status{{display:inline-block;margin:.45rem 0;padding:3px 9px;border-radius:12px;font-size:.85rem;border:1px solid currentColor}}
.health-category p{{margin:8px 0}}
.health-declined{{border-color:#ce5056}} .health-declined .health-status{{color:#ab2029}}
.health-choice{{border-color:#86a7bf}}
@media(max-width:740px){{.health-scriptures,.health-categories{{grid-template-columns:1fr}}.health-center{{padding:12px}}}}
</style>
"""
    scriptures = f"""
<section class="health-scriptures" dir="{direction}" aria-label="{escape(t("Scriptures on blood"))}">
<article class="health-old"><h3>{escape(t(old_heading))}</h3><ul dir="ltr">{_refs(OLD, locale)}</ul></article>
<article class="health-center" dir="ltr"><div class="health-blood-symbol" role="img" aria-label="{escape(t("Symbol of religious objection to whole donor blood"))}"><div class="health-bag">+</div></div><strong>{escape(t("Whole donor blood"))}</strong><small>{escape(t("Jehovah’s Witness religious position, not a medical instruction"))}</small></article>
<article class="health-new"><h3>{escape(t(new_heading))}</h3><ul dir="ltr">{_refs(NEW, locale)}</ul></article>
</section>
"""
    categories = f"""
<div class="health-categories" dir="ltr" aria-label="{escape(t("Whole blood, components, fractions, and own blood"))}">
<article class="health-category health-declined"><strong>{escape(t("Whole donor blood"))}</strong><span class="health-status">{escape(t("Declined on religious grounds"))}</span><p>{escape(t("Blood from another person containing its cellular and liquid portions together. Jehovah’s Witnesses understand the biblical instruction to abstain from blood as applying to transfusing whole donor blood."))}</p></article>
<article class="health-category health-choice"><strong>{escape(t("Primary blood components"))}</strong><span class="health-status">{escape(t("Individual conscience decision"))}</span><p>{escape(t("Red blood cells, white blood cells, platelets and plasma. According to the current official Witness medical guidance, an individual patient decides whether to accept these components."))}</p></article>
<article class="health-category health-choice"><strong>{escape(t("Smaller blood fractions"))}</strong><span class="health-status">{escape(t("Individual conscience decision"))}</span><p>{escape(t("Examples include albumin, immunoglobulins (antibodies) and some clotting factor preparations. Fractions are not whole blood. Some patients accept particular fractions; others decline them. Ask about the exact product and its source."))}</p></article>
<article class="health-category health-choice"><strong>{escape(t("One's own blood"))}</strong><span class="health-status">{escape(t("Individual conscience decision"))}</span><p>{escape(t("Procedures involving one's own blood, such as cell salvage, differ from receiving donor blood. Scripture does not explicitly discuss modern autologous procedures, component therapy or fractions; each patient makes an informed choice."))}</p></article>
</div>
"""
    return style + (scriptures if include_scriptures else "") + (categories if include_categories else "")

def localized_component_content(directory, locale="en"):
    """Localize visible content, keeping URLs, local images and IDs unchanged."""
    source = json.loads((ROOT / directory / "content.json").read_text(encoding="utf-8"))
    def translate_values(value, key=None):
        if isinstance(value, dict):
            return {k: translate_values(v, k) for k, v in value.items()}
        if isinstance(value, list):
            return [translate_values(item) for item in value]
        if isinstance(value, str) and key not in {"id", "url", "image"}:
            return health_translate(value, locale)
        return value
    result = translate_values(source)
    result["locale"] = locale if locale in HEALTH_LOCALES else "en"
    return result


def visual_studio_content(locale="en"):
    result = localized_component_content("health_visuals_component", locale)
    locale = result["locale"]
    t = lambda value: health_translate(value, locale)
    result["atlas"] = {
        "medicalTitle": t("### Present-day medical care and patient blood management").removeprefix("### "),
        "partsTitle": t("Primary blood components"),
        "oldTitle": t("Old Testament"),
        "newTitle": t("New Testament"),
        "reference": t("[Clinical reference]({url})").split("]")[0].lstrip("["),
        "source": t("[Read the supporting source]({url})").split("]")[0].lstrip("["),
        "old": [{"ref": local_digits(t(ref), locale), "text": t(detail), "url": BIBLE + slug}
                for ref, slug, detail in OLD],
        "new": [{"ref": local_digits(t(ref), locale), "text": t(detail), "url": BIBLE + slug}
                for ref, slug, detail in NEW],
        "options": [{"id": key, "title": t(title), "text": t(detail), "url": url}
                    for key, (title, detail, url) in zip(("pbm", "iron", "epo", "salvage", "loss"), OPTIONS)],
        "dpa": {"title": t("DPA and advance medical directive chronology"),
                "items": [{"date": local_digits(t(date), locale), "text": t(detail), "url": url}
                          for date, detail, url in DPA_HISTORY]},
        "hlc": {"title": t("Hospital Liaison Committee — worldwide development"),
                "items": [{"date": local_digits(t(date), locale), "text": t(detail), "url": url}
                          for date, detail, url in HLC_HISTORY]},
    }
    return result


def hygiene_studio_content(locale="en"):
    return localized_component_content("health_hygiene_component", locale)


def render_hygiene_studio(locale="en"):
    import streamlit.components.v1 as components
    studio = components.declare_component("ancient_hygiene_studio", path=str(ROOT / "health_hygiene_component"))
    studio(content=hygiene_studio_content(locale), key="human_health_ancient_hygiene", default=None)


def render_visual_studio(locale="en"):
    import streamlit.components.v1 as components
    studio = components.declare_component("health_visual_studio", path=str(ROOT / "health_visuals_component"))
    studio(content=visual_studio_content(locale), key="human_health_visual_studio", default=None)


# Historical reports record milestones, not clinical outcomes or present-day legal rules.
DPA_HISTORY = (
    ("December 1994", "U.S. congregations received health-care proxy forms. The 1995 explanation expressly described completion as a personal decision.", "https://wol.jw.org/en/wol/d/r1/lp-e/201995446"),
    ("February 1997", "Revised U.S. health-care power of attorney forms were distributed. Local requirements remain important.", "https://wol.jw.org/en/wol/d/r1/lp-e/201998165"),
    ("December 2004", "The U.S. provision combined the existing advance directive and durable power of attorney into one card, with state-specific forms.", "https://wol.jw.org/en/wol/d/r1/lp-e/202004450"),
    ("Today", "Review your wishes with your clinician and agent; use an appropriate current local form and update it when your preferences or circumstances change.", NIA),
)
HLC_HISTORY = (
    ("1988", "Hospital Information Services (HIS) was organized to provide education and facilitate communication with medical professionals.", "https://www.jw.org/en/library/books/1996-Yearbook-of-Jehovahs-Witnesses/Jehovahs-Witnesses-1996-Yearbook-Report/"),
    ("1990", "Training extended beyond the United States with visits to eight branch offices in the Pacific region.", "https://wol.jw.org/en/wol/pc/r1/lp-e/1200270780/59/14"),
    ("1992", "The Yearbook reported 811 committees in 62 branches across the Americas, Caribbean, Europe and Pacific region; 3,846 trained elders served in the network.", "https://wol.jw.org/en/wol/d/r1/lp-e/301992001"),
    ("1993", "The Yearbook reported 854 committees in the territories of 64 branches, with a list of 27,420 cooperating physicians.", "https://wol.jw.org/en/wol/d/r1/lp-e/301993001"),
    ("1996", "The Yearbook reported 6,465 trained elders serving on HLCs around the world.", "https://www.jw.org/en/library/books/1996-Yearbook-of-Jehovahs-Witnesses/Jehovahs-Witnesses-1996-Yearbook-Report/"),
    ("Today", "The current medical library reports more than 2,000 HLCs worldwide; use its country directory for current contacts.", "https://www.jw.org/en/medical-library/medical-information/evidence-based-medical-info-avoid-blood/ebm/"),
)
HISTORY_ART = ROOT / "assets/study/medical-history"


def personal_choice_html(locale="en"):
    t = lambda value: escape(health_translate(value, locale))
    return f"""<section dir="{'rtl' if locale in RTL else 'ltr'}" style="border:1px solid #aa853c;border-radius:16px;padding:19px 20px;margin:8px 0 18px;background:linear-gradient(120deg,#24202a,#142637);color:#fff;display:flex;align-items:center;gap:22px;flex-wrap:wrap;box-shadow:0 4px 18px #0003">
      <div aria-hidden="true" style="background:linear-gradient(145deg,#ffe6a5,#aa7632);border-radius:8px;box-shadow:0 6px 15px #0007;color:#36220b;min-width:95px;padding:15px;text-align:center;border:2px solid #ffe4a0">
        <div style="font-size:34px;line-height:1">▤</div><strong style="font-size:27px">DPA</strong>
      </div>
      <div style="flex:1;min-width:240px">
        <div style="font-size:1.28rem;color:#ffe3a1;font-weight:800">{t("Durable power of attorney — a personal health-care choice")}</div>
        <p style="margin:8px 0;color:#f2f3f5">{t("Jehovah’s Christian Witnesses may document their medical wishes and appoint a health-care agent. An eligible person can make an advance directive before or after baptism; completing a document is a voluntary personal decision. Age, capacity and legal requirements vary.")}</p>
        <p style="margin:6px 0 10px;color:#f2f3f5">{t("Discuss your individual choices with your clinician and chosen agent, and share current copies. This illustration is not a legal form.")}</p>
        <a style="color:#ffe3a1;font-weight:700" href="#dpa-history">{t("Explore the DPA chronology")}</a>
        <span aria-hidden="true"> · </span>
        <a style="color:#ffe3a1;font-weight:700" href="#hlc-history">{t("Explore the HLC global chronology")}</a>
      </div>
    </section>"""


def committee_growth_html(locale="en"):
    """Discrete, dated report counts; the latest total is a lower bound."""
    t = lambda value: escape(health_translate(value, locale))
    items = []
    for year, count, approx in (("1992", 811, False), ("1993", 854, False), ("Today", 2000, True)):
        label = t(year)
        separator = {"es": ".", "pt": ".", "de": ".", "it": ".", "fr": " ", "ru": " "}.get(locale, ",")
        number = escape(local_digits(f"{count:,}".replace(",", separator), locale)) + ("+" if approx else "")
        items.append(f'<div style="display:grid;grid-template-columns:5.3rem 1fr 4.4rem;gap:9px;align-items:center;margin:9px 0"><strong>{label}</strong><div style="background:#64748b35;border-radius:7px;height:17px"><div style="width:{count/2000*100:.1f}%;height:17px;border-radius:7px;background:linear-gradient(90deg,#357a99,#d8ac58)"></div></div><strong>{number}</strong></div>')
    return f'<div dir="{"rtl" if locale in RTL else "ltr"}" role="group" aria-label="{t("Reported Hospital Liaison Committee counts")}"><strong>{t("Reported Hospital Liaison Committee counts")}</strong>{"".join(items)}<small>{t("Selected reporting years; the current figure is a lower bound, not an exact total.")}</small></div>'


def dpa_artwork(locale="en"):
    """Select a verified original-language study image and label its language."""
    t = lambda value: health_translate(value, locale)
    if locale == "es":
        return HISTORY_ART / "dpa-history-es.webp", t("Original study illustration — Spanish")
    if locale == "pt":
        return HISTORY_ART / "dpa-history-pt.webp", t("Original study illustration — Portuguese")
    if locale == "fr":
        return HISTORY_ART / "dpa-history-fr.webp", t("Original study illustration — French")
    if locale == "it":
        return HISTORY_ART / "dpa-history-it.webp", t("Original study illustration — Italian")
    if locale == "ru":
        return HISTORY_ART / "dpa-history-ru.webp", t("Original study illustration — Russian")
    if locale == "ko":
        return HISTORY_ART / "dpa-history-ko.webp", t("Original study illustration — Korean")
    return HISTORY_ART / "dpa-history-en.webp", t("Original study illustration — English")


def hlc_artwork(locale="en"):
    """Select a verified original-language global-awareness image and label its language."""
    t = lambda value: health_translate(value, locale)
    if locale == "zh":
        return HISTORY_ART / "hlc-global-history-zh.webp", t("Original study illustration — Simplified Chinese")
    return HISTORY_ART / "hlc-global-history-en.webp", t("Original study illustration — English")


def render_medical_history(locale="en"):
    import streamlit as st
    t = lambda value: health_translate(value, locale)
    st.subheader(t("DPA and advance medical directive chronology"), anchor="dpa-history")
    st.write(t("An advance directive can record treatment preferences, and a health-care power of attorney can identify a person authorized to speak for you when applicable. Neither makes the HLC your decision-maker. The patient’s informed, voluntary choices and local law govern care."))
    milestone = st.selectbox(t("Choose a DPA milestone"), range(len(DPA_HISTORY)), format_func=lambda i: t(DPA_HISTORY[i][0]), key="health_dpa_milestone")
    date, detail, url = DPA_HISTORY[milestone]
    with st.container(border=True):
        st.markdown(f"**{t(date)}**")
        st.write(t(detail))
        st.markdown(t("[Read the supporting source]({url})").format(url=url))
    st.caption(t("The original study artwork is preserved below. Some earlier dates and form details shown in it have not been independently verified; the dated entries above are the sourced reference. Do not use the artwork as a medical directive or legal form."))
    dpa_image, dpa_caption = dpa_artwork(locale)
    with st.expander(t("Open the original illustrated DPA timeline"), expanded=True):
        st.image(str(dpa_image), use_container_width=True)
        st.caption(dpa_caption)
    st.subheader(t("Hospital Liaison Committee — worldwide development"), anchor="hlc-history")
    st.write(t("The HLC provides information and helps patients and clinicians communicate; it does not prescribe treatment, consent for a patient, or guarantee that an alternative to transfusion is medically appropriate."))
    st.markdown(committee_growth_html(locale), unsafe_allow_html=True)
    milestone = st.selectbox(t("Choose an HLC milestone"), range(len(HLC_HISTORY)), format_func=lambda i: t(HLC_HISTORY[i][0]), key="health_hlc_milestone")
    date, detail, url = HLC_HISTORY[milestone]
    with st.container(border=True):
        st.markdown(f"**{t(date)}**")
        st.write(t(detail))
        st.markdown(t("[Read the supporting source]({url})").format(url=url))
    st.caption(t("The original global-awareness chart includes the HLC network and medical-directive development. Its historical language counts describe publication activity, not verified numbers of languages in which legal forms were available. Refer to the sourced milestones and current local resources."))
    hlc_image, hlc_caption = hlc_artwork(locale)
    with st.expander(t("Open the original global-awareness illustration"), expanded=True):
        st.image(str(hlc_image), use_container_width=True)
        st.caption(hlc_caption)
    st.markdown(t("[Find your country's HLC contact]({HLC}) · [International Hospital Information Services office]({HLC_INTERNATIONAL})").format(HLC=HLC, HLC_INTERNATIONAL=HLC_INTERNATIONAL))



def health_panel():
    import streamlit as st
    locale = st.query_params.get("lang", st.session_state.get("ns_network_language", "en"))
    st.header(navigation_label(locale))
    t = lambda value: health_translate(value, locale)
    if locale in HEALTH_LOCALES:
        st.info(t("Draft translation — clinical and legal terminology awaits qualified review. External sources and original illustrations may be in another language."))
    elif locale != "en":
        st.info(t('English medical and legal study text — translations require review before release. The linked Bible and JW resources offer language selection.'))
    st.caption(t('Educational study • Religious interpretation and clinical evidence are distinguished. Sources reviewed December 29, 2026.'))
    st.markdown(personal_choice_html(locale), unsafe_allow_html=True)
    render_visual_studio(locale)
    render_hygiene_studio(locale)
    st.markdown(t('### The sacredness of life and blood'))
    st.markdown(t('**Hospital Liaison Committee (HLC): [worldwide contact directory]({HLC})**').format(HLC=HLC))
    st.markdown(t('### Hematology / Blood'))
    st.write(t('Hematology is the study of blood, blood-forming tissues and blood disorders. Routine diagnostic blood work is different from receiving a transfusion.'))
    st.markdown(t('### Clinical and biblical reference notes'))
    sample, salvage = st.columns(2)
    with sample:
        with st.container(border=True):
            st.markdown(t('**Routine blood work — diagnostic testing**'))
            st.markdown(t('A clinician collects a sample of your own blood for a laboratory to analyze. No donor blood is transfused. Many Jehovah’s Witnesses accept routine blood tests as part of personal health care; this is distinct from donating blood for another person’s transfusion.'))
            st.write(t('Examples: a complete blood count (CBC) measures blood cells, hemoglobin and platelets; other tests can help evaluate organ function, iron deficiency or a medical condition.'))
            st.markdown(t('[Blood testing (MedlinePlus)]({BLOOD_TESTS}) · [Complete blood count (CBC)]({CBC})').format(BLOOD_TESTS=BLOOD_TESTS, CBC=CBC))
    with salvage:
        with st.container(border=True):
            st.markdown(t("**Cell salvage — the patient's own blood**"))
            st.write(t('During suitable operations, medical equipment may collect the patient’s own lost blood, process it and return it to that same patient. This is not a transfusion of another person’s blood. It is an individual conscience decision; discuss the exact procedure and suitability with the clinical team.'))
            st.markdown(t("[Current Witness guidance on one's own blood]({JW_OWN}) · [Clinical blood-management guideline]({NICE})").format(JW_OWN=JW_OWN, NICE=NICE))
    st.markdown(study_html(locale, include_scriptures=False), unsafe_allow_html=True)
    st.markdown(t('[Official Witness FAQ]({JW_FAITH}) · [Current medical guidance for clinicians]({JW_MEDICAL}) · [Use of one’s own blood]({JW_OWN})').format(JW_FAITH=JW_FAITH, JW_MEDICAL=JW_MEDICAL, JW_OWN=JW_OWN))
    st.markdown(t('### Fractions in everyday human biology'))
    st.write(t('Albumin is made in the liver and helps maintain fluid in the bloodstream. Immunoglobulins are antibodies made by the immune system. Secretory IgA occurs naturally in human breast milk. These examples show that proteins found in blood can also have distinct roles in the body; they do not establish that any particular medical product is appropriate or acceptable.'))
    st.markdown(t('[Albumin (MedlinePlus)]({ALBUMIN}) · [Human milk antibodies (published medical review)]({MILK})').format(ALBUMIN=ALBUMIN, MILK=MILK))
    st.markdown(t('### Why the route of administration matters in the Witness interpretation'))
    st.markdown(t('**Biblical instruction → religious interpretation → personal treatment decision**'))
    analogy, application = st.columns(2)
    with analogy:
        with st.container(border=True):
            st.markdown(t('**Analogy: a commitment to abstain from alcohol**'))
            st.write(t('Drinking alcohol  |  Introducing alcohol by a different route'))
            st.markdown(t('↓ **Changing the route does not change the commitment.**'))
    with application:
        with st.container(border=True):
            st.markdown(t('**Witness application: whole donor blood**'))
            st.write(t('Biblical accounts of eating blood  |  Modern whole-blood transfusion'))
            st.markdown(t('↓ **The religious objection concerns receiving whole donor blood, not only the route.**'))
    st.write(t("Witnesses reason that a religious instruction to abstain from a substance is not necessarily limited to consuming it by mouth. The comparison with abstaining from alcohol is an analogy about the meaning of abstinence, not an assertion that blood and alcohol have the same medical effects, or a recommendation to administer alcohol intravenously. The cited scriptures concern eating or abstaining from blood; they do not explicitly describe modern transfusion or a person's own-blood procedures."))
    st.markdown(t('### Present-day medical care and patient blood management'))
    st.warning(t('These are topics to discuss with qualified clinicians, not instructions to choose or refuse treatment. Transfusions can be medically necessary and lifesaving, particularly in severe hemorrhage or anemia. Alternatives may not work quickly enough or be suitable. Do not delay emergency care; contact your local emergency service if needed.'))
    for heading, detail, url in OPTIONS:
        with st.container(border=True):
            st.markdown(f"**{t(heading)}**")
            st.write(t(detail))
            st.markdown(t('[Clinical reference]({url})').format(url=url))
    st.markdown(t('[MedlinePlus: blood transfusions]({TRANSFUSION}) · [WHO patient blood management]({WHO}) · [NICE clinical guideline]({NICE})').format(TRANSFUSION=TRANSFUSION, WHO=WHO, NICE=NICE))
    st.markdown(t('### Hospital Liaison Committee (HLC)'))
    st.write(t('The worldwide HLC network offers free, around-the-clock information and coordination support to healthcare professionals caring for Jehovah’s Witness patients. Patients may ask their care team or local congregation for help contacting an HLC. Its role is to facilitate communication and help clinicians locate relevant medical literature, not to replace clinicians or guarantee a particular treatment.'))
    st.markdown(t("[Find your country's HLC contact]({HLC}) · [International Hospital Information Services office]({HLC_INTERNATIONAL})").format(HLC=HLC, HLC_INTERNATIONAL=HLC_INTERNATIONAL))
    st.markdown(t('### Advance health care directives and a durable power of attorney'))
    st.write(t('Discuss and document your own choices about whole blood, each primary component, fractions and own-blood procedures. Ask about the precise medical products, benefits, risks and available alternatives. An advance directive may combine treatment instructions and appointment of a health care agent; a backup agent can be named where local law permits. Laws and form requirements vary by jurisdiction and situation, including care of minors.'))
    st.markdown(t('- [Pennsylvania: official example combining a living will and durable health care power of attorney]({PA_FORM})\n- [United States: National Institute on Aging advance care planning and locating state forms]({NIA})\n- [Witness medical library and HLC resources]({JW_MEDICAL})').format(PA_FORM=PA_FORM, NIA=NIA, JW_MEDICAL=JW_MEDICAL))
    st.caption(t('Consult a qualified local healthcare professional or legal adviser for your particular situation. Share current copies with your clinician and chosen agent as appropriate. No personal health information is collected by this study.'))
    render_medical_history(locale)
    st.divider()
    st.markdown(t('### Looking ahead — professions of purpose in the new world'))
    st.write(t("The following supplied study illustrations imagine skills being redirected from today's needs toward constructive service in a peaceful future: administration, resolving disagreements, scientific research and caring for creation. This is an expression of hope, not a prediction of specific future jobs or a proposal to dismantle current institutions. See Isaiah 65:21–23, Micah 4:3–4 and Revelation 21:3–4."))
    st.markdown(t('[Isaiah 65]({BIBLE}isaiah/65/) · [Micah 4]({BIBLE}micah/4/) · [Revelation 21]({BIBLE}revelation/21/)').format(BIBLE=BIBLE))
    # Prefer the original artwork in the selected language, then the English items.
    ordered = sorted(FUTURE_ART, key=lambda a: (a[1] != locale, a[1] != "en"))
    for title, lang, filename in ordered:
        path = ROOT / "assets/study/future-professions" / filename
        if path.is_file():
            with st.expander(t(title) + " — " + {"en":t("English"),"ja":t("Japanese"),"ko":t("Korean")}[lang], expanded=(title == "Professions of Purpose in Paradise")):
                st.image(str(path), use_container_width=True)
                st.caption(t('Original supplied illustration; imaginative application, not a medical or doctrinal source.'))
