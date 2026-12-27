"""Revelation 22: message origin, messenger, speaker changes, and title context."""
import json
import pandas as pd
import streamlit as st

ALPHA_SOURCE="https://www.jw.org/en/bible-teachings/questions/alpha-omega/"
ALPHA_JA="https://wol.jw.org/ja/wol/d/r7/lp-j/502018123"
CLIMAX_SOURCE="https://www.jw.org/en/library/books/Revelation-Its-Grand-Climax-At-Hand/Revelation-and-You/"
INSIGHT_SOURCE="https://www.jw.org/en/library/books/Insight-on-the-Scriptures/Alpha-and-Omega/"
INTERLINEAR="https://wol.jw.org/en/wol/b/r1/lp-e/int/66/22"
BOOKS={"Revelation":(66,"啓示"),"Isaiah":(23,"イザヤ"),"Psalms":(19,"詩編"),"Acts":(44,"使徒"),
       "John":(43,"ヨハネ"),"Romans":(45,"ローマ"),"1 Corinthians":(46,"コリント第一"),
       "Colossians":(51,"コロサイ"),"1 Peter":(60,"ペテロ第一"),"Hebrews":(58,"ヘブライ"),
       "Habakkuk":(35,"ハバクク")}

ROLE={
    "god":("Jehovah","エホバ"),
    "jesus":("Jesus Christ","イエス・キリスト"),
    "angel":("Angel / messenger","み使い・使者"),
    "john":("John / recorder","ヨハネ・記録者"),
    "audience":("Congregations / hearers","会衆・聞く人たち"),
    "spirit":("Spirit and bride","聖なる力と花嫁"),
}
STATUS={
    "explicit":("Explicit or immediately identified","本文または直前直後で特定"),
    "context":("Contextual identification","文脈から特定"),
    "witness":("Jehovah’s Witness interpretation","エホバの証人の解釈"),
}
# The list covers chapter 22 in order; verse 20 includes two different turns.
# (Verse range, role(s), evidence, text clue, reading)
SPEAKERS=[
    ("1–5",("john","angel"),"context",
     ("John describes what his guide shows him: life-giving water, trees, healing and the throne of God and the Lamb.","ヨハネは案内役が示す命の水，木々，癒やし，神と子羊の王座を描写します。"),
     ("John is narrating a vision, not quoting a first-person divine title. The guide is identified by the surrounding chapter (21:9–10; 22:8).","ヨハネは幻を記録しており，神が一人称で称号を名乗る言葉ではありません。案内役は21:9–10と22:8の文脈から分かります。")),
    ("6",("angel",),"context",
     ("The guide tells John that Jehovah sent his angel to reveal forthcoming events.","案内役が，エホバが今後の出来事を示すためにみ使いを遣わしたとヨハネに伝えます。"),
     ("Read verse 8–9 to identify the guide as the angel. Jehovah is the origin of the message, not necessarily the audible speaker.","8–9節で案内役がみ使いであると分かります。エホバは知らせの源ですが，必ずしも音声を発する話者ではありません。")),
    ("7",("jesus","angel"),"witness",
     ("A first-person promise to come soon appears inside the guide’s speech; keeping the scroll’s message brings happiness.","案内役の言葉の中に間もなく来るという一人称の約束があり，預言を守る人の幸いが述べられます。"),
     ("Witness commentary understands this as the angel transmitting Jesus’ words. Compare 22:20. The verse does not name the speaker again.","エホバの証人の解説では，み使いがイエスの言葉を伝えていると理解します。22:20と比較してください。この節に話者の名は改めて出てきません。")),
    ("8",("john",),"explicit",
     ("John names himself as the person who saw and heard the vision, then describes his reaction.","ヨハネは幻を見聞きした者が自分であると名乗り，自分の反応を述べます。"),
     ("This is the recorder’s own narration, rather than a statement by Jehovah or Jesus.","ここはエホバやイエスの言葉ではなく，記録者自身の描写です。")),
    ("9–11",("angel",),"explicit",
     ("The angel refuses worship, directs John to worship God and tells him to keep the prophecy open.","み使いは崇拝を拒み，神を崇拝すること，預言を封じないことをヨハネに告げます。"),
     ("The angel is identified by John’s action in verse 8 and by the guide’s response. Compare the same instruction at 19:10.","8節のヨハネの行動と案内役の応答でみ使いと分かります。19:10の同じ指示と比較できます。")),
    ("12–15",("god","angel"),"witness",
     ("A first-person statement promises recompense, uses Alpha and Omega, and describes conditions for entering the city.","一人称の発言が報いを約束し，アルファとオメガの称号を用い，都市に入る条件を示します。"),
     ("Jehovah’s Witnesses attribute this statement to Jehovah through the angel, comparing 1:8 and 21:5–7. No name explicitly introduces the speaker in verse 13; other Christian readings attribute it to Jesus.","エホバの証人は1:8と21:5–7を比較し，み使いを通して語るエホバの言葉と理解します。13節には話者の名前が明示されず，ほかのキリスト教の解釈ではイエスに当てはめます。")),
    ("16",("jesus","angel"),"explicit",
     ("Jesus identifies himself by name, says he sent his angel for the congregations, and uses titles linked to David and the morning star.","イエスは自分の名を述べ，会衆のためにみ使いを遣わしたと言い，ダビデと明けの明星に関係する称号を用います。"),
     ("This is an explicit speaker identification. It does not retroactively name the speaker of verse 13; the transmission can include different voices.","ここは話者が明示されています。しかし13節の話者をさかのぼって特定するものではありません。伝達される言葉には複数の話者がいます。")),
    ("17",("john","spirit","audience"),"context",
     ("The narrator reports the invitation of the spirit and bride, which hearers are urged to repeat; anyone thirsting may respond.","記録者は聖なる力と花嫁の招きを伝え，聞く人にも同じ招きをするよう促します。渇いている人は誰でも応じられます。"),
     ("The spirit and bride are explicitly named within the invitation. The surrounding narration is attributed to John in Witness commentary.","招きの中で聖なる力と花嫁は明示されています。エホバの証人の解説は外側の語りをヨハネに当てはめています。")),
    ("18–19",("jesus",),"witness",
     ("A witness warns hearers not to alter the prophecy, referring to God’s response to alterations.","証言者が預言を変更しないよう聞く人に警告し，変更に対する神の対応を述べます。"),
     ("Witness commentary attributes this warning to Jesus. The name is not stated in these two verses; the next verse identifies the witness in context.","エホバの証人の解説はこの警告をイエスに当てはめています。この2節には名前がなく，次の節に証言者を特定する手掛かりがあります。")),
    ("20a",("jesus",),"context",
     ("The witness affirms his coming; the immediate response addresses the Lord Jesus.","証言者は来ることを確約し，その直後の応答は主イエスに向けられます。"),
     ("The reply makes Jesus the clear referent of this final promise; compare verse 7. The same promise wording in verse 12 alone is not conclusive.","応答によって最後の約束の話者がイエスであることが分かります。7節と比較できます。12節の似た表現だけでは話者を断定できません。")),
    ("20b–21",("john","audience"),"context",
     ("A response asks the Lord Jesus to come, followed by a closing blessing for the holy ones.","応答は主イエスに来るよう願い，聖なる人たちへの結びの祝福が続きます。"),
     ("The response and benediction are understood as John’s closing words addressed to Jesus and the readers.","応答と祝福はイエスと読者に向けたヨハネの結びの言葉と理解されます。")),
]
# (Scripture, title, identified referent, identification quality, context, link)
TITLES=[
    (("Revelation",1,"8"),("Alpha and Omega; Almighty","アルファとオメガ・全能者"),"god","explicit",
     ("The speaker is called Lord God and Almighty; the NWT renders the divine name Jehovah here.","話者は主なる神，全能者と呼ばれ，新世界訳では神の名をエホバと訳しています。")),
    (("Revelation",21,"5–7"),("Alpha and Omega; beginning and end","アルファとオメガ・初めと終わり"),"god","context",
     ("The one on the throne promises to be God to the conquering person. Witnesses identify this speaker as Jehovah.","王座に座る方は勝利する人の神になると約束します。エホバの証人はこの話者をエホバと理解します。")),
    (("Revelation",22,"12–15"),("Alpha and Omega; first and last","アルファとオメガ・最初と最後"),"god","witness",
     ("No explicit name appears in verse 13. Witnesses identify Jehovah by the title’s other occurrences; some Christian interpretations identify Jesus.","13節には話者の名が明示されません。エホバの証人は称号のほかの用例からエホバと理解しますが，イエスと理解するキリスト教の解釈もあります。")),
    (("Isaiah",44,"6"),("First and last","最初と最後"),"god","explicit",
     ("Jehovah identifies himself as Israel’s King and the only true God. Compare Isaiah 48:12 and Psalm 90:2.","エホバはイスラエルの王で唯一の真の神と名乗ります。イザヤ48:12と詩編90:2を比較できます。")),
    (("Revelation",1,"17–18"),("First and Last; living one","最初の者と最後の者・生きている者"),"jesus","context",
     ("The glorified speaker was dead and now lives forever, identifying him as the resurrected Jesus, not the God who never dies.","栄光を受けた話者は死んだことがあり今は永遠に生きています。死なない神ではなく復活したイエスだと分かります。")),
    (("Revelation",2,"8"),("First and Last","最初の者と最後の者"),"jesus","context",
     ("The speaker addressed to Smyrna is described as having died and returned to life. Compare Revelation 1:17–18.","スミルナに語る方は死んだ後に生き返ったと描写されます。啓示1:17–18と比較できます。")),
    (("Revelation",22,"16"),("Root and offspring of David; morning star","ダビデの根と子孫・明けの明星"),"jesus","explicit",
     ("Jesus names himself. His Davidic titles and role as sender of the angel clarify this particular statement.","イエスが自分の名を述べます。ダビデに関する称号とみ使いの派遣はこの発言を明確にします。")),
]
RESURRECTION=[
    ("god",("Jehovah raises Jesus","エホバがイエスを復活させる"),[("Acts",10,"40"),("Acts",3,"15")],
     ("God is the one credited with raising Jesus.","イエスを復活させた方は神です。")),
    ("jesus",("First to immortal heavenly life","永遠の天の命への最初の復活"),[("Romans",6,"9"),("1 Corinthians",15,"20–23"),("Colossians",1,"18"),("1 Peter",3,"18")],
     ("Christ is the firstfruits of resurrection and will not die again. Witnesses distinguish resurrection to immortal spirit life from earlier restorations to mortal human life.","キリストは復活の初穂で，再び死ぬことはありません。エホバの証人は不滅の霊の命への復活と，それ以前の地上の命への復帰を区別します。")),
    ("jesus",("Jesus raises others","イエスがほかの人を復活させる"),[("John",5,"28–29"),("John",6,"40, 44")],
     ("Witnesses understand that subsequent resurrections are performed by Jesus under Jehovah’s authority. In that specific sense, Jesus was the last person resurrected directly by Jehovah.","エホバの証人はその後の復活をイエスがエホバの権威の下で行うと理解します。その意味でイエスはエホバが直接復活させた最後の方です。")),
]
MODES=[("Who is speaking?","話者は誰？"),("Compare titles","称号を比較"),("First and Last — resurrection","最初と最後・復活")]

