"""Early Christian people, headship and the resurrection argument in 1 Corinthians."""
import json
import streamlit as st
from network_language import translate as t

BASE="https://www.jw.org/en/library/bible/study-bible/books/"
SECTIONS=["Peter’s marriage","Women in the Christian Greek Scriptures","Head coverings and mutual responsibilities","Resurrection — 1 Corinthians 15"]
BOOK_SECTIONS={
    "Matthew":0,"Mark":0,"Luke":0,"1 Peter":0,
    "John":1,"Acts":1,"Romans":1,"Philippians":1,"2 Timothy":1,
    "1 Corinthians":2,"Ephesians":2,"Colossians":2,
}

PETER_EVIDENCE={
    "Matthew 8:14–15":("matthew/8","The account identifies Peter’s mother-in-law and describes Jesus healing her. Having a mother-in-law establishes that Peter had been married."),
    "Mark 1:29–31":("mark/1","Simon and Andrew shared a household in which Simon’s mother-in-law was ill. Jesus healed her."),
    "Luke 4:38–39":("luke/4","Luke also presents the healing account in Simon’s home; Simon’s mother-in-law is identified by relationship, not by name."),
    "1 Corinthians 9:5":("1-corinthians/9","Paul refers to Cephas (Peter) and other apostles in a discussion of the right to travel with a believing wife. The NWT study note understands that Peter’s wife at times accompanied his ministry."),
}
WOMEN={
    "Mary (Jesus’ mother)":("Gospels","Faith and family","Luke 1:26–38; Acts 1:14","luke/1","Mary accepted her assignment as Jesus’ mother and is later listed among the disciples praying together."),
    "Elizabeth":("Gospels","Faith and encouragement","Luke 1:39–45","luke/1","Elizabeth encouraged Mary and expressed faith in what God had promised."),
    "Anna":("Gospels","Prophetic testimony","Luke 2:36–38","luke/2","Described as a prophetess and widow, she spoke about the child Jesus to those awaiting deliverance."),
    "Mary Magdalene":("Gospels","Ministry and resurrection testimony","Luke 8:1–3; John 20:11–18","john/20","Supported Jesus’ ministry and reported seeing the risen Jesus. She is distinct from Mary of Bethany and Jesus’ mother."),
    "Joanna":("Gospels","Material support and testimony","Luke 8:1–3; 24:10","luke/8","Named among women who supported the ministry from their resources and among the women reporting the empty tomb."),
    "Susanna":("Gospels","Material support","Luke 8:1–3","luke/8","Named among women providing for the needs of Jesus and his disciples."),
    "Martha":("Gospels","Hospitality and faith","John 11:20–27","john/11","Martha expressed faith in Jesus as the Christ and in the resurrection."),
    "Mary of Bethany":("Gospels","Learning and devotion","Luke 10:38–42; John 12:3","luke/10","Mary listened to Jesus’ teaching and was commended for choosing to learn."),
    "Samaritan woman (unnamed)":("Gospels","Testimony to others","John 4:25–30, 39","john/4","She told people in her city about Jesus; the record does not supply her name."),
    "Tabitha (Dorcas)":("Acts","Acts of compassion","Acts 9:36–42","acts/9","A disciple in Joppa noted for charitable works; Acts records Peter bringing her back to life."),
    "Lydia":("Acts","Hospitality and discipleship","Acts 16:14–15, 40","acts/16","A seller of purple goods who responded to the message and welcomed Paul’s companions into her home."),
    "Priscilla (Prisca)":("Acts and letters","Teaching and ministry","Acts 18:24–26; Romans 16:3–4","acts/18","With Aquila, Priscilla helped Apollos understand the message more accurately; Paul commended their work."),
    "Mary (mother of John Mark)":("Acts","Hospitality","Acts 12:12","acts/12","Her house served as a place where disciples gathered to pray; she is not Jesus’ mother."),
    "Philip’s four daughters (unnamed)":("Acts","Prophecy","Acts 21:8–9","acts/21","Acts identifies the evangelizer Philip’s four unmarried daughters as women who prophesied."),
    "Phoebe":("Letters","Ministry and assistance","Romans 16:1–2","romans/16","Paul commends her service and support of others. The Greek term diakonos can mean minister or servant; traditions differ on whether it designates an office. Witnesses understand her activity as Christian ministry."),
    "Tryphaena and Tryphosa":("Letters","Ministry","Romans 16:12","romans/16","Paul commends both women for their work in the Lord."),
    "Persis":("Letters","Ministry","Romans 16:12","romans/16","Paul commends her substantial work in the Lord."),
    "Euodia and Syntyche":("Letters","Service in the good news","Philippians 4:2–3","philippians/4","Paul acknowledges their shared work in spreading the good news, while encouraging unity."),
    "Lois and Eunice":("Letters","Faith and family instruction","2 Timothy 1:5; 3:14–15","2-timothy/1","Timothy’s grandmother and mother are remembered for sincere faith; he learned the sacred writings from infancy."),
}
COVERING_SOURCE="https://www.jw.org/en/library/books/gods-love/christian-woman-head-covering/"
HEBREW_1COR11="https://www.jw.org/he/%D7%A1%D7%A4%D7%A8%D7%99%D7%99%D7%94/%D7%94%D7%AA%D7%A0%D7%9A-%D7%95%D7%9B%D7%AA%D7%91%D7%99-%D7%94%D7%A7%D7%95%D7%93%D7%A9-%D7%94%D7%99%D7%95%D7%95%D7%A0%D7%99%D7%99%D7%9D/nwt/%D7%A1%D7%A4%D7%A8%D7%99%D7%9D/%D7%A7%D7%95%D7%A8%D7%99%D7%A0%D7%AA%D7%99%D7%9D-%D7%90%D7%B3%E2%80%8F/11/"
COVERING_CASES={
    "Private prayer":(False,"Prayer in private does not take over a teaching or representative prayer responsibility in the family or congregation."),
    "Conducting a Bible study with her husband present":(True,"In the Witness family application, she covers her head when performing this duty in her husband’s presence, even if he is not baptized."),
    "Praying or teaching with her baptized minor son present":(True,"The reason is his status as a baptized male member of the congregation, not that he is the head of the family."),
    "Conducting a prearranged study with a baptized male present":(True,"This represents a responsibility ordinarily assigned to baptized males. A baptized brother would ordinarily offer the prayer."),
    "Prearranged study with an unbaptized male publisher who is not her husband":(False,"The cited Witness guidance explicitly distinguishes this case from a study with a baptized male or her husband."),
    "Conducting a field-service meeting when no qualified baptized male is available":(True,"This is an example of caring for a congregation responsibility normally performed by a qualified baptized male."),
    "Commenting at a congregation meeting":(False,"Participating by giving comments is not the same as conducting the meeting."),
    "Door-to-door ministry accompanied by her husband or a baptized brother":(False,"Ordinary participation in the ministry does not by itself require a covering."),
    "Teaching or praying with unbaptized children without her husband present":(False,"A mother is authorized to teach her children; the cited family guidance does not require a covering in this setting."),
}
GLOSSARY=[
    ("Head","ראש","κεφαλή","1 Corinthians 11:3"),
    ("Uncovered head","גילוי ראש","ἀκατακαλύπτῳ","1 Corinthians 11:5"),
    ("Cover the head","כיסוי ראש","κατακαλυπτέσθω","1 Corinthians 11:6"),
    ("Authority","סמכות","ἐξουσία","1 Corinthians 11:10"),
]
MEN=[
    ("1 Corinthians 11:3–4, 11–12","1-corinthians/11","Christ is the man’s head; Paul discusses the man’s own conduct when praying or prophesying and the mutual dependence of man and woman in the Lord."),
    ("1 Peter 3:7","1-peter/3","Husbands must understand and honor wives as fellow heirs of life; Peter connects the manner of treatment with their prayers."),
    ("Ephesians 5:25, 28–29, 33","ephesians/5","Husbands are to love and care for their wives as Christ loved the congregation and as they care for themselves."),
    ("Colossians 3:19","colossians/3","Husbands are instructed to love their wives and not treat them harshly."),
    ("1 Timothy 5:1–2","1-timothy/5","Men are to treat older women as mothers and younger women as sisters with purity and respect."),
]
WITNESSES={
    "Cephas (Peter)":("1 Corinthians 15:5","Paul reports an appearance to Peter."),
    "The Twelve":("1 Corinthians 15:5","Paul uses the collective designation of the apostles."),
    "More than 500 brothers":("1 Corinthians 15:6","Paul reports a group appearance and says many were still alive at the time he wrote. This is Paul’s testimony, not 500 surviving independent accounts."),
    "James":("1 Corinthians 15:7","The text names James separately; the verse does not explicitly identify which James."),
    "All the apostles":("1 Corinthians 15:7","Paul next reports an appearance to the apostles as a group."),
    "Paul":("1 Corinthians 15:8–11","Paul includes his own reported experience and recalls his earlier persecution of the congregation."),
}
LOGIC=[
    ("Some deny resurrection of the dead","1 Corinthians 15:12","The claim Paul addresses is a denial of resurrection in general, not a statement that every such person denied that Jesus existed."),
    ("Then Christ was not raised","1 Corinthians 15:13, 16","Paul reasons that denying resurrection of the dead necessarily undermines affirmation of Christ’s resurrection."),
    ("Preaching and faith would be empty","1 Corinthians 15:14–15","If Christ had not been raised, the proclaimed testimony that God raised him would be false."),
    ("Sins and lost hope","1 Corinthians 15:17–19","Paul argues that faith would be futile, the dead in Christ would have perished, and hope confined to this life would be pitiable."),
]

