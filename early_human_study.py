"""Genesis: early human chronology, Eden comparison, and unconfirmed Ark research."""
import plotly.graph_objects as go
import streamlit as st

from network_language import translate as t
from view_only import view_chart

FLOOD_WITNESS_BCE = 2370
ADAM_WITNESS_BCE = 4026
# Ages at the next recorded birth in Genesis 5 (Masoretic text), then Noah's age at the Flood.
GENEALOGY = [
    ("Adam", "Seth", 130, "Genesis 5:3"),
    ("Seth", "Enosh", 105, "Genesis 5:6"),
    ("Enosh", "Kenan", 90, "Genesis 5:9"),
    ("Kenan", "Mahalalel", 70, "Genesis 5:12"),
    ("Mahalalel", "Jared", 65, "Genesis 5:15"),
    ("Jared", "Enoch", 162, "Genesis 5:18"),
    ("Enoch", "Methuselah", 65, "Genesis 5:21"),
    ("Methuselah", "Lamech", 187, "Genesis 5:25"),
    ("Lamech", "Noah", 182, "Genesis 5:28–29"),
    ("Noah", "Flood begins", 600, "Genesis 7:6"),
]

# The values are the ranges reported by project partner Noah's Ark Scans, not independent authentication.
SAMPLE_RANGES = {
    "Sample 1": (2410, 2269),
    "Sample 2": (2349, 2193),
}
SITES = {
    "Mount Ararat (Ağrı Dağı)": (44.3, 39.7,
        "A modern volcanic mountain traditionally associated with the Ark. Genesis 8:4 refers to the mountains of Ararat, not an identified modern summit.",
        "https://volcano.si.edu/volcano.cfm?vn=213040"),
    "Durupınar formation": (44.2347, 39.4408,
        "A boat-shaped geological formation near Doğubayazıt, distinct from the mountain summit. The shape, radar anomalies and reported samples do not establish that the formation is a vessel.",
        "https://www.mindat.org/loc-463631.html"),
}
RESEARCH = {
    "1996 — geological study": ("Peer-reviewed geological interpretation", "Collins and Fasold described the structure and mineral features as naturally formed rather than the remains of a ship.", "https://doi.org/10.5408/1089-9995-44.4.439"),
    "2026 — geological assessment": ("Peer-reviewed geoheritage study", "A study of Mount Ararat and its surroundings describes the ship-shaped Durupınar feature as a natural formation shaped by geological and erosional processes.", "https://link.springer.com/article/10.1007/s12371-026-01269-8"),
    "September 2026 — field research": ("University project announcement", "Sivas Cumhuriyet University reported completion of its 2026 field investigation, including surveys and sampling for laboratory analysis. That is a research milestone, not an authenticated discovery.", "https://www.cumhuriyet.edu.tr/m/haberler-icerik.php?haberid=18791"),
    "November 24, 2026 — initial radiocarbon results": ("Project-partner press release; preliminary", "Noah’s Ark Scans reported two calibrated date ranges for charcoal samples. Further analyses and the formal research report are required to establish their context and interpretation. No independently verified Ark identification was located in the sources reviewed as of December 27, 2026.", "https://www.globenewswire.com/news-release/2026/11/24/3409234/0/en/world-shaking-match-carbon-dating-confirms-wood-from-the-durup%C4%B1nar-noah-s-ark-site-is-from-the-flood-era.html"),
}
SECTIONS = ["Early human chronology", "Eden and comparative readings", "Noah’s Ark geography and research", "Flood traditions — Genesis, Manu and Matsya"]

def contains_bce(bounds, year):
    older, younger = bounds
    return younger <= year <= older

def genealogy_figure():
    names = [GENEALOGY[0][0]] + [row[1] for row in GENEALOGY]
    elapsed = [0]
    for _, _, years, _ in GENEALOGY:
        elapsed.append(elapsed[-1] + years)
    fig = go.Figure(go.Scatter(x=elapsed, y=[0]*len(elapsed), mode="lines+markers",
                              text=[t(n) for n in names], customdata=[ADAM_WITNESS_BCE-y for y in elapsed],
                              marker=dict(size=11,color="#f5c46a"), line=dict(color="#769bc2",width=3),
                              hovertemplate="%{text}<br>%{x} "+t("elapsed years")+"<br>%{customdata} BCE<extra></extra>"))
    fig.update_xaxes(title=t("Elapsed years in the Witness chronology"), tickformat="d", range=[-40,1700])
    fig.update_yaxes(visible=False, range=[-0.25,0.25])
    for i in (0, 9, 10):
        fig.add_annotation(x=elapsed[i],y=0,text=t(names[i]),showarrow=False,yshift=22 if i!=9 else -22)
    fig.update_layout(height=190, margin=dict(l=10,r=15,t=20,b=40))
    return fig