def ref_text(p,lang):
    book,ch,vs=p
    return f"{BOOKS[book][1] if lang else book} {ch}:{vs}"

def bible_url(p,lang):
    book,ch,_=p
    base="https://wol.jw.org/ja/wol/b/r7/lp-j/nwt/" if lang else "https://wol.jw.org/en/wol/b/r1/lp-e/nwtsty/"
    return base+f"{BOOKS[book][0]}/{ch}"

def channel_graph(active,lang):
    """Use a fixed chain from Revelation 1:1, leaving speaker changes to the data."""
    ids=["god","jesus","angel","john","audience"]
    lines=['digraph { rankdir=TB; bgcolor="transparent"; node [shape=box,style="rounded,filled",fontcolor="#143149",color="#55778d"]; edge [color="#55778d"];']
    for id in ids:
        color="#ffe1a0" if id in active else "#e7eff6"
        lines.append(f'{id} [label={json.dumps(ROLE[id][lang],ensure_ascii=False)},fillcolor="{color}"];')
    labels=[("gives revelation","啓示を与える"),("sends angel","み使いを遣わす"),("conveys vision","幻を伝える"),("records / shares","記録し伝える")]
    for a,b,label in zip(ids,ids[1:],labels):
        lines.append(f'{a} -> {b} [label={json.dumps(label[lang],ensure_ascii=False)},fontcolor="#64869b"];')
    lines.append("}")
    return "\n".join(lines)

