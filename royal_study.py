"""Recorded reigns and selected royal relationships in Kings and Chronicles."""
import json
import streamlit as st
from network_language import translate as t

# Durations are the recorded biblical reign lengths, not calculated calendar spans.
# Keep separate records for identically named kings in different kingdoms.
RULERS = {
    "United monarchy and transition": {
        "Saul": ("40 years", "Acts 13:21; 1 Samuel 10", "acts/13", "First king of Israel; father of Jonathan and of Ish-bosheth."),
        "Ish-bosheth": ("2 years", "2 Samuel 2:8–11", "2-samuel/2", "Saul’s son ruled over Israel during the transition while David ruled Judah."),
        "David": ("40 years", "2 Samuel 5:4–5; 1 Chronicles 3:1–9", "2-samuel/5", "Ruled Judah at Hebron and then Israel at Jerusalem; father of Solomon and Nathan."),
        "Solomon": ("40 years", "1 Kings 11:42; 2 Chronicles 9:30", "2-chronicles/9", "David’s son; built the temple; succeeded by Rehoboam. The kingdom divided after his reign."),
    },
    "Israel": {
        "Jeroboam I": ("22 years", "1 Kings 14:20", "1-kings/14", "Son of Nebat; first ruler of the northern kingdom after the division."),
        "Nadab": ("2 years", "1 Kings 15:25", "1-kings/15", "Son of Jeroboam I; succeeded by Baasha."),
        "Baasha": ("24 years", "1 Kings 15:33", "1-kings/15", "Son of Ahijah, from Issachar; founded a new royal house."),
        "Elah": ("2 years", "1 Kings 16:8", "1-kings/16", "Son of Baasha; succeeded by Zimri."),
        "Zimri": ("7 days", "1 Kings 16:15", "1-kings/16", "Brief reign in Tirzah before Omri’s rise."),
        "Omri": ("12 years", "1 Kings 16:21–28", "1-kings/16", "Rivalry with Tibni preceded full rule; established Samaria and fathered Ahab."),
        "Ahab": ("22 years", "1 Kings 16:29–31", "1-kings/16", "Omri’s son; married Jezebel. His house was linked to Judah through Athaliah."),
        "Ahaziah": ("2 years", "1 Kings 22:51", "1-kings/22", "Ahab’s son and northern king; distinct from Ahaziah of Judah, Athaliah’s son."),
        "Jehoram": ("12 years", "2 Kings 3:1", "2-kings/3", "Ahab’s son, also called Joram; distinct from Jehoshaphat’s son of the same name in Judah."),
        "Jehu": ("28 years", "2 Kings 10:36", "2-kings/10", "Founded a new northern royal house after the dynasty of Ahab."),
        "Jehoahaz": ("17 years", "2 Kings 13:1", "2-kings/13", "Son of Jehu; the Witness chronology distinguishes overlapping and sole rule."),
        "Jehoash": ("16 years", "2 Kings 13:10", "2-kings/13", "Son of Jehoahaz; distinct from Jehoash of Judah, the son of Ahaziah."),
        "Jeroboam II": ("41 years", "2 Kings 14:23", "2-kings/14", "Son of Jehoash of Israel; not the first Jeroboam."),
        "Zechariah": ("6 months", "2 Kings 15:8", "2-kings/15", "Son of Jeroboam II; last ruler of Jehu’s dynasty."),
        "Shallum": ("1 month", "2 Kings 15:13", "2-kings/15", "Son of Jabesh; succeeded by Menahem."),
        "Menahem": ("10 years", "2 Kings 15:17–20", "2-kings/15", "Son of Gadi; paid tribute to Assyria."),
        "Pekahiah": ("2 years", "2 Kings 15:23", "2-kings/15", "Son of Menahem; succeeded by Pekah."),
        "Pekah": ("20 years", "2 Kings 15:27–30", "2-kings/15", "Son of Remaliah; reign is associated with growing Assyrian pressure."),
        "Hoshea": ("9 years", "2 Kings 17:1–6", "2-kings/17", "Son of Elah; last northern king before the Assyrian conquest of Samaria."),
    },
    "Judah": {
        "Rehoboam": ("17 years", "2 Chronicles 12:13", "2-chronicles/12", "Son of Solomon and Naamah; first southern king after the division."),
        "Abijah": ("3 years", "2 Chronicles 13:1–2", "2-chronicles/13", "Son of Rehoboam; also called Abijam in Kings."),
        "Asa": ("41 years", "1 Kings 15:10; 2 Chronicles 14–16", "1-kings/15", "Son of Abijah; Chronicles records religious reforms and later failures."),
        "Jehoshaphat": ("25 years", "2 Chronicles 20:31", "2-chronicles/20", "Son of Asa; made a marriage alliance with Ahab’s house."),
        "Jehoram": ("8 years", "2 Chronicles 21:5–6", "2-chronicles/21", "Son of Jehoshaphat; married Athaliah of Ahab’s house; not Jehoram of Israel."),
        "Ahaziah": ("1 year", "2 Chronicles 22:1–3", "2-chronicles/22", "Son of Jehoram of Judah and Athaliah; father of Jehoash of Judah."),
        "Athaliah": ("6 years", "2 Chronicles 22:10–12; 23:1", "2-chronicles/22", "Queen and usurper; mother of Ahaziah of Judah and grandmother of Jehoash. David’s line survived through Jehoash."),
        "Jehoash": ("40 years", "2 Chronicles 24:1", "2-chronicles/24", "Also called Joash; son of Ahaziah of Judah and Zibiah. Protected by Jehoshabeath and Jehoiada."),
        "Amaziah": ("29 years", "2 Chronicles 25:1", "2-chronicles/25", "Son of Jehoash of Judah; father of Uzziah."),
        "Uzziah": ("52 years", "2 Chronicles 26:3", "2-chronicles/26", "Also called Azariah; became king after Amaziah."),
        "Jotham": ("16 years", "2 Chronicles 27:1", "2-chronicles/27", "Son of Uzziah; previously administered the royal household."),
        "Ahaz": ("16 years", "2 Chronicles 28:1", "2-chronicles/28", "Son of Jotham; father of Hezekiah."),
        "Hezekiah": ("29 years", "2 Chronicles 29:1", "2-chronicles/29", "Son of Ahaz; restored temple worship. Reign overlaps the Assyrian period."),
        "Manasseh": ("55 years", "2 Chronicles 33:1–13", "2-chronicles/33", "Son of Hezekiah; Chronicles records misconduct followed by repentance."),
        "Amon": ("2 years", "2 Chronicles 33:21–25", "2-chronicles/33", "Son of Manasseh; father of Josiah."),
        "Josiah": ("31 years", "2 Chronicles 34:1", "2-chronicles/34", "Son of Amon; associated with reforms and the discovery of the Law."),
        "Jehoahaz": ("3 months", "2 Chronicles 36:1–4", "2-chronicles/36", "Son of Josiah; also called Shallum; distinct from Jehoahaz of Israel."),
        "Jehoiakim": ("11 years", "2 Chronicles 36:5", "2-chronicles/36", "Son of Josiah, originally named Eliakim; father of Jehoiachin."),
        "Jehoiachin": ("3 months, 10 days", "2 Chronicles 36:9", "2-chronicles/36", "Son of Jehoiakim; also called Jeconiah; taken to Babylon."),
        "Zedekiah": ("11 years", "2 Chronicles 36:11–21", "2-chronicles/36", "Son of Josiah and uncle of Jehoiachin; last ruler before Jerusalem’s destruction."),
    },
}

