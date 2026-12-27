"""Interactive research chart: from Jewish roots to the Christian Greek Scriptures."""
import streamlit as st

from network_language import translate as t

# Counts describe arrangements, not additional Hebrew-scripture content.
CANON_COUNTS = {"Torah": 5, "Prophets": 8, "Writings": 11}
WRITERS = {
    "Matthew": ("Gospel of Matthew", "Tax collector and apostle in the Jewish setting of Jesus’ ministry; traditionally identified as the Gospel writer.", "Matthew 9:9; 10:3", "matthew/9"),
    "Mark": ("Gospel of Mark", "John Mark is associated with the early Jerusalem congregation and Barnabas; the Gospel attribution is traditional.", "Acts 12:12, 25; Colossians 4:10", "acts/12"),
    "Luke": ("Luke and Acts", "A physician and companion of Paul. Luke’s ethnicity is uncertain; Jehovah’s Witnesses consider it possible he was a Greek-speaking Jew. A Greek name and Greek writing do not establish Gentile ancestry.", "Colossians 4:10–14; Luke 1:1–4; Romans 3:1–2", "colossians/4"),
    "John": ("John, three letters and Revelation", "The apostle was a fisherman and son of Zebedee. Identification across these writings follows traditional and Witness attribution.", "Matthew 4:21–22; John 21:24; Revelation 1:9", "john/21"),
    "Paul": ("Letters attributed to Paul", "Paul describes his Israelite and Benjaminite background. He was from Tarsus and served both Jews and Gentiles as a Christian missionary. Hebrews is traditionally attributed to him by Witnesses but its authorship is disputed.", "Philippians 3:5; Acts 22:3; Romans 11:1", "philippians/3"),
    "James": ("Letter of James", "Traditionally identified with Jesus’ brother, a leader of the Jerusalem congregation, not the apostle James son of Zebedee.", "Matthew 13:55; Galatians 1:19; Acts 15:13", "galatians/1"),
    "Peter": ("1 and 2 Peter", "A Jewish fisherman and apostle who preached to both Jewish and Gentile audiences. Attribution of the letters follows the Witness book table; scholarly debate exists.", "Matthew 4:18; Acts 10:34–35; 1 Peter 1:1", "acts/10"),
    "Jude": ("Letter of Jude", "Jude identifies himself as a brother of James and is traditionally understood to be Jesus’ brother. He is not Judas Iscariot or the apostle of the same name.", "Jude 1, 17–18; Matthew 13:55", "jude/1"),
}

ADDITIONS = {
    "Daniel — Prayer of Azariah and Song of the Three Young Men": (
        "Extended furnace episode in Greek Daniel, numbered 3:24–90 in the New American Bible (NAB).",
        "A prayer and hymn embedded between the Hebrew/Aramaic narrative verses. The original language and date of individual additions are debated.",
        "https://bible.usccb.org/bible/daniel/3"),
    "Daniel — Susanna": (
        "Often placed as Daniel 13 in Catholic editions.",
        "A didactic story about false testimony and judgment, preserved in Greek versions; authorship and exact composition date are uncertain.",
        "https://bible.usccb.org/bible/daniel/13"),
    "Daniel — Bel and the Dragon": (
        "Often placed as Daniel 14 in Catholic editions.",
        "Stories contrasting worship of idols with faithfulness to God; preserved in Greek versions. Exact origins are uncertain.",
        "https://bible.usccb.org/bible/daniel/14"),
    "Esther — additions A–F": (
        "Six expanded sections of Greek Esther; placement and numbering vary by edition.",
        "Include dreams, royal decrees, prayers and additional narrative. The Greek form expands a Hebrew text tradition; it does not establish a single political motive for every addition.",
        "https://bible.usccb.org/bible/esther/0"),
}

MILESTONES = {
    "336–323 BCE": ("Alexander’s reign", "Greek language and culture spread through conquered territories; Daniel 8 is connected to Greece in the text and to Alexander in traditional interpretation."),
    "After 323 BCE": ("Successor kingdoms", "The division of Alexander’s empire formed a changing Hellenistic political setting for Jewish communities."),
    "3rd century BCE onward": ("Greek translations of Hebrew Scriptures", "The earliest Septuagint translation of the Torah is traditionally associated with Alexandria. Other translations and additional writings developed over time."),
    "167–160 BCE": ("Maccabean era", "Resistance to Seleucid rule and later Jewish historical writings provide important historical context. Political circumstances alone do not establish when or why every additional text was composed."),
    "63 BCE": ("Roman intervention in Judea", "A new political setting for Jewish communities before the first-century Christian movement."),
    "1st century CE": ("Christian Greek Scriptures", "Christian writings emerged in the Jewish and wider Mediterranean world, largely in Koine Greek. The 27-book collection developed through transmission and recognition over time."),
    "325 CE": ("Council of Nicaea", "A doctrinal council; surviving records do not establish a decision that created the biblical canon."),
    "367 CE": ("Athanasius’s Festal Letter", "The earliest surviving Christian document known to list precisely the 27 books of the present New Testament."),
    "393–419 CE": ("Hippo and Carthage", "Regional North African church decisions recorded canonical lists, including books not in the Witness 66-book collection. These did not represent a single universal act creating all biblical canons."),
}

