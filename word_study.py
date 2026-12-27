"""Interactive English/Japanese study of the Word, Michael and the last Adam."""
import json
import streamlit as st

BOOKS = {
    "Genesis": (1, "創世記"), "Exodus": (2, "出エジプト記"), "Job": (18, "ヨブ記"),
    "Proverbs": (20, "格言"), "Daniel": (27, "ダニエル"), "Matthew": (40, "マタイ"),
    "Mark": (41, "マルコ"), "Luke": (42, "ルカ"), "John": (43, "ヨハネ"),
    "Acts": (44, "使徒"), "Romans": (45, "ローマ"), "1 Corinthians": (46, "コリント第一"),
    "Colossians": (51, "コロサイ"), "Philippians": (50, "フィリピ"),
    "1 Thessalonians": (52, "テサロニケ第一"), "2 Thessalonians": (53, "テサロニケ第二"),
    "1 Timothy": (54, "テモテ第一"), "Hebrews": (58, "ヘブライ"),
    "1 Peter": (60, "ペテロ第一"), "Jude": (65, "ユダ"), "Revelation": (66, "啓示"),
}
SECTIONS = [
    ("The Word and creation", "言葉と創造"),
    ("God’s form, image and human life", "神の姿・神に似た者・人間としての命"),
    ("Michael and the heavenly angels", "ミカエルと天のみ使いたち"),
    ("Rebellion, Sabbath and the last Adam", "反逆・安息日・最後のアダム"),
    ("Resurrection and delegated authority", "復活と委ねられた権威"),
]
# Each record: section, bilingual title, passage triples, direct textual summary, contextual interpretation.
RECORDS = {
    "word": (0, ("The Word with God", "神と共にいた言葉"), [("John",1,"1–3, 14–18"),("John",17,"5")],
        ("John distinguishes the Word and God, describes creation through the Word, and identifies the Word with Jesus in the prologue. Jesus speaks of glory he had with the Father before the world existed.",
         "ヨハネは言葉と神を区別し，言葉を通して全てのものが存在するようになったことを述べ，序文で言葉をイエスと結び付けています。イエスは世界が存在する前に父と共に持っていた栄光について語ります。"),
        ("Jehovah’s Witnesses understand the Word as Jehovah’s prehuman Son and spokesman, not Almighty God himself. Other Christian traditions read John 1:1 differently.",
         "エホバの証人は，言葉を人間になる前の神の子であり，エホバの代弁者と理解しています。全能の神ご自身ではありません。ほかのキリスト教の伝統ではヨハネ1:1の解釈が異なります。")),
    "firstborn": (0, ("Firstborn and only-begotten Son", "初子であり独り子"), [("Colossians",1,"15–17"),("Revelation",3,"14"),("John",1,"14, 18")],
        ("Colossians calls Christ God’s image and the firstborn of creation, and describes things coming into existence through him. Revelation applies a title concerning the beginning of God’s creation.",
         "コロサイはキリストを神に似た方，創造された全てのものの中の初子と呼び，キリストを通して物事が存在するようになったと述べます。啓示には神の創造の始まりに関する称号があります。"),
        ("Witness teaching identifies Jesus as Jehovah’s unique direct creation and the agent through whom the rest of creation came into existence. The meaning of these titles is disputed among Christians.",
         "エホバの証人は，イエスをエホバが直接創造した唯一の方であり，ほかの全ての創造に用いられた方と理解しています。これらの称号にはキリスト教内で異なる解釈があります。")),
    "wisdom": (0, ("Personified wisdom", "人のように描かれた知恵"), [("Proverbs",8,"22–31")],
        ("The literary speaker is wisdom, portrayed as present during creation and beside God.",
         "ここでは知恵が語り手となり，創造の際に神のそばにいたかのように描かれています。"),
        ("Witnesses apply the personification to Christ’s prehuman role. The passage does not explicitly name Jesus or Michael.",
         "エホバの証人はこの擬人化を，人間になる前のキリストの役割に当てはめます。本文はイエスやミカエルの名を明示していません。")),
    "angels": (0, ("Sons of God at earth’s founding", "地球の土台が据えられた時の神の子たち"), [("Job",38,"4–7"),("Job",1,"6")],
        ("The poetic account portrays the sons of God rejoicing when the earth’s foundations were laid.",
         "詩的な記述では，地球の土台が据えられた時に神の子たちが喜んだと描かれています。"),
        ("Witnesses understand these sons as angels already in existence. Job does not date their origin or identify every angel.",
         "エホバの証人は彼らをすでに存在していたみ使いたちと理解しています。ヨブ記はその創造の時期や各み使いの名を示しません。")),
    "form": (1, ("God’s form and humility", "神の姿と謙遜"), [("Philippians",2,"5–11"),("John",4,"24")],
        ("Paul contrasts Christ’s prior form of God (morphē) with his taking a slave’s form and becoming obedient to death. John describes God as spirit.",
         "パウロは，キリストが以前は神の姿（モルフェー）で存在していたことと，奴隷の姿を取り死に至るまで従順だったことを対比します。ヨハネは神が霊であると述べます。"),
        ("The NWT study note understands God’s form here as spirit nature, not equality with Jehovah. Translations differ on the Greek harpagmos and what equality means in Philippians 2:6.",
         "新世界訳の注釈では，神の姿は霊としての存在を指し，エホバと同等であることを意味しないと理解しています。フィリピ2:6のハルパグモスや同等性については翻訳・解釈が異なります。")),
    "image": (1, ("God’s image and human life", "神に似た者としての人間"), [("Genesis",1,"26–27"),("Colossians",1,"15")],
        ("Genesis describes humanity as made in God’s image. Colossians also calls Christ the image of the invisible God.",
         "創世記では人間が神に似た者として造られたと述べます。コロサイはキリストも目に見えない神に似た方と呼びます。"),
        ("In Witness teaching, image refers to reflecting divine qualities, not a physical likeness or a term restricted to human bodies. Distinguish image (eikōn in Colossians) from form (morphē in Philippians).",
         "エホバの証人の理解では，神に似た者とは神の特質を反映することを指し，体の形や人間だけに限られる表現ではありません。コロサイの像（エイコーン）とフィリピの姿（モルフェー）を区別します。")),
    "flesh": (1, ("The Word became flesh", "言葉は人間となった"), [("John",1,"14–18"),("Luke",1,"30–35"),("Hebrews",2,"14–17")],
        ("John describes the Word becoming flesh; Luke reports Jesus’ miraculous conception and Hebrews emphasizes sharing human flesh and blood.",
         "ヨハネは言葉が人間となったことを，ルカはイエスの奇跡的な受胎を，ヘブライはイエスが人間と同じ血と肉を持ったことを述べます。"),
        ("Witnesses understand that Jehovah transferred the Son’s life to Mary’s womb, making him fully human, not a spirit merely appearing human. That human life made the corresponding ransom possible.",
         "エホバの証人は，エホバがみ子の命をマリアの胎内に移し，単に人間の姿をした霊ではなく真の人間となったと理解しています。それにより対応する贖いが可能になりました。")),
    "name": (2, ("The angel bearing Jehovah’s name", "エホバの名を帯びたみ使い"), [("Exodus",23,"20–23")],
        ("God promises to send a messenger ahead of Israel and tells Israel to heed him because God’s name is in him.",
         "神はイスラエルの先にみ使いを送り，そのみ使いに神の名があるので従うように命じます。"),
        ("Witness publications identify the prehuman Word as a possible identity of this angel. The text does not name the messenger; bearing God’s name indicates representation, not identity with Jehovah.",
         "エホバの証人の出版物では，このみ使いが人間になる前の言葉だった可能性を示しています。本文は名を明示しません。神の名を帯びることは神の代理を意味し，エホバご自身であることではありません。")),
    "prince": (2, ("Michael in Daniel", "ダニエル書のミカエル"), [("Daniel",10,"13, 21"),("Daniel",12,"1")],
        ("Michael helps an angel, protects Daniel’s people, and stands up during unprecedented distress. Daniel 10 calls him one of the foremost princes.",
         "ミカエルはみ使いを助け，ダニエルの民を守り，かつてない苦難の時に立ち上がります。10章では主立った君の一人と呼ばれます。"),
        ("Witnesses link this future intervention with Christ’s kingly action. The identification rests on comparing passages, not an explicit renaming in Daniel.",
         "エホバの証人はこの将来の行動を王であるキリストの行動と結び付けます。この同定は聖句の比較によるもので，ダニエル書に改名の記述はありません。")),
    "voice": (2, ("Archangel and archangel’s voice", "み使いの頭とその声"), [("Jude",1,"9"),("1 Thessalonians",4,"16")],
        ("Jude identifies Michael as the archangel; Paul describes the descending Lord Jesus with an archangel’s voice.",
         "ユダはミカエルをみ使いの頭と呼び，パウロは主イエスがみ使いの頭の声と共に下降すると述べます。"),
        ("Witnesses infer that both refer to Jesus in his heavenly role. The shared terminology supports the comparison but does not itself explicitly say that they are one person.",
         "エホバの証人は両方が天での役割を持つイエスを指すと考えます。共通の用語は比較の根拠になりますが，同一人物であると本文が直接述べるわけではありません。")),
    "armies": (2, ("Command of the angels", "み使いたちの指揮"), [("Revelation",12,"7–9"),("2 Thessalonians",1,"7–8"),("Matthew",16,"27"),("Revelation",19,"11–16")],
        ("Revelation names Michael with his angels; other passages describe Jesus with angels and heavenly authority. Revelation 19 gives Christ the title Word of God.",
         "啓示はミカエルとそのみ使いたちについて述べ，ほかの箇所はみ使いたちと共にいるイエスとその天での権威を描きます。啓示19章はキリストを神の言葉と呼びます。"),
        ("These parallels underpin the Witness identification of Michael as Jesus before and after his earthly life. This is a cross-reference synthesis; many other Christians distinguish them.",
         "これらの共通点は，ミカエルを地上での生涯の前後のイエスとするエホバの証人の理解の根拠です。これは聖句の比較による結論で，ほかの多くのキリスト教徒は両者を区別します。")),
    "rebellion": (3, ("Rebellion from the spirit realm", "霊の領域から始まった反逆"), [("Genesis",3,"1–7, 15"),("Revelation",12,"9"),("John",8,"44")],
        ("Genesis describes the serpent’s deception; Revelation identifies the original serpent as Satan. Jesus describes the Devil as a liar and murderer.",
         "創世記は蛇による欺きを描き，啓示は最初の蛇がサタンであると述べます。イエスは悪魔をうそつきで殺人者と呼びます。"),
        ("Witnesses understand Satan as a spirit creature who rebelled and induced human disobedience. This is the starting point for comparing his rebellion with the Son’s faithful obedience.",
         "エホバの証人はサタンを反逆して人間を不従順に誘った霊者と理解します。これはサタンの反逆とみ子の忠実な従順を比較する出発点です。")),
    "sabbath": (3, ("Seventh day and Lord of the Sabbath", "第7日と安息日の主"), [("Genesis",2,"2–3"),("Hebrews",4,"3–11"),("Matthew",12,"8"),("John",5,"17")],
        ("God sanctifies the seventh creative day; Hebrews speaks of entering God’s rest. Jesus declares authority over the Sabbath and speaks of the Father continuing to work.",
         "神は第7日を神聖なものとし，ヘブライは神の休みに入ることを述べます。イエスは安息日の主であることを示し，父が働き続けていると述べます。"),
        ("Witness teaching regards the seventh creative day as still ongoing and God’s earthly purpose as fulfilled by the end of Christ’s Thousand Year Reign. The weekly Sabbath and creative rest are distinct but related in this interpretation.",
         "エホバの証人は創造の第7日が続いており，キリストの千年統治の終わりに地球に関する神の目的が実現すると理解しています。週ごとの安息日と創造の休みは区別されますが，この解釈では関連しています。")),
    "last_adam": (3, ("The first Adam and the last Adam", "最初のアダムと最後のアダム"), [("Romans",5,"12, 18–19"),("1 Corinthians",15,"21–22, 45–49"),("1 Timothy",2,"5–6")],
        ("Paul contrasts Adam’s disobedience and death with Christ’s obedience and life, calling Christ the last Adam and a life-giving spirit. First Timothy describes a corresponding ransom.",
         "パウロはアダムの不従順と死を，キリストの従順と命と対比し，キリストを最後のアダム，命を与える霊と呼びます。テモテ第一は対応する贖いを述べています。"),
        ("The prehuman Son became a perfect human to give the human life Adam lost for his descendants. He did not replace Adam by sacrificing a spirit life; he was raised as a life-giving spirit afterward.",
         "人間になる前のみ子は完全な人間となり，アダムが子孫のために失った完全な人間の命を与えました。霊者の命を犠牲にしたのではなく，その後，命を与える霊として復活しました。")),
    "immortal": (4, ("First permanent heavenly resurrection", "永遠の天の命への最初の復活"), [("1 Peter",3,"18"),("1 Corinthians",15,"20–23, 45"),("Romans",6,"9"),("Colossians",1,"18")],
        ("Peter contrasts Christ’s death in the flesh with being made alive in the spirit. Paul calls Christ the firstfruits of the dead and says he will not die again.",
         "ペテロはキリストが肉体において死に，霊において生かされたことを対比します。パウロはキリストを死んだ人たちの初穂と呼び，再び死ぬことはないと述べます。"),
        ("Witnesses understand Jesus as the first to receive everlasting heavenly spirit life by resurrection. Earlier biblical restorations to mortal life were temporary. The statement about the invisible realm first experiencing permanent resurrection describes this interpretation, not an independently observable event.",
         "エホバの証人はイエスが復活により天での永遠の霊の命を受けた最初の方と理解しています。以前の地上での復活は死ぬ可能性のある命への復帰でした。目に見えない領域で最初の永続的復活という表現はこの解釈を述べたものです。")),
    "authority": (4, ("Jehovah resurrects and exalts the Son", "エホバがみ子を復活させ高める"), [("Acts",2,"32–36"),("Philippians",2,"9–11"),("1 Peter",3,"22")],
        ("Acts says God raised Jesus; Philippians says God exalted him; Peter describes angels and authorities being subjected to him.",
         "使徒の活動は神がイエスを復活させたと述べ，フィリピは神がイエスを高めたと述べます。ペテロはみ使いたちや権威がイエスに従うと述べます。"),
        ("Witnesses understand Christ’s heavenly authority as granted by Jehovah, not independent equality with the Father.",
         "エホバの証人はキリストの天での権威をエホバから授けられたものと理解し，父と独立して同等であることとは区別します。")),
    "return": (4, ("The Son returns Kingdom authority", "み子が王国を父に渡す"), [("1 Corinthians",15,"24–28"),("John",14,"28")],
        ("Paul describes the Son handing over the Kingdom to God the Father and being subject to him; Jesus describes his Father as greater than he is.",
         "パウロはみ子が王国を父である神に渡し，神に服することを述べます。イエスは父が自分より偉大であると述べます。"),
        ("In Witness understanding, the Son’s faithful service, including the restoration of humanity, honors Jehovah’s supremacy. This complements the Sabbath-rest interpretation.",
         "エホバの証人の理解では，人類の回復を含むみ子の忠実な奉仕はエホバの至上性に栄光を帰します。これは神の休みに関する理解とも結び付きます。")),
}
# Meaningful cross-links to book study, not a second copy of the data.
BOOK_SECTIONS = {"Genesis":3,"Exodus":2,"Job":0,"Proverbs":0,"Daniel":2,"Matthew":3,"John":0,
                 "Philippians":1,"Colossians":0,"1 Thessalonians":2,"2 Thessalonians":2,
                 "1 Timothy":3,"Hebrews":3,"Jude":2,"1 Peter":4,"1 Corinthians":3,"Romans":3,
                 "Acts":4,"Revelation":2}