def dot_graph(labels, edges):
    # Labels are escaped and translated; the graph shows logical or explicitly named relationships only.
    parts=['digraph { rankdir=TB; bgcolor="transparent"; graph [ranksep=0.48];',
           'node [shape=box,style="rounded,filled",fillcolor="#253c53",fontcolor="#ffffff",color="#a4bad0",fontsize=13];',
           'edge [color="#caa968",fontcolor="#9daec0",fontsize=10];']
    for name,label in labels.items():
        parts.append(f'{name} [label={json.dumps(label,ensure_ascii=False)}];')
    for a,b,label in edges:
        parts.append(f'{a} -> {b} [label={json.dumps(label,ensure_ascii=False)}];')
    return " ".join(parts)+" }"

def peter_panel(key):
    st.markdown("#### "+t("Simon Peter, also called Cephas"))
    st.graphviz_chart(dot_graph(
        {"p":t("Simon Peter (Cephas)"),"w":t("Wife (name not given)"),"m":t("Mother-in-law (name not given)"),"a":t("Andrew")},
        [("a","p",t("Brother")),("p","w",t("Marriage")),("m","w",t("Mother"))]))
    passage=st.selectbox(t("Explore the marriage evidence"),list(PETER_EVIDENCE),key=f"{key}_peter_passage",format_func=t)
    path,detail=PETER_EVIDENCE[passage]
    st.write(t(detail))
    st.link_button(t("Read the passage"),BASE+path+"/")
    st.caption(t("The passages establish Peter’s marriage, but do not give his wife’s name or establish whether he had children. They do not establish the marriage history of every apostle."))
    st.link_button(t("Peter — Insight on the Scriptures"),"https://www.jw.org/en/library/books/Insight-on-the-Scriptures/Peter/")