def speaker_panel(key,lang):
    def loc(en,ja):return ja if lang else en
    selected=st.selectbox(loc("Select a verse or speaker turn in Revelation 22","啓示22章の節・発言を選ぶ"),list(range(len(SPEAKERS))),
                          index=5,key=f"{key}_turn",format_func=lambda i:f"22:{SPEAKERS[i][0]} — "+", ".join(ROLE[r][lang] for r in SPEAKERS[i][1]))
    verse,roles,status,clue,reading=SPEAKERS[selected]
    st.markdown("### "+loc("Communication channel — Revelation 1:1","伝達経路・啓示1:1"))
    st.graphviz_chart(channel_graph(roles,lang))
    st.caption(loc("Source → delegated messenger → record → recipients. Gold highlights the roles involved in the selected verse; arrows show the general message channel, not a new act of sending in each verse.",
                   "源から委ねられた使者，記録者，受け手へ。金色は選んだ節の関係者を示します。矢印は全体の伝達経路で，各節で新たに遣わされたことを意味しません。"))
    st.write("**"+loc("Selected voice or participants","選択した話者・関係者")+" — "+", ".join(ROLE[r][lang] for r in roles)+"**")
    st.caption(STATUS[status][lang])
    st.markdown("**"+loc("What the text indicates","本文の手掛かり")+"**")
    st.write(clue[lang])
    st.markdown("**"+loc("How the speaker is understood","話者についての理解")+"**")
    st.write(reading[lang])
    st.link_button(ref_text(("Revelation",22,verse),lang),bible_url(("Revelation",22,verse),lang))
    st.link_button(ref_text(("Revelation",1,"1–3"),lang),bible_url(("Revelation",1,"1–3"),lang))
    st.link_button(ref_text(("Revelation",21,"5–10"),lang),bible_url(("Revelation",21,"5–10"),lang))
    st.markdown("#### "+loc("Speaker changes across chapter 22","22章の話者の移り変わり"))
    st.dataframe(pd.DataFrame([[f"22:{v}",", ".join(ROLE[r][lang] for r in rs),STATUS[s][lang]] for v,rs,s,_,_ in SPEAKERS],
                              columns=[loc("Verses","節"),loc("Voice / participants","話者・関係者"),loc("Identification","特定の根拠")]),
                 hide_index=True,use_container_width=True)