# Edge types are parentage, marriage, and protective action, never interchangeable.
FAMILIES = {
    "David’s household and royal descent": {
        "nodes": {"David":"Judah","Bathsheba":"Other","Solomon":"Judah","Nathan":"Judah","Maacah (daughter of Talmai)":"Other","Absalom":"Judah"},
        "edges": [("David","Bathsheba","marriage"),("David","Maacah (daughter of Talmai)","marriage"),
                  ("David","Solomon","parent"),("Bathsheba","Solomon","parent"),("David","Nathan","parent"),
                  ("Bathsheba","Nathan","parent"),("David","Absalom","parent"),("Maacah (daughter of Talmai)","Absalom","parent")],
        "text":"1 Chronicles 3 records David’s children through several women. Solomon and Nathan were sons of Bathsheba; Absalom’s mother Maacah was the daughter of the king of Geshur. Matthew’s genealogy follows Solomon after David; Luke’s follows Nathan.",
        "refs":[("1 Chronicles 3:1–9","1-chronicles/3"),("2 Samuel 11:27","2-samuel/11"),("Matthew 1","matthew/1"),("Luke 3","luke/3")],
    },
    "Solomon and Rehoboam’s household": {
        "nodes":{"Solomon":"Judah","Naamah":"Other","Rehoboam":"Judah","Maacah (descendant of Absalom)":"Other","Abijah":"Judah"},
        "edges":[("Solomon","Rehoboam","parent"),("Naamah","Rehoboam","parent"),
                 ("Rehoboam","Maacah (descendant of Absalom)","marriage"),("Rehoboam","Abijah","parent"),
                 ("Maacah (descendant of Absalom)","Abijah","parent")],
        "text":"Naamah the Ammonite is named as Rehoboam’s mother. Rehoboam married Maacah and favored her son Abijah for succession. The maternal descriptions in 2 Chronicles 11:20–22 and 13:2 use different names and lineage descriptions; do not infer details beyond the accounts.",
        "refs":[("1 Kings 14:21","1-kings/14"),("2 Chronicles 11:18–22","2-chronicles/11"),("2 Chronicles 13:2","2-chronicles/13")],
    },
    "Ahab and Jehoshaphat — marriage alliance": {
        "nodes":{"Omri (Israel)":"Israel","Ahab (Israel)":"Israel","Jezebel":"Israel","Athaliah":"Israel",
                 "Ahaziah (Israel)":"Israel","Jehoram (Israel)":"Israel","Jehoshaphat (Judah)":"Judah",
                 "Jehoram (Judah)":"Judah","Ahaziah (Judah)":"Judah"},
        "edges":[("Omri (Israel)","Ahab (Israel)","parent"),("Ahab (Israel)","Jezebel","marriage"),
                 ("Ahab (Israel)","Athaliah","parent"),("Jezebel","Athaliah","parent"),
                 ("Ahab (Israel)","Ahaziah (Israel)","parent"),("Ahab (Israel)","Jehoram (Israel)","parent"),
                 ("Jehoshaphat (Judah)","Jehoram (Judah)","parent"),("Jehoram (Judah)","Athaliah","marriage"),
                 ("Jehoram (Judah)","Ahaziah (Judah)","parent"),("Athaliah","Ahaziah (Judah)","parent")],
        "text":"Jehoshaphat’s marriage alliance with Ahab is recorded in 2 Chronicles 18:1. Witness reference works identify Athaliah as Ahab and Jezebel’s daughter and Omri’s granddaughter. Athaliah married Jehoram of Judah, not Jehoram of Israel. Their son Ahaziah of Judah is not Ahab’s son Ahaziah of Israel.",
        "refs":[("1 Kings 16:29–31","1-kings/16"),("1 Kings 22:51","1-kings/22"),("2 Kings 3:1","2-kings/3"),("2 Chronicles 18:1","2-chronicles/18"),("2 Chronicles 21:6","2-chronicles/21"),("2 Chronicles 22:1–3","2-chronicles/22")],
    },
    "Athaliah, Jehoshabeath and Joash": {
        "nodes":{"Jehoram (Judah)":"Judah","Athaliah":"Israel","Ahaziah (Judah)":"Judah",
                 "Zibiah":"Other","Jehoshabeath":"Judah","Jehoiada":"Other","Jehoash (Judah)":"Judah"},
        "edges":[("Jehoram (Judah)","Athaliah","marriage"),("Jehoram (Judah)","Ahaziah (Judah)","parent"),
                 ("Athaliah","Ahaziah (Judah)","parent"),("Jehoram (Judah)","Jehoshabeath","parent"),
                 ("Jehoshabeath","Jehoiada","marriage"),("Ahaziah (Judah)","Jehoash (Judah)","parent"),
                 ("Zibiah","Jehoash (Judah)","parent"),("Jehoshabeath","Jehoash (Judah)","protected"),
                 ("Jehoiada","Jehoash (Judah)","protected")],
        "text":"Athaliah was Joash’s grandmother, not his mother. His mother was Zibiah. Jehoshabeath (also called Jehosheba) was Jehoram’s daughter and Ahaziah’s sister or half-sister; Scripture does not identify her mother. She and her husband, the priest Jehoiada, protected their nephew, preserving David’s royal line. Joash became king at age seven.",
        "refs":[("2 Chronicles 22:10–12","2-chronicles/22"),("2 Chronicles 23","2-chronicles/23"),("2 Chronicles 24:1–3","2-chronicles/24"),("2 Kings 11","2-kings/11")],
    },
    "Josiah’s sons and the Babylonian exile": {
        "nodes":{"Josiah":"Judah","Jehoahaz (Shallum)":"Judah","Jehoiakim (Eliakim)":"Judah",
                 "Zedekiah (Mattaniah)":"Judah","Jehoiachin (Jeconiah)":"Judah"},
        "edges":[("Josiah","Jehoahaz (Shallum)","parent"),("Josiah","Jehoiakim (Eliakim)","parent"),
                 ("Josiah","Zedekiah (Mattaniah)","parent"),("Jehoiakim (Eliakim)","Jehoiachin (Jeconiah)","parent")],
        "text":"The final rulers did not form a simple father-to-son succession: Jehoahaz, Jehoiakim and Zedekiah were sons of Josiah, whereas Jehoiachin was Jehoiakim’s son. Jerusalem’s fall is dated 607 BCE in Witness chronology and 587/586 BCE in conventional historical chronology.",
        "refs":[("1 Chronicles 3:15–16","1-chronicles/3"),("2 Kings 23:31–37","2-kings/23"),("2 Kings 24:6–18","2-kings/24"),("2 Chronicles 36","2-chronicles/36"),("Jeremiah 22:11","jeremiah/22")],
    },
}
RELATION_COLORS={"parent":"#87a8d9","marriage":"#d5a953","protected":"#72c7a8"}
HOUSE_COLORS={"Judah":"#786137","Israel":"#315d81","Other":"#536071"}