def women_panel(key):
    st.markdown("#### "+t("Women and their documented contributions"))
    group=st.selectbox(t("Scripture collection"),["All","Gospels","Acts","Acts and letters","Letters"],
                       key=f"{key}_women_group",format_func=t)
    options=[name for name,record in WOMEN.items() if group=="All" or record[0]==group]
    woman_key=f"{key}_woman"
    if woman_key in st.session_state and st.session_state[woman_key] not in options:
        st.session_state[woman_key]=options[0]
    selected=st.selectbox(t("Explore a woman or named group"),options,key=woman_key,format_func=t)
    _,role,reference,path,detail=WOMEN[selected]
    st.markdown("**"+t(selected)+" — "+t(role)+"**")
    st.caption(reference)
    st.write(t(detail))
    st.link_button(t("Read a related passage"),BASE+path+"/")
    st.caption(t("These are selected named and unnamed women recorded in the Christian Greek Scriptures. The descriptions summarize their activities, not speculative titles or a comprehensive list."))
    st.link_button(t("Faithful Christian women — Witness research"),"https://www.jw.org/en/library/magazines/w20031101/Faithful-Christian-Women-Precious-Worshipers-of-God/")

def headship_panel(key):
    st.markdown("#### "+t("1 Corinthians 11:3–16 — headship and head covering"))
    st.graphviz_chart(dot_graph(
        {"g":t("Jehovah (God)")+"\nיהוה","c":t("Christ")+"\nהמשיח",
         "m":t("Man / husband")+"\nגבר / בעל","w":t("Woman / wife")+"\nאישה / רעיה"},
        [("g","c",t("Head of")),("c","m",t("Head of")),("m","w",t("Headship in context"))]))
    st.caption(t("Witness reading of 1 Corinthians 11:3: the husband is the wife’s head in marriage and appointed men have defined responsibilities in the congregation. This does not give every man blanket authority over every woman. Hebrew labels are study glosses; the letter was transmitted in Greek."))
    st.link_button(t("Read 1 Corinthians 11 in English"),BASE+"1-corinthians/11/")
    st.link_button(t("Read 1 Corinthians 11 in Hebrew"),HEBREW_1COR11)
    st.link_button(t("Greek interlinear"),"https://wol.jw.org/en/wol/b/r1/lp-e/int/46/11")
    with st.expander(t("English, Hebrew and Greek study terms")):
        for en,he,gr,ref in GLOSSARY:
            st.write(f"**{t(en)}** · {he} · {gr} ({ref})")
        st.caption(t("Hebrew is a modern study gloss, not an assertion that Paul wrote this passage in Hebrew. Greek forms are from the passage."))
    st.markdown("#### "+t("When is a head covering called for?"))
    st.caption(t("Scenarios summarize Jehovah’s Witness published practical guidance. They are not a universal rule for all Christian traditions, nor a requirement to wear a covering at all times."))
    case=st.selectbox(t("Choose a worship situation"),list(COVERING_CASES),key=f"{key}_covering_case",format_func=t)
    needed,detail=COVERING_CASES[case]
    st.info(t("Head covering called for in this situation") if needed else t("Head covering not required in this situation"))
    st.write(t(detail))
    st.link_button(t("Head Coverings — When and Why?"),COVERING_SOURCE)
    st.markdown("#### "+t("Men’s responsibilities — honor, love and accountability"))
    selected=st.selectbox(t("Read the counterpart counsel"),list(range(len(MEN))),key=f"{key}_men_counsel",
                          format_func=lambda index: t(MEN[index][0]))
    reference,path,detail=MEN[selected]
    st.write(f"**{reference}**")
    st.write(t(detail))
    st.link_button(t("Read the counsel"),BASE+path+"/")
    st.caption(t("Respecting a religious headship arrangement does not excuse coercion, abuse, harshness or disrespect. Spiritual worth is not determined by gender."))
    st.link_button(t("Wise Guidance for Married Couples"),"https://wol.jw.org/en/wol/d/r1/lp-e/2005164")