# Graph nodes are evidence records or conceptual labels; dashed edges denote an interpretive synthesis.
EXTRA = {
    "father":("Jehovah — Creator", "エホバ・創造者"),
    "creation":("Other creation", "ほかの創造物"),
    "earth":("Earth founded", "地球の土台"),
    "same":("JW interpretation: Jesus / Michael", "エホバの証人の理解：イエス／ミカエル"),
    "purpose":("God’s purpose fulfilled", "神の目的の実現"),
    "humanity":("Humanity restored", "人類の回復"),
}
GRAPHS = [
    ([("father","firstborn",1),("firstborn","word",0),("word","creation",0),
      ("wisdom","word",1),("creation","earth",0),("angels","earth",0)]),
    ([("father","form",1),("form","flesh",0),("father","image",0),("image","flesh",1)]),
    ([("name","same",1),("prince","same",1),("voice","same",1),("armies","same",1)]),
    ([("rebellion","last_adam",1),("sabbath","last_adam",1),("last_adam","immortal",0),
      ("last_adam","humanity",1),("sabbath","purpose",1),("humanity","purpose",1)]),
    ([("father","authority",0),("father","immortal",0),("immortal","authority",0),("authority","return",0),("return","purpose",1)]),
]
SOURCES = [
    ("The Word — John 1:1","言葉・ヨハネ1:1",
     "https://www.jw.org/en/bible-teachings/bible-verses/john-1-1/","https://wol.jw.org/ja/wol/d/r7/lp-j/502300113"),
    ("God’s Son","神の子",
     "https://www.jw.org/en/bible-teachings/questions/jesus-son-of-god/","https://wol.jw.org/ja/wol/b/r7/lp-j/nwt/43/1"),
    ("Philippians 2 study notes","フィリピ2章",
     "https://www.jw.org/en/library/bible/study-bible/books/philippians/2/","https://wol.jw.org/ja/wol/b/r7/lp-j/nwt/50/2"),
    ("Who is the archangel Michael?","み使いの頭ミカエルとは？",
     "https://www.jw.org/en/bible-teachings/questions/archangel-michael","https://wol.jw.org/ja/wol/d/r7/lp-j/102002085"),
    ("God’s rest","神の休み（英語記事／日本語聖句）",
     "https://wol.jw.org/en/wol/d/r1/lp-e/2011525","https://wol.jw.org/ja/wol/b/r7/lp-j/nwt/58/4"),
    ("Ransom and the last Adam","贖いと最後のアダム",
     "https://www.jw.org/en/library/books/bible-teach/the-ransom-jesus-sacrifice","https://wol.jw.org/ja/wol/b/r7/lp-j/nwt/46/15"),
    ("Jesus’ resurrection","イエスの復活",
     "https://www.jw.org/en/library/books/bible-study/there-will-be-a-resurrection/","https://wol.jw.org/ja/wol/b/r7/lp-j/nwt/60/3"),
]

