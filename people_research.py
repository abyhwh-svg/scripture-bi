import streamlit as st
import pandas as pd

MATTHEW="Abraham,Isaac,Jacob,Judah,Perez,Hezron,Ram,Amminadab,Nahshon,Salmon,Boaz,Obed,Jesse,David,Solomon,Rehoboam,Abijah,Asa,Jehoshaphat,Jehoram,Uzziah,Jotham,Ahaz,Hezekiah,Manasseh,Amon,Josiah,Jeconiah,Shealtiel,Zerubbabel,Abiud,Eliakim,Azor,Zadok,Achim,Eliud,Eleazar,Matthan,Jacob,Joseph,Jesus".split(",")
LUKE="Jesus,Joseph,Heli,Matthat,Levi,Melchi,Jannai,Joseph,Mattathias,Amos,Nahum,Esli,Naggai,Maath,Mattathias,Semein,Josech,Joda,Joanan,Rhesa,Zerubbabel,Shealtiel,Neri,Melchi,Addi,Cosam,Elmadam,Er,Joshua,Eliezer,Jorim,Matthat,Levi,Simeon,Judah,Joseph,Jonam,Eliakim,Melea,Menna,Mattatha,Nathan,David,Jesse,Obed,Boaz,Salmon,Nahshon,Amminadab,Admin,Arni,Hezron,Perez,Judah,Jacob,Isaac,Abraham,Terah,Nahor,Serug,Reu,Peleg,Eber,Shelah,Cainan,Arphaxad,Shem,Noah,Lamech,Methuselah,Enoch,Jared,Mahalalel,Cainan,Enosh,Seth,Adam,God".split(",")
PEOPLE=[
("Joseph","Carpenter","Matthew 13:55","Death and resurrection not recorded."),
("Jesus","Carpenter; teacher","Mark 6:3; Matthew 4:23","Death and resurrection recorded."),
("Peter","Fisherman","Matthew 4:18; 8:14; 1 Corinthians 9:5","Apostle; married"),
("Andrew","Fisherman","Matthew 4:18","Apostle"),
("James son of Zebedee","Fisherman","Matthew 4:21","Apostle"),
("John son of Zebedee","Fisherman","Matthew 4:21","Apostle"),
("Matthew","Tax collector","Matthew 9:9","Apostle"),
("Luke","Physician","Colossians 4:14","Traditionally identified as Gospel and Acts writer"),
("Paul","Tentmaker","Acts 18:3","Apostle and letter writer"),
("Lydia","Seller of purple goods","Acts 16:14","Disciple"),
("Aquila","Tentmaker","Acts 18:2–3","Worked with Paul"),
("Priscilla","Tentmaker","Acts 18:2–3","Worked with Paul"),
("Cornelius","Army officer","Acts 10:1","Gentile convert")]

def people_panel():
    st.subheader("Messianic lineage and people")
    account=st.radio("Genealogical account",["Matthew 1:1–17","Luke 3:23–38"],horizontal=True)
    names=MATTHEW if account.startswith("Matthew") else list(reversed(LUKE))
    st.caption("Recorded genealogical sequence; not every link is necessarily an immediate biological parent. Spellings and textual variants differ by translation.")
    selected=st.selectbox("Explore a recorded generation",list(range(len(names))),format_func=lambda i:f"{i+1}. {names[i]}")
    st.graphviz_chart("digraph { rankdir=TB; "+";".join(f'n{i} [label="{names[i]}"]' for i in range(max(0,selected-3),min(len(names),selected+4)))+";"+";".join(f"n{i}->n{i+1}" for i in range(max(0,selected-3),min(len(names)-1,selected+3)))+";}")
    st.caption("Matthew follows Solomon after David; Luke follows Nathan. Compare the accounts without assuming every relationship is explicitly explained.")
    df=pd.DataFrame(PEOPLE,columns=["Person","Occupation","Scripture","Notes"])
    q=st.text_input("Search people or occupations").casefold()
    if q: df=df[df.apply(lambda r:q in " ".join(r).casefold(),axis=1)]
    st.dataframe(df,hide_index=True)
    from christian_study import christian_study
    christian_study("people_research",initial=1)