def ark_map(selected):
    places=list(SITES)
    fig=go.Figure(go.Scattergeo(
        lon=[SITES[p][0] for p in places], lat=[SITES[p][1] for p in places],
        text=[t(p) for p in places], customdata=places, mode="markers+text",
        textposition=["top center","bottom center"],
        marker=dict(size=[18 if p==selected else 11 for p in places],
                    color=["#f7ca64" if p==selected else "#77b5ed" for p in places],
                    line=dict(width=1,color="#fff2c1")),
        hovertemplate="%{text}<extra></extra>", showlegend=False))
    fig.update_geos(projection_type="mercator", lonaxis_range=[43.6,45.0], lataxis_range=[39.1,40.0],
                    resolution=50, showland=True, landcolor="#43584d", showocean=True, oceancolor="#17344d",
                    showcountries=True, countrycolor="#788c85", showlakes=True, lakecolor="#5889ae")
    fig.update_layout(height=340, margin=dict(l=0,r=0,t=0,b=0), clickmode="event+select",
                      paper_bgcolor="rgba(0,0,0,0)", uirevision=selected)
    return fig

def radiocarbon_figure():
    fig=go.Figure()
    for sample,(older,younger) in SAMPLE_RANGES.items():
        fig.add_trace(go.Scatter(x=[-older,-younger],y=[t(sample)]*2,mode="lines+markers",
                                 line=dict(width=12,color="#76b4d3"),marker=dict(size=8,color="#76b4d3"),
                                 hovertemplate=t(sample)+" · "+f"{older}–{younger} BCE<extra></extra>",showlegend=False))
    fig.add_shape(type="line",xref="x",yref="paper",x0=-FLOOD_WITNESS_BCE,x1=-FLOOD_WITNESS_BCE,y0=0,y1=1,
                  line=dict(color="#eab54e",width=2,dash="dash"))
    fig.add_annotation(x=-FLOOD_WITNESS_BCE,y=1.14,yref="paper",text=t("2370 BCE — Witness chronology"),
                       showarrow=False,font=dict(color="#d6a347",size=12),xanchor="center")
    ticks=list(range(2450,2149,-50))
    fig.update_xaxes(tickvals=[-y for y in ticks],ticktext=[str(y) for y in ticks],
                     title=t("Calendar year (BCE; older to newer)"),range=[-2455,-2145])
    fig.update_yaxes(autorange="reversed")
    fig.update_layout(height=235,margin=dict(l=15,r=12,t=52,b=48))
    return fig

def ark_research(key):
    st.subheader(t("Noah’s Ark — Ararat geography and ongoing research"))
    st.write(t("Genesis 8:4 names the mountains of Ararat. It does not specify an exact modern summit or discovery location. The site shown below is an unconfirmed research candidate, not a verified archaeological artifact."))
    st.link_button(t("Read Genesis 8"),"https://www.jw.org/en/library/bible/study-bible/books/genesis/8/")
    site_key=f"{key}_ark_site"
    map_key=f"{key}_ark_map"
    def choose_marker():
        points=st.session_state.get(map_key,{}).get("selection",{}).get("points",[])
        if points:
            site=points[-1].get("customdata")
            if isinstance(site,str) and site in SITES:
                st.session_state[site_key]=site

    cols=st.columns([1,2])
    with cols[0]:
        selected=st.selectbox(t("Compare geographic locations"),list(SITES),key=site_key,format_func=t)
        st.write(t(SITES[selected][2]))
        st.link_button(t("Geographic source"),SITES[selected][3])
    with cols[1]:
        view_chart(ark_map(selected),key=map_key,use_container_width=True,on_select=choose_marker,selection_mode="points")
        st.caption(t("Gold marks the selected location. The modern summit and the Durupınar formation are separate places; neither marker identifies the Ark’s resting place."))

    st.markdown("#### "+t("Research record"))
    period=st.selectbox(t("Explore the evidence timeline"),list(RESEARCH),index=len(RESEARCH)-1,
                         key=f"{key}_ark_research",format_func=t)
    category,detail,url=RESEARCH[period]
    st.caption(t(category))
    st.write(t(detail))
    st.link_button(t("Open research source"),url)

    st.markdown("#### "+t("Reported charcoal dates — November 2026"))
    view_chart(radiocarbon_figure(),key=f"{key}_ark_dates",use_container_width=True)
    for sample,bounds in SAMPLE_RANGES.items():
        result="Includes 2370 BCE" if contains_bce(bounds,FLOOD_WITNESS_BCE) else "Does not include 2370 BCE"
        st.write(f"**{t(sample)}:** {bounds[0]}–{bounds[1]} BCE · {t(result)}")
    st.caption(t("The date ranges come from the research partner’s November 24 press release. The dashed line is the 2370 BCE Flood date used in Witness chronology, not an independently established geological date. No confidence level is assumed here."))
    st.warning(t("Radiocarbon analysis dates the sampled organic material, not the construction date of a structure. A matching date, boat-like shape or radar signal does not establish worked timbers, a vessel, or the biblical Flood. The samples require independently reviewable provenance, stratigraphy and laboratory interpretation."))
    st.link_button(t("Read the November 24 research-team announcement"),RESEARCH["November 24, 2026 — initial radiocarbon results"][2])
    st.link_button(t("Witness biblical chronology"),"https://wol.jw.org/en/wol/d/r1/lp-e/1200000970")