def ref_text(passage, lang):
    book, chapter, verses = passage
    return f"{BOOKS[book][1] if lang else book} {chapter}:{verses}"

def bible_url(passage, lang):
    book, chapter, _ = passage
    return ("https://wol.jw.org/ja/wol/b/r7/lp-j/nwt/" if lang else
            "https://wol.jw.org/en/wol/b/r1/lp-e/nwtsty/") + f"{BOOKS[book][0]}/{chapter}"

def graph(section, selected, lang):
    edges=GRAPHS[section]
    ids=dict.fromkeys(x for a,b,_ in edges for x in (a,b))
    lines=['digraph { rankdir=TB; bgcolor="transparent"; graph [pad="0.2", nodesep="0.25", ranksep="0.5"];',
           'node [shape=box,style="rounded,filled",fontname="sans-serif",color="#6f8a9b",fillcolor="#eaf2f8",fontcolor="#172f45",margin="0.12"];',
           'edge [arrowsize=0.7,color="#66869b"];']
    for id in ids:
        label=RECORDS[id][1][lang] if id in RECORDS else EXTRA[id][lang]
        if id in RECORDS:
            label+="\n"+ref_text(RECORDS[id][2][0],lang)
        lines.append(f'{id} [label={json.dumps(label,ensure_ascii=False)},fillcolor="{ "#ffe1a0" if id==selected else "#eaf2f8"}"];')
    for a,b,dashed in edges:
        lines.append(f'{a} -> {b} [style={"dashed" if dashed else "solid"}];')
    return "\n".join(lines)+"\n}"

