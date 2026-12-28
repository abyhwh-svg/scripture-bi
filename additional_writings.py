from view_only import view_chart
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from io import StringIO

RECORDS = """Collection|Writing or manuscript|Period|Location|Latitude|Longitude|Location type|Historical context
Christendom|Greek translation tradition|3rd century BCE onward|Alexandria, Egypt|31.2|29.92|Translation or publication|Traditional association with early Septuagint translation; not all additional books originated here.
Christendom|Sirach Hebrew fragments|Ancient text; modern discoveries|Qumran, West Bank|31.74|35.46|Manuscript discovery|Fragments of Hebrew Sirach; distinguish discovery from composition.
Other ancient writings|Enoch and Jubilees fragments|Ancient texts; discoveries from 1947 onward|Qumran, West Bank|31.74|35.46|Manuscript discovery|Aramaic Enoch and Hebrew Jubilees witnesses.
Other ancient writings|Nag Hammadi codices|Discovered 1945|Nag Hammadi region, Egypt|26.05|32.24|Manuscript discovery|Coptic collection including Gospel of Thomas; regional marker.
Islam|Quran|7th century CE|Mecca, Saudi Arabia|21.42|39.83|Traditional composition context|Islamic tradition associates early revelations with Mecca.
Islam|Quran|7th century CE|Medina, Saudi Arabia|24.47|39.61|Traditional composition context|Islamic tradition associates later revelations with Medina.
Islam|Sanaa Quran manuscripts|Discovered 1972|Sanaa, Yemen|15.35|44.21|Manuscript discovery|Early Quran manuscript witnesses found at Great Mosque.
Latter-day Saint|Book of Mormon|1830|Palmyra, New York, USA|43.06|-77.23|Translation or publication|First printed edition; claimed ancient origins are distinct from documented publication.
Latter-day Saint|Doctrine and Covenants|1835|Kirtland, Ohio, USA|41.63|-81.36|Translation or publication|First edition under this title.
Latter-day Saint|Pearl of Great Price|1851|Liverpool, United Kingdom|53.41|-2.99|Translation or publication|First compilation published by Franklin D. Richards."""
COLORS={"Translation or publication":"#c084fc","Manuscript discovery":"#4ade80","Traditional composition context":"#94a3b8"}

def additional_map(collection=None):
    st.header("Additional Writings — historical and religious research")
    st.write("Historical and religious writings that various systems regard as sacred or authoritative, but which are not recognized as inspired by Almighty God within this website's 66-book biblical framework. Included for historical research, not as inspired Scripture.")
    st.caption("Religious communities differ in their beliefs about inspiration. Traditional claims, physical discoveries and documented publication are distinct. Preliminary catalog; individual source verification pending.")
    data=pd.read_csv(StringIO(RECORDS),sep="|")
    data["Tradition"] = data["Collection"].replace({"Christendom":"Catholic and Orthodox historical context","Latter-day Saint":"Latter-day Saints — Mormonism"})
    data["Collection"] = data["Collection"].replace({"Latter-day Saint":"Christendom"})
    data.loc[data["Writing or manuscript"].str.contains("Enoch|Sirach|Greek translation"),"Collection"]="Jewish"
    data.loc[data["Writing or manuscript"].str.contains("Nag Hammadi"),"Collection"]="Christendom"
    if collection is None:
        collection=st.selectbox("Religious collection",["All","Christendom","Islam","Jewish"],key="additional_collection")
    rows=data if collection=="All" else data[data.Collection==collection]
    if collection=="Christendom":
        tradition=st.selectbox("Christian tradition",["All"]+rows.Tradition.unique().tolist(),key="additional_tradition")
        if tradition!="All":
            rows=rows[rows.Tradition==tradition]
    fig=go.Figure()
    for kind,group in rows.groupby("Location type"):
        fig.add_trace(go.Scattergeo(lat=group.Latitude,lon=group.Longitude,text=group["Writing or manuscript"]+" — "+group.Location,customdata=group[["Period","Historical context"]].values,hovertemplate="%{text}<br>%{customdata[0]}<br>%{customdata[1]}<extra></extra>",mode="markers",name=kind,marker=dict(size=11,color=COLORS[kind])))
    fig.update_geos(projection_type="orthographic",projection_rotation=dict(lon=30,lat=25),showland=True,landcolor="#a8ad96",showocean=True,oceancolor="#143e56",bgcolor="#0a1725",showcountries=True)
    fig.update_layout(height=600,paper_bgcolor="#0a1725",font_color="#eef2f5",legend=dict(orientation="h"),margin=dict(l=0,r=0,t=10,b=10))
    view_chart(fig,use_container_width=True,key="additional_world_map")
    st.dataframe(rows.drop(columns=["Latitude","Longitude"]),hide_index=True,use_container_width=True)
    if collection=="All":
      with st.expander("Other writings to research"):
        st.write("Christendom: Tobit, Judith, Wisdom, Sirach, Baruch, Maccabees, Greek additions to Daniel and Esther, Psalm 151.")
        st.write("Other ancient writings: Enoch, Jubilees, Gospel of Thomas, Gospel of Judas, Gospel of Peter, Gospel of Mary.")
        st.write("Islam: Quran, Hadith collections and early biographies of Muhammad.")
        st.write("Christendom — Latter-day Saints (Mormonism): Book of Mormon, Doctrine and Covenants, Pearl of Great Price.")
        st.caption("Unverified or unknown locations are not plotted.")