def family_dot(case):
    data=FAMILIES[case]
    node_ids={name:f"n{i}" for i,name in enumerate(data["nodes"])}
    parts=['digraph { rankdir=TB; bgcolor="transparent"; graph [nodesep=0.25,ranksep=0.65];',
           'node [shape=box,style="rounded,filled",fontcolor="#ffffff",color="#b4c2cf",fontsize=11];',
           'edge [fontcolor="#aebbc8",fontsize=10];']
    for name,house in data["nodes"].items():
        parts.append(f'{node_ids[name]} [label={json.dumps(t(name),ensure_ascii=False)},fillcolor="{HOUSE_COLORS[house]}"];')
    for a,b,kind in data["edges"]:
        attributes=f'color="{RELATION_COLORS[kind]}",penwidth=1.6'
        if kind=="marriage":
            attributes+=',dir=none,style=dashed,constraint=false'
        elif kind=="protected":
            attributes+=',style=dotted,constraint=false'
        parts.append(f'{node_ids[a]} -> {node_ids[b]} [{attributes}];')
    return " ".join(parts)+" }"

def ruler_profile(kingdom, ruler):
    duration,reference,path,detail=RULERS[kingdom][ruler]
    st.markdown("**"+t(ruler)+" — "+t(kingdom)+"**")
    left,right=st.columns(2)
    with left:
        st.metric(t("Recorded reign"),t(duration))
    with right:
        st.write(t("Scripture")+": "+reference)
        st.link_button(t("Read the royal account"),"https://www.jw.org/en/library/bible/study-bible/books/"+path+"/")
    st.write(t(detail))
    names=list(RULERS[kingdom])
    index=names.index(ruler)
    st.caption(t("Recorded sequence; succession does not always mean direct descent. Reigns can overlap or use different reckoning systems."))
    if index>0:
        st.write(t("Previous listed ruler")+": "+t(names[index-1]))
    if index+1<len(names):
        st.write(t("Next listed ruler")+": "+t(names[index+1]))

