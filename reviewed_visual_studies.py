"""Corrected interactive studies for original artwork which could not be republished."""
import streamlit as st
import plotly.graph_objects as go
from network_language import translate as t

BIBLE = "https://www.jw.org/en/library/bible/study-bible/books/"
WOL_SHEM = "https://wol.jw.org/en/wol/d/r1/lp-e/1200003997"
WOL_MELCHIZEDEK = "https://wol.jw.org/en/wol/d/r1/lp-e/1200002970"
WOL_CHRONOLOGY = "https://wol.jw.org/en/wol/d/r1/lp-e/1102013279"
WOL_CALENDAR = "https://wol.jw.org/en/wol/d/r1/lp-e/1200271562"
MET_UMAYYAD = "https://www.metmuseum.org/essays/the-art-of-the-umayyad-period-661-750"
MET_TRADE = "https://www.metmuseum.org/ru/toah/ht/08/sse.html"
SYMBOLS = "https://www.edu.gov.mb.ca/k12/docs/support/world_religions/islam/full_doc.pdf#page=182"
Q127 = "https://quran.com/al-baqarah?startingVerse=127&translations=20"
Q1437 = "https://quran.com/ibrahim/37"
Q367 = "https://quran.com/ali-imran/67/translations/en?translations=131"
Q933 = "https://quran.com/en/at-tawbah/33"
Q96 = "https://quran.com/al-alaq/1"
LDS = "https://www.churchofjesuschrist.org/study/history/topics/joseph-smiths-first-vision-accounts?lang=eng"
CAMBRIDGE = "https://www.cam.ac.uk/stories/romancrucifixion"
JW_STAKE = "https://www.jw.org/en/bible-teachings/questions/did-jesus-die-on-cross/"
ALLAH = "https://www.encyclopedia.com/philosophy-and-religion/islam/islam/allah"

# Dates come from the Witness chronology, not independent archaeology.
LIFESPANS = (("Shem", 2468, 1868), ("Abraham", 2018, 1843))
OVERLAP = 2018 - 1868

def refs(*references):
    for label, path in references:
        st.markdown(f"[{label}]({BIBLE}{path}/)")

def shem_figure():
    fig = go.Figure()
    for (name, born, died), color in zip(LIFESPANS, ("#c99c52", "#5893cb")):
        fig.add_trace(go.Scatter(x=[-born, -died], y=[t(name), t(name)], mode="lines+markers",
                                 line=dict(color=color, width=12), marker=dict(size=10),
                                 customdata=[f"{born} BCE", f"{died} BCE"],
                                 hovertemplate="%{y}: %{customdata}<extra></extra>", name=t(name)))
    fig.add_vrect(x0=-2018, x1=-1868, opacity=.14, fillcolor="#68b38b", line_width=0)
    fig.update_xaxes(range=[-2510,-1800], tickvals=[-2400,-2200,-2000,-1800],
                     ticktext=["2400 BCE","2200 BCE","2000 BCE","1800 BCE"])
    fig.update_layout(height=260, margin=dict(l=12,r=15,t=8,b=30), showlegend=False)
    return fig

def melchizedek_study(key):
    with st.expander(t("Melchizedek — king and priest"), expanded=False):
        st.write(t("Genesis 14 identifies Melchizedek as king of Salem and priest of the Most High God. Psalm 110:4 and Hebrews 7 relate his priestly role to Christ. Scripture does not identify him as Shem."))
        st.plotly_chart(shem_figure(), use_container_width=True, key=f"{key}_shem_timeline")
        st.caption(t("Shem: 2468–1868 BCE · Abraham: 2018–1843 BCE"))
        st.metric(t("Overlap of recorded lifespans in Witness chronology"), f"{OVERLAP} {t('years')}")
        st.caption(t("The shaded interval is possible contemporaneity, not proof of identity. Dates follow the published Jehovah’s Witness chronology, not archaeological confirmation. The exact year of the meeting with Melchizedek is not asserted."))
        lesson = st.selectbox(t("Explore the evidence"), ["Recorded account", "Shem and Abraham", "Priestly comparison"],
                              format_func=t, key=f"{key}_melchizedek_evidence")
        if lesson == "Recorded account":
            st.write(t("Melchizedek blessed Abraham, who gave him a tenth. No genealogy, parentage or age for Melchizedek is recorded."))
            refs(("Genesis 14:18–20","genesis/14"),("Hebrews 7:1–3","hebrews/7"))
        elif lesson == "Shem and Abraham":
            st.write(t("Genesis 11:10–11 records Shem's age and lifespan. The Witness timeline places his birth in 2468 BCE and death in 1868 BCE; Abraham lived from 2018 to 1843 BCE. Their overlap permits a hypothesis, not an identification."))
            refs(("Genesis 11:10–11","genesis/11"))
        else:
            st.write(t("Hebrews focuses on the priestly pattern. Melchizedek's lack of recorded genealogy illustrates the enduring priesthood of Christ; this is not a claim that Jesus had no beginning."))
            refs(("Psalm 110:4","psalms/110"),("Hebrews 7:15–17","hebrews/7"))
        st.markdown(f"[{t('Insight — Shem')}]({WOL_SHEM}) · [{t('Insight — Melchizedek')}]({WOL_MELCHIZEDEK}) · [{t('Published Witness timeline')}]({WOL_CHRONOLOGY}) · [{t('Calendar chronology')}]({WOL_CALENDAR})")
        st.caption(t("The unclear supplied screenshots are not displayed. This corrected study preserves the research question without reproducing their inconsistent dates."))