MANUSCRIPTS = {
    "Papyrus Fouad 266": ("1st century BCE", "The Hebrew tetragrammaton occurs in a Greek text of Deuteronomy.", "https://www.jw.org/en/library/books/Insight-on-the-Scriptures/The-Divine-Name/"),
    "8HevXIIgr": ("Around the turn of the era", "This Greek Minor Prophets scroll from Nahal Hever preserves the divine name in paleo-Hebrew characters.", "https://www.deadseascrolls.org.il/explore-the-archive/manuscript/8Hev1-1"),
    "P.Oxy. 3522": ("1st century CE, approximate", "A Greek fragment of Job preserves the tetragrammaton in paleo-Hebrew.", "https://ccat.sas.upenn.edu/rak/jewishpap.html"),
    "Later Greek codices": ("4th century CE onward", "Greek titles such as Kyrios and sacred-name abbreviations are found instead of the Hebrew name in many surviving copies.", "https://www.jw.org/en/library/books/Insight-on-the-Scriptures/The-Divine-Name/"),
    "Emphatic Diaglott": ("1864", "Benjamin Wilson’s Greek-English Christian Scriptures translation uses Jehovah in selected passages; it is a modern translation, not an ancient manuscript.", "https://www.jw.org/en/library/bible/nwt/appendix-a/divine-name-christian-greek-scriptures"),
}

SOURCES = {
    "Hebrew Bible canon arrangements — Society of Biblical Literature": "https://www.sbl-site.org/wp-content/uploads/2024/10/IntrotoHebrewBible_FP.pdf#page=15",
    "Witness overview of Christian Greek Scriptures": "https://www.jw.org/en/library/books/Insight-on-the-Scriptures/Christian-Greek-Scriptures/",
    "Luke’s background — NWT study note": "https://www.jw.org/en/library/bible/study-bible/books/luke/1/",
    "Daniel textual additions — USCCB introduction": "https://bible.usccb.org/bible/daniel/0",
    "Esther textual versions — USCCB introduction": "https://bible.usccb.org/bible/esther/0",
    "Nicaea and canon history — Southern Baptist Theological Seminary": "https://equip.sbts.edu/article/the-council-of-nicaea-did-not-create-the-canon-of-scripture/",
    "Athanasius and canon formation — Harvard Theological Review": "https://www.cambridge.org/core/journals/harvard-theological-review/article/abs/canon-formation-and-social-conflict-in-fourthcentury-egypt-athanasius-of-alexandrias-thirtyninth-festal-letter/32DE04D9904E7E77475FB529FA4B67BD",
    "Carthage canon — translated historical record": "https://4marksofthechurch.com/synod-of-carthage-397-a-d/",
    "Divine name in Christian Greek Scriptures — NWT Appendix A5": "https://www.jw.org/en/library/bible/nwt/appendix-a/divine-name-christian-greek-scriptures",
    "Scholarly investigation of divine-name textual transmission — North-West University": "https://repository.nwu.ac.za/items/52315e91-6be0-4210-b09c-e70c3c8567e2",
}

SECTIONS = ["Bible collection and language", "Writers and early followers", "Greek additions and canon history", "Divine name in manuscripts"]