DEPARTMENTS={
"Jewish":("JEWISH WRITINGS","Enoch • Jubilees • Sirach • ancient Jewish literature"),
"Christendom":("CHRISTENDOM'S WRITINGS","Catholic and Orthodox additional books • noncanonical Gospels • Book of Mormon and related writings"),
"Islam":("ISLAMIC WRITINGS","Quran • Hadith collections • early Islamic biographies")
}

def additional_departments():
    st.header("Additional Writings")
    st.write("Historical and religious writings outside the 66-book inspired biblical canon used by Scripture.")
    selected=st.session_state.get("additional_department")
    if selected not in DEPARTMENTS:
        st.markdown("**Choose one of the three collections below.**")
        st.markdown("""<style>div[class*="st-key-department_"] button {min-height:110px;border:2px solid #b99b61;background:#172b3d;color:#e8c98d;font-weight:700;white-space:normal;} </style>""",unsafe_allow_html=True)
        for col,(key,(label,description)) in zip(st.columns(3),DEPARTMENTS.items()):
            with col:
                if st.button(label,key="department_"+key,type="primary",use_container_width=True):
                    st.session_state.additional_department=key
                    st.rerun()
                for example in description.split(" • "):
                    st.markdown("- "+example)
        return None
    if st.button("← RETURN TO ADDITIONAL WRITINGS",key="department_return",type="primary",use_container_width=True):
        st.session_state.additional_department=None
        st.rerun()
    st.subheader(DEPARTMENTS[selected][0])
    st.write(DEPARTMENTS[selected][1])
    st.caption("Some ancient Jewish writings were later adopted by Christian traditions; categories describe research context, not exclusive ownership.")
    if selected in ("Jewish", "Christendom"):
        from hellenistic_timeline import hellenistic_panel
        hellenistic_panel("ancient_writings_chronology")
        st.divider()
    from pathlib import Path
    catalog=pd.read_csv(Path(__file__).with_name("writing_catalog.csv"),sep="|")
    catalog=catalog[catalog.Department==selected]
    st.subheader("Explore individual writings")
    st.caption("Preliminary research entries; dates, languages and associations require individual source verification.")
    title=st.selectbox("Choose a writing",catalog.Writing.tolist(),key="writing_"+selected)
    for label,value in catalog[catalog.Writing==title].iloc[0].items():
        if label not in ("Department","Writing"):
            st.write(f"**{label}:** {value}")
    with st.expander("Full department catalog"):
        st.dataframe(catalog,hide_index=True,use_container_width=True)
    additional_map(selected)
    return selected