# English and Spanish are explicitly authored here; original Spanish chart concepts are retained.
ABRAHAM = {
    "geography": {
        "title": ("Abraham's geography","La geografía de Abrahán"),
        "left": ("Genesis describes travel from Ur through Haran to Canaan, a stay in Egypt, and other places in the region.",
                 "Génesis describe el viaje de Ur, pasando por Harán, a Canaán, una estancia en Egipto y otros lugares de la región."),
        "right": ("Quran 2:127 describes Abraham and Ishmael raising the foundations of the House; 14:37 mentions descendants near the Sacred House. Islamic tradition associates these with Mecca.",
                  "Corán 2:127 describe a Abrahán e Ismael levantando los cimientos de la Casa; 14:37 menciona descendientes cerca de la Casa Sagrada. La tradición islámica los relaciona con La Meca."),
        "note": ("These are different textual emphases. The existence of ancient named cities does not in itself prove an individual's travels.",
                 "Son énfasis textuales diferentes. La existencia de ciudades antiguas no demuestra por sí sola los viajes de una persona."),
        "links": (("Genesis 11",BIBLE+"genesis/11/"),("Genesis 12",BIBLE+"genesis/12/"),("Quran 2:127",Q127),("Quran 14:37",Q1437)),
    },
    "household": {
        "title": ("Household and covenant","Familia y pacto"),
        "left": ("Genesis names Isaac and Ishmael as Abraham's sons and describes the covenant through Isaac.",
                 "Génesis identifica a Isaac e Ismael como hijos de Abrahán y describe el pacto por medio de Isaac."),
        "right": ("Quran 2:127 connects Abraham and Ishmael with the House; 3:67 describes Abraham as devoted to God.",
                  "Corán 2:127 relaciona a Abrahán e Ismael con la Casa; 3:67 presenta a Abrahán como entregado a Dios."),
        "note": ("Read each account within its own tradition. The passages do not serve as archaeological evidence for either narrative.",
                 "Lea cada relato dentro de su tradición. Los pasajes no constituyen por sí mismos pruebas arqueológicas de ninguno de los relatos."),
        "links": (("Genesis 17",BIBLE+"genesis/17/"),("Quran 2:127",Q127),("Quran 3:67",Q367)),
    },
    "symbols": {
        "title": ("Crescent and star","La media luna y la estrella"),
        "left": ("Crescents and stars appear in cultures and coinage predating Islam, including Mesopotamian and Byzantine contexts.",
                 "La media luna y la estrella aparecen en culturas y monedas anteriores al islam, incluso en contextos mesopotámicos y bizantinos."),
        "right": ("The combination later became closely associated with Ottoman identity and many Muslim-majority countries.",
                  "La combinación llegó a asociarse estrechamente con la identidad otomana y muchos países de mayoría musulmana."),
        "note": ("A symbol's historical use does not establish a religious command or prove a person's beliefs.",
                 "El uso histórico de un símbolo no establece un mandato religioso ni demuestra las creencias de una persona."),
        "links": (("Manitoba education resource — Islamic symbols",SYMBOLS),),
    },
    "name": {
        "title": ("Divine name and Arabic usage","El nombre divino y el uso árabe"),
        "left": ("The Hebrew Bible includes the divine name YHWH; Jehovah is the form used by the New World Translation in English.",
                 "La Biblia hebrea contiene el nombre divino YHWH; Jehová es la forma que emplea la Traducción del Nuevo Mundo en español."),
        "right": ("Allah is the Arabic word for God and is used by Arabic-speaking Muslims and Christians, including in Arabic Bible translations.",
                  "Alá es la palabra árabe para Dios y la emplean musulmanes y cristianos de habla árabe, incluso en traducciones de la Biblia."),
        "note": ("A shared word does not imply identical theological beliefs. Compare the distinctions of names and titles.",
                 "Compartir una palabra no implica creencias teológicas idénticas. Compare las diferencias entre nombres y títulos."),
        "links": (("Exodus 3:15",BIBLE+"exodus/3/"),("Arabic terminology",ALLAH)),
    },
}