def royal_relationship_study(key, *, initial=0):
    st.subheader(t("Kings, marriages and royal family relationships"))
    case=st.selectbox(t("Explore a royal family"),list(FAMILIES),index=initial,key=f"{key}_royal_family",format_func=t)
    st.graphviz_chart(family_dot(case))
    st.caption(t("Blue line: parent to child • gold dashed line: marriage • green dotted arrow: protection. Node colors distinguish northern Israel, Judah and other family members. Relations are selective; missing links are not assertions."))
    st.write(t(FAMILIES[case]["text"]))
    for reference,path in FAMILIES[case]["refs"]:
        st.link_button(t("Read")+" "+t(reference),"https://www.jw.org/en/library/bible/study-bible/books/"+path+"/")
    st.link_button(t("Athaliah — Insight on the Scriptures"),"https://www.jw.org/en/library/books/Insight-on-the-Scriptures/Athaliah/")
    st.link_button(t("Witness kings and prophets chronology"),"https://www.jw.org/en/library/bible/nwt/appendix-a/kings-of-judah/")

def royal_book_study(key, book):
    st.subheader(t("Explore the recorded reigns"))
    default=0 if book=="1 Chronicles" else 2 if book=="2 Chronicles" else 1
    kingdom=st.selectbox(t("Royal kingdom or period"),list(RULERS),index=default,
                         key=f"{key}_royal_period",format_func=t)
    ruler=st.selectbox(t("Select a ruler"),list(RULERS[kingdom]),key=f"{key}_royal_ruler_{kingdom}",format_func=t)
    ruler_profile(kingdom,ruler)
    royal_relationship_study(key,initial=0 if book=="1 Chronicles" else 2)