def early_human_study(key):
    st.subheader(t("Genesis — early human history and comparative research"))
    section=st.selectbox(t("Explore early human history"),SECTIONS,key=f"{key}_early_human",format_func=t)
    if section==SECTIONS[0]:
        st.caption(t("Genesis 5 and 7 in the Witness chronology, using the Masoretic genealogical ages. The dates are religious chronology, not archaeological human-origin estimates."))
        for col,label,date in zip(st.columns(3),("Adam’s creation","Flood begins","Elapsed years"),
                                  ("4026 BCE","2370 BCE","1,656")):
            with col:
                st.metric(t(label),t(date))
        view_chart(genealogy_figure(), key=f"{key}_early_genealogy_chart",use_container_width=True)
        ancestor=st.selectbox(t("Inspect a genealogy link"),[row[0] for row in GENEALOGY],
                              key=f"{key}_early_ancestor",format_func=t)
        _, desc, years, reference=next(row for row in GENEALOGY if row[0]==ancestor)
        st.write(f"**{t(ancestor)} → {t(desc)}:** {years} "+t("years"))
        st.caption(reference)
        st.link_button(t("Read Genesis 5"),"https://www.jw.org/en/library/bible/study-bible/books/genesis/5/")
        st.link_button(t("Read Genesis 7"),"https://www.jw.org/en/library/bible/study-bible/books/genesis/7/")
        st.link_button(t("Witness chronology source"),"https://wol.jw.org/en/wol/d/r1/lp-e/1200000970")
        st.write(t("Genesis continues with Noah’s sons and the nations (Genesis 10), Babel and Shem’s genealogy (Genesis 11), and the call of Abraham (Genesis 12). The existing family timeline continues through Moses."))
        st.info(t("Scientific evidence, including fossils and genetics, places Homo sapiens origins in Africa around 300,000 years ago. This differs from the Witness reading of Adam’s chronology; it is not an estimate of Adam’s biblical date. The Genesis dates also do not date the creation of Earth."))
        st.link_button(t("Human origins — Smithsonian Institution"),"https://humanorigins.si.edu/evidence/human-fossils/species/homo-sapiens")
    elif section==SECTIONS[1]:
        left,right=st.columns(2)
        with left:
            st.markdown("**"+t("Genesis 2–3")+"**")
            st.write(t("Adam and Eve live in Eden, receive a prohibition concerning a tree, disobey after the serpent’s deception, and are expelled. Genesis 2 names four rivers, with the Tigris and Euphrates identifiable in modern geography and Pishon and Gihon uncertain."))
            st.link_button(t("Read Genesis 2"),"https://www.jw.org/en/library/bible/study-bible/books/genesis/2/")
            st.link_button(t("Read Genesis 3"),"https://www.jw.org/en/library/bible/study-bible/books/genesis/3/")
        with right:
            st.markdown("**"+t("Quran 2:35–38")+"**")
            st.write(t("Adam and his wife inhabit a garden, receive a prohibition, are deceived by Satan and depart. The passage includes Adam’s repentance and divine guidance; it does not name four rivers or identify a geographic site."))
            st.link_button(t("Read Quran 2:35–38"),"https://quran.com/al-baqarah/35-38")
        st.caption(t("These are separate religious text traditions with similarities and differences; the comparison does not establish a shared precise geographic location. The Quran is included here as additional comparative writing, not in the 66-book Witness canon."))
        st.markdown("**"+t("Ararat and al-Judi")+"**")
        st.write(t("Genesis 8:4 describes the mountains of Ararat; Quran 11:44 refers to al-Judi. These distinct textual descriptions do not authenticate a present-day archaeological site."))
        st.link_button(t("Read Quran 11:44"),"https://quran.com/hud/44")
    elif section==SECTIONS[2]:
        ark_research(key)
    else:
        from flood_traditions import flood_traditions
        flood_traditions(key)