HISTORY = {
    "early": (("7th century — Arabia and early caliphates", "Siglo VII — Arabia y los primeros califatos"),
              ("Islam arose in Arabia. Early Muslim-ruled states expanded through military campaigns and conversion.",
               "El islam surgió en Arabia. Los primeros Estados gobernados por musulmanes se extendieron mediante campañas militares y conversiones."),MET_UMAYYAD),
    "umayyad": (("661–750 CE — Umayyad period", "661–750 e. c. — período omeya"),
                ("The Umayyad polity extended from North Africa and Iberia to the Indus region; local artistic traditions remained influential.",
                 "El Estado omeya se extendió desde el norte de África y la península ibérica hasta la región del Indo; las tradiciones artísticas locales siguieron influyendo."),MET_UMAYYAD),
    "trade": (("1400–1600 CE — maritime trade", "1400–1600 e. c. — comercio marítimo"),
              ("Trading communities in Southeast Asia helped spread Islam; this history differs from military expansion.",
               "Las comunidades comerciales del sudeste asiático ayudaron a difundir el islam; esta historia difiere de la expansión militar."),MET_TRADE),
    "texts": (("Religious texts and state policy", "Textos religiosos y política estatal"),
              ("Quran 9:33 expresses a religious claim. Historical state actions must be studied in political, economic and social context, not assigned to a single passage or to all modern believers.",
               "Corán 9:33 expresa una afirmación religiosa. Las acciones de los Estados deben estudiarse en su contexto político, económico y social, sin atribuirlas a un solo pasaje ni a todos los creyentes actuales."),Q933),
}

TESTIMONY = {
    "birth": ("Jesus' birth narratives", "Luke describes shepherds visiting the infant; Matthew describes astrologers visiting the child on a separate occasion. These are reports within the Gospel accounts, not a single contemporaneous witness list.", (("Matthew 2","matthew/2"),("Luke 2","luke/2")), None),
    "resurrection": ("Jesus' resurrection", "The Gospels report appearances to women and other disciples. Paul also lists reported appearances in 1 Corinthians 15. Distinguish the reports from independent external verification.", (("Matthew 28","matthew/28"),("Luke 24","luke/24"),("1 Corinthians 15","1-corinthians/15")), None),
    "paul": ("Paul's conversion", "Acts describes traveling companions and Ananias. The companions' experience and Paul's reported encounter are not identical; compare Acts 9 and Acts 22 in context.", (("Acts 9","acts/9"),("Acts 22","acts/22")), None),
    "quran": ("Muhammad's first revelation", "Islamic tradition identifies the opening verses of Quran 96 with the beginning of revelation. Distinguish the sacred text, tradition about the experience, and subsequent historical testimony.", (), Q96),
    "lds": ("Joseph Smith's First Vision", "The Latter-day Saint historical resource distinguishes Joseph Smith's four firsthand accounts from five descriptions written by contemporaries. Later accounts are not necessarily eyewitness accounts of the original event.", (), LDS),
}

def bilingual_choice(key):
    locale = st.query_params.get("lang", st.session_state.get("ns_network_language", "en"))
    preference_key = f"{key}_locale"
    if st.session_state.get(preference_key) != locale:
        st.session_state.pop(key, None)
        st.session_state[preference_key] = locale
    return st.radio(t("Study language"), ["English", "Español"],
                    index=int(locale == "es"), horizontal=True, key=key)


def compare_abraham(key):
    lang = bilingual_choice(f"{key}_abraham_lang")
    n = int(lang == "Español")
    pick = st.selectbox(("Choose a comparison","Elija una comparación")[n], list(ABRAHAM),
                        format_func=lambda v: ABRAHAM[v]["title"][n], key=f"{key}_abraham_pick")
    row = ABRAHAM[pick]
    a,b = st.columns(2)
    with a:
        st.markdown("**" + ("Bible / earlier context","Biblia / contexto anterior")[n] + "**")
        st.write(row["left"][n])
    with b:
        st.markdown("**" + ("Islamic texts / later context","Textos islámicos / contexto posterior")[n] + "**")
        st.write(row["right"][n])
    st.caption(row["note"][n])
    for label,url in row["links"]:
        st.markdown(f"[{label}]({url})")