def titles_panel(key,lang):
    def loc(en,ja):return ja if lang else en
    a,b=st.columns(2)
    with a:
        st.markdown("**"+ROLE["god"][lang]+"**")
        st.write(loc("Α / Ω • Alpha and Omega","Α / Ω・アルファとオメガ"))
        st.caption(loc("Eternal God; beginning and end of his purpose (Revelation 1:8; 21:5–7; 22:13 in Witness interpretation).",
                       "永遠の神。目的の初めと終わり（啓示1:8，21:5–7，22:13のエホバの証人の理解）。"))
    with b:
        st.markdown("**"+ROLE["jesus"][lang]+"**")
        st.write(loc("πρῶτος / ἔσχατος • First and Last","πρῶτος / ἔσχατος・最初と最後"))
        st.caption(loc("Died and was raised to lasting heavenly life (Revelation 1:17–18; 2:8).",
                       "死に，永遠の天の命へ復活（啓示1:17–18，2:8）。"))
    i=st.selectbox(loc("Inspect a title and its speaker","称号と話者を調べる"),list(range(len(TITLES))),key=f"{key}_title",
                   format_func=lambda i:f"{ref_text(TITLES[i][0],lang)} — {TITLES[i][1][lang]}")
    p,title,role,status,detail=TITLES[i]
    st.write("**"+title[lang]+" — "+ROLE[role][lang]+"**")
    st.caption(STATUS[status][lang])
    st.write(detail[lang])
    st.link_button(ref_text(p,lang),bible_url(p,lang))
    st.caption(loc("The Greek words for first and last are also present alongside Alpha and Omega in 22:13. Shared wording does not by itself settle the identity or relationship of the speakers.",
                   "22:13にはアルファとオメガに加えて「最初」「最後」のギリシャ語もあります。共通の言い回しだけでは話者の同一性や関係を決定できません。"))
    st.link_button(loc("Kingdom Interlinear — Revelation 22 (Greek / English)","王国行間逐語訳・啓示22章（ギリシャ語／英語）"),INTERLINEAR)
    with st.expander(loc("Why some Bibles also have Alpha and Omega at Revelation 1:11","一部の聖書の啓示1:11にこの称号がある理由")):
        st.write(loc("The King James Version includes the expression at 1:11. The Insight article notes its absence from early witnesses such as Sinaiticus, Alexandrinus and Ephraemi Rescriptus, and many modern translations omit it. This is a manuscript variant, not an additional occurrence in the critical text.",
                     "欽定訳は1:11にもこの表現を含みます。「洞察」はシナイ写本，アレクサンドリア写本，エフライム写本などの初期の証拠にないことを指摘しており，多くの現代訳はこれを省いています。これは写本の異読で，校訂本文での別の用例ではありません。"))
        st.link_button(loc("Insight — Alpha and Omega (English)","「洞察」アルファとオメガ（英語）"),INSIGHT_SOURCE)