def jewish_roots_panel(key, *, initial=0):
    st.subheader(t("From Jewish roots to the New Testament"))
    st.caption(t("Trace the continuity of Scripture, people, language and manuscript evidence. Textual evidence, traditional attribution and religious interpretation are distinguished."))
    section = st.selectbox(t("Explore the research chart"), SECTIONS, index=initial, key=f"{key}_roots_section", format_func=t)
    if section == SECTIONS[0]:
        for col, count, label, detail in zip(st.columns(3), (24, 39, 27),
                                            ("Tanakh", "Hebrew Scriptures", "Christian Greek Scriptures"),
                                            ("5 Torah + 8 Prophets + 11 Writings", "Grouped differently from the Tanakh", "Gospels, Acts, letters and Revelation")):
            with col:
                with st.container(border=True):
                    st.metric(t(label), count)
                    st.caption(t(detail))
        st.markdown("**"+t("39 Hebrew Scriptures + 27 Christian Greek Scriptures = 66 books")+ "**")
        st.write(t("The Jewish Tanakh and the 39-book Hebrew Scripture collection substantially share the same writings, differently grouped and ordered. The 27 Christian books are not part of the Jewish canon. Catholics and Orthodox churches include other writings or expanded forms in their Bibles."))
        st.write(t("The Hebrew Scriptures are predominantly Hebrew, with portions in Aramaic. The Christian Greek Scriptures were transmitted in Koine Greek, the widespread common Greek of the Mediterranean world. Greek translation of earlier Hebrew Scriptures is a separate textual tradition."))
        st.link_button(t("Read Romans 3:1–2"), "https://www.jw.org/en/library/bible/study-bible/books/romans/3/")
        st.link_button(t("Read Luke 24:44"), "https://www.jw.org/en/library/bible/study-bible/books/luke/24/")
    elif section == SECTIONS[1]:
        st.markdown("**"+t("Eight traditional writer attributions used by Jehovah’s Witnesses")+"**")
        st.caption(t("These are the Witness attributions for the 27 books; some authorship identifications are disputed in academic scholarship."))
        writer = st.selectbox(t("Explore a writer"), list(WRITERS), key=f"{key}_roots_writer", format_func=t)
        books, detail, refs, path = WRITERS[writer]
        st.markdown("**"+t(writer)+" — "+t(books)+"**")
        st.write(t(detail))
        st.caption(refs)
        st.link_button(t("Read a related passage"), "https://www.jw.org/en/library/bible/study-bible/books/"+path+"/")
        st.markdown("#### "+t("From literal Israel to an international congregation"))
        for col, heading, description, refs in zip(
            st.columns(3),
            ("Literal Israel", "Jewish followers of Jesus", "Gentile believers included"),
            ("The descendants of Jacob formed Israel, with a covenant and its own historical setting.",
             "Jesus and his earliest disciples lived in a Jewish setting. The early congregation began among Jews and proselytes.",
             "Acts records Gentiles receiving the good news and joining the congregation without requiring Jewish ethnicity."),
            ("Exodus 19:5–6", "Matthew 10:5–6; Acts 2:5–11", "Acts 10:34–35; 15:7–11"),
        ):
            with col:
                with st.container(border=True):
                    st.markdown("**"+t(heading)+"**")
                    st.write(t(description))
                    st.caption(refs)
        st.write(t("Jehovah’s Witnesses interpret Romans 2:28–29 and Galatians 6:16 as supporting spiritual Israel, distinct from literal ethnic Israel. Christian inclusion crosses ethnic boundaries. This theological application is distinct from the history of Jewish people and Judaism."))
        st.link_button(t("Read Galatians 6"), "https://www.jw.org/en/library/bible/study-bible/books/galatians/6/")
    elif section == SECTIONS[2]:
        addition = st.selectbox(t("Compare an addition to Daniel or Esther"), list(ADDITIONS),
                                key=f"{key}_roots_addition", format_func=t)
        placement, detail, url = ADDITIONS[addition]
        st.write(t(placement))
        st.write(t(detail))
        st.link_button(t("View the comparative edition"), url)
        st.caption(t("These passages are included in Catholic and some Orthodox traditions, but are outside the 66-book Witness canon. Canonical status and evidence that a text circulated are different questions."))
        st.markdown("#### "+t("Political and textual chronology"))
        period = st.selectbox(t("Explore a historical period"), list(MILESTONES), key=f"{key}_roots_period", format_func=t)
        heading, detail = MILESTONES[period]
        st.markdown("**"+t(period)+" — "+t(heading)+"**")
        st.write(t(detail))
    else:
        st.markdown("#### "+t("Jehovah — the Hebrew divine name"))
        st.markdown("### יהוה")
        st.caption(t("Tetragrammaton (YHWH); Jehovah is the English form used in the New World Translation."))
        witness = st.selectbox(t("Inspect a manuscript or translation"), list(MANUSCRIPTS),
                               key=f"{key}_roots_manuscript", format_func=t)
        date, detail, url = MANUSCRIPTS[witness]
        st.markdown("**"+t(witness)+" — "+t(date)+"**")
        st.write(t(detail))
        st.link_button(t("Open the evidence source"), url)
        st.info(t("Some surviving early Greek translations of Hebrew Scriptures preserve the Hebrew divine name. This does not prove that every early Greek copy did so, nor is it direct physical evidence of the name in an original Christian Greek Scripture manuscript. No original autograph of those writings is known to survive; surviving Greek New Testament manuscripts do not establish the tetragrammaton in their text."))
        st.write(t("The New World Translation uses Jehovah 237 times in the Christian Greek Scriptures. Jehovah’s Witnesses explain this usage as restoration based on textual and scriptural evidence, an interpretive translation decision rather than an extant autograph reading."))
    with st.expander(t("Research sources and manuscript provenance")):
        for label, url in SOURCES.items():
            st.link_button(t(label), url)