def resurrection_panel(key):
    st.markdown("#### "+t("What does denying resurrection imply? — 1 Corinthians 15:5–19"))
    st.caption(t("Paul first states his received message about Christ’s death, burial and resurrection (verses 1–4), then reports appearances and develops a conditional argument."))
    witness=st.selectbox(t("Explore a reported witness"),list(WITNESSES),key=f"{key}_resurrection_witness",format_func=t)
    reference,detail=WITNESSES[witness]
    st.write(f"**{t(witness)} — {reference}**")
    st.write(t(detail))
    st.caption(t("John 20:11–18 and Matthew 28:1–10 also describe women reporting the risen Jesus. Paul’s list is not presented as the complete Gospel record."))
    st.graphviz_chart(dot_graph({f"n{i}":t(step[0])+"\n"+step[1] for i,step in enumerate(LOGIC)},
                              [(f"n{i}",f"n{i+1}",t("If so")) for i in range(len(LOGIC)-1)]))
    selected=st.selectbox(t("Follow Paul’s reasoning"),list(range(len(LOGIC))),key=f"{key}_resurrection_step",
                          format_func=lambda i: t(LOGIC[i][0]))
    label,ref,detail=LOGIC[selected]
    st.markdown(f"**{t(label)} — {ref}**")
    st.write(t(detail))
    st.success(t("Paul rejects the premise in verse 20, affirming that Christ was raised. The rest of the chapter explains the consequences of that resurrection for Christian hope."))
    st.caption(t("This is an analysis of Paul’s argument and the biblical testimony, not a claim of independent historical verification of every reported appearance."))
    st.link_button(t("Read 1 Corinthians 15"),BASE+"1-corinthians/15/")
    st.link_button(t("Read John 20"),BASE+"john/20/")

def christian_study(key, *, initial=0):
    st.subheader(t("Early Christian life and faith — interactive study"))
    section=st.selectbox(t("Explore Christian life and faith"),SECTIONS,key=f"{key}_christian_section",index=initial,format_func=t)
    [peter_panel,women_panel,headship_panel,resurrection_panel][SECTIONS.index(section)](key)