def resurrection_panel(key,lang):
    def loc(en,ja):return ja if lang else en
    st.markdown("**"+loc("Jesus: first to be resurrected to immortal heavenly life, and the last to be directly resurrected by Jehovah, in Witness understanding.",
                          "エホバの証人の理解では，イエスは不滅の天の命へ復活した最初の方であり，エホバが直接復活させた最後の方です。")+"**")
    i=st.selectbox(loc("Trace the resurrection connection","復活についての関連を調べる"),list(range(len(RESURRECTION))),
                   format_func=lambda i:RESURRECTION[i][1][lang],key=f"{key}_resurrection")
    nodes=[]
    for j,(_,title,refs,_) in enumerate(RESURRECTION):
        label=title[lang]+"\n"+ref_text(refs[0],lang)
        nodes.append(f'n{j} [label={json.dumps(label,ensure_ascii=False)},fillcolor="{ "#ffe1a0" if j==i else "#e7eff6"}"];')
    st.graphviz_chart('digraph { rankdir=TB; bgcolor="transparent"; node [shape=box,style="rounded,filled",fontcolor="#143149",color="#55778d"];'+"".join(nodes)+"n0->n1->n2;}")
    _,title,refs,detail=RESURRECTION[i]
    st.write(detail[lang])
    for p in refs:st.link_button(ref_text(p,lang),bible_url(p,lang))
    st.caption(loc("Earlier resurrections to mortal life are not denied. The first and last designation in this reading concerns Jesus’ unique resurrection and delegated role, not eternal equality with Jehovah.",
                   "以前の死ぬ可能性のある命への復活を否定するものではありません。この理解での最初と最後はイエスの特別な復活と委ねられた役割を指し，エホバとの永遠の同等性を意味しません。"))

def revelation_study(key,*,initial=0):
    locale=st.query_params.get("lang",st.session_state.get("ns_network_language","en"))
    preferred=int(locale=="ja")
    lang=int(st.radio("Study language / 学習言語",["English","日本語"],index=preferred,
                      horizontal=True,key=f"{key}_rev_lang_{preferred}")=="日本語")
    def loc(en,ja):return ja if lang else en
    st.subheader(loc("Revelation — speaker and title study","啓示・話者と称号の学習"))
    st.caption(loc("Follow two principal divine speakers, Jehovah and Jesus, within a chapter that also contains the angel, John and other voices. Witness interpretation is marked separately from explicit textual identification.",
                   "エホバとイエスという中心となる二人の話者に加え，み使い，ヨハネ，ほかの声もあります。エホバの証人の解釈は本文に明示される特定とは区別します。"))
    mode=st.selectbox(loc("Study view","学習画面"),list(range(3)),index=initial,
                      key=f"{key}_rev_mode",format_func=lambda i:MODES[i][lang])
    [speaker_panel,titles_panel,resurrection_panel][mode](f"{key}_rev",lang)
    with st.expander(loc("Official study references","公式学習資料")):
        st.link_button(loc("Who is Alpha and Omega?","アルファとオメガとはだれ？"),ALPHA_JA if lang else ALPHA_SOURCE)
        st.link_button(loc("Revelation and You — speaker sequence (English)","『啓示とあなた』の話者の順序（英語）"),CLIMAX_SOURCE)
        st.link_button(loc("Read Revelation 22","啓示22章を読む"),bible_url(("Revelation",22,"1–21"),lang))