def word_study(key, *, initial=0):
    global_locale=st.query_params.get("lang",st.session_state.get("ns_network_language","en"))
    preferred=1 if global_locale=="ja" else 0
    language=st.radio("学習言語 / Study language",["English","日本語"],index=preferred,
                      horizontal=True,key=f"{key}_word_language_{preferred}")
    lang=int(language=="日本語")
    def loc(en,ja): return ja if lang else en
    st.subheader(loc("The Word, Michael and the last Adam","言葉，ミカエル，最後のアダム"))
    st.caption(loc("Scripture comparisons from the perspective of Jehovah’s Witnesses. Direct textual statements and interpretive synthesis are presented separately.",
                   "エホバの証人の観点から聖句を比較します。本文の記述と解釈による結び付けを区別します。"))
    section=st.selectbox(loc("Study topic","学習テーマ"),list(range(len(SECTIONS))),index=initial,
                         format_func=lambda i:SECTIONS[i][lang],key=f"{key}_word_section")
    options=[id for id,row in RECORDS.items() if row[0]==section]
    record_key=f"{key}_word_record"
    if record_key in st.session_state and st.session_state[record_key] not in options:
        st.session_state[record_key]=options[0]
    selected=st.selectbox(loc("Explore a scripture connection","聖句の関連を調べる"),options,
                          format_func=lambda id:RECORDS[id][1][lang],key=record_key)
    st.graphviz_chart(graph(section,selected,lang))
    st.caption(loc("Gold: selected connection. Dashed arrows: interpretive relationships. The diagram is conceptual, not a dated timeline.",
                   "金色は選択中の項目，破線の矢印は解釈による関連です。図は概念図であり年代順ではありません。"))
    _, title, passages, direct, interpretation=RECORDS[selected]
    st.markdown("**"+title[lang]+"**")
    st.markdown("**"+loc("What the passages say","聖句の記述")+"**")
    st.write(direct[lang])
    st.markdown("**"+loc("Witness interpretation and context","エホバの証人の理解と文脈")+"**")
    st.write(interpretation[lang])
    for passage in passages:
        st.link_button(ref_text(passage,lang),bible_url(passage,lang))
    if section==3:
        st.info(loc("Study synthesis: a spirit rebel instigated human rebellion; the obedient prehuman Son became a perfect human to provide the ransom and was raised as an immortal spirit. Compare that restoration with the Lord of the Sabbath and the seventh day. Scripture does not explicitly say that the Son had to have been a spirit because Satan was a spirit.",
                    "学習のまとめ：反逆した霊者が人間の反逆を引き起こしました。従順なみ子は完全な人間となって贖いを備え，不滅の霊者として復活しました。この回復を安息日の主と創造の第7日と比較します。サタンが霊者だったためにみ子も霊者でなければならなかった，と聖書が直接述べているわけではありません。"))
    with st.expander(loc("Official study sources","公式の学習資料")):
        for en,ja,en_url,ja_url in SOURCES:
            st.link_button(loc(en,ja),ja_url if lang else en_url)
        st.caption(loc("Japanese links may point to Bible chapters where an equivalent explanatory article has not been verified.",
                       "対応する解説記事が確認できない場合，日本語リンクは聖書の章を開きます。"))