def compare_history(key):
    lang = bilingual_choice(f"{key}_history_lang")
    n = int(lang == "Español")
    st.caption(("Compare political history, conversion and trade separately.",
                "Compare por separado la historia política, la conversión y el comercio.")[n])
    pick = st.selectbox(("Select a historical theme","Seleccione un tema histórico")[n], list(HISTORY),
                        format_func=lambda v: HISTORY[v][0][n], key=f"{key}_history_pick")
    label,description,url = HISTORY[pick]
    st.markdown(f"**{label[n]}**")
    st.write(description[n])
    st.markdown(f"[{('Read the source','Consulte la fuente')[n]}]({url})")
    st.caption(("This study does not rank religions or infer the motives of individuals from their identity.",
                "Este estudio no clasifica religiones ni infiere las motivaciones de personas a partir de su identidad.")[n])

def compare_testimony(key):
    selection = st.selectbox(t("Select an account to examine"), list(TESTIMONY),
                             format_func=lambda v: t(TESTIMONY[v][0]), key=f"{key}_testimony_pick")
    title,body,scriptures,source = TESTIMONY[selection]
    st.markdown(f"**{t(title)}**")
    st.write(t(body))
    refs(*scriptures)
    if source:
        st.markdown(f"[{t('Read the tradition’s source')}]({source})")
    st.caption(t("A written report, firsthand recollection, later testimony and independent physical evidence are different kinds of evidence. Do not treat the number of people named in a religious account as proof or disproof of a supernatural claim."))

def execution_ransom(key):
    section = st.selectbox(t("Choose evidence or meaning"), ["Biblical text", "Roman archaeological evidence", "The ransom"],
                           format_func=t, key=f"{key}_ransom_pick")
    if section == "Biblical text":
        st.write(t("John 20:25 records Thomas referring to nail marks. The Bible does not specify the exact construction or shape of the execution instrument. Jehovah’s Witnesses understand Jesus to have died on an upright stake."))
        refs(("John 20:25–27","john/20"),("John 19:17–18","john/19"))
        st.markdown(f"[{t('Jehovah’s Witnesses — Did Jesus Die on a Cross?')}]({JW_STAKE})")
    elif section == "Roman archaeological evidence":
        st.write(t("The Fenstanton discovery is rare physical evidence of Roman crucifixion. It is a different individual, place and period; it does not establish the exact form of Jesus’ execution instrument."))
        st.markdown(f"[{t('University of Cambridge — Fenstanton archaeological discovery')}]({CAMBRIDGE})")
        st.caption(t("The supplied anatomical reconstruction is not reproduced; the research does not establish its proposed arrangement."))
    else:
        st.write(t("John identifies Jesus as God's Lamb. First Timothy describes Christ's corresponding ransom; Romans 5 contrasts Adam's disobedience with Christ's obedience. These passages explain the spiritual meaning, rather than the mechanics of an execution."))
        refs(("John 1:29","john/1"),("1 Timothy 2:5–6","1-timothy/2"),("Romans 5:12–21","romans/5"),("1 Peter 1:18–19","1-peter/1"))

TOPICS = {
    "abraham": ("Abraham, symbols and comparative geography",compare_abraham),
    "history": ("Religious history — texts, states and trade",compare_history),
    "testimony": ("Religious accounts and types of testimony",compare_testimony),
    "ransom": ("Jesus' execution — text, archaeology and ransom",execution_ransom)
}
BOOK_TOPICS = {
    "Genesis": ("abraham",), "Exodus": ("abraham",), "Psalms": ("abraham",),
    "Matthew": ("testimony", "ransom"), "Mark": ("ransom",), "Luke": ("testimony", "ransom"),
    "John": ("testimony", "ransom"), "Acts": ("testimony",), "Romans": ("ransom",),
    "1 Corinthians": ("testimony", "ransom"), "1 Timothy": ("ransom",), "1 Peter": ("ransom",),
    "Revelation": ("ransom",)
}

def reviewed_visual_panel(key, topics):
    if not topics:
        return
    with st.expander(t("Compare source evidence and corrected research charts"), expanded=False):
        st.caption(t("The original materials inspired these studies; unsupported claims and unclear images have not been republished. The 66-book Scripture BI framework is separate from other traditions’ writings."))
        for topic in topics:
            title, fn = TOPICS[topic]
            st.markdown("#### "+t(title))
            fn(f"{key}_{topic}")
