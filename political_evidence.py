"""Documented political/diplomatic evidence. Voting agreement is not an alliance."""
import json
from pathlib import Path
import streamlit as st
from geopolitical_localization import tr
DATA = json.loads((Path(__file__).parent / "geopolitical_evidence.json").read_text(encoding="utf-8"))
CLUSTERS = DATA["clusters"]
AFRICA_RECORDS=json.loads((Path(__file__).parent/"africa_security_evidence.json").read_text(encoding="utf-8"))
FOI_SOURCE="https://foi.se/rest-api/report/FOI-R--5983--SE"
AFRICOM_SOURCE="https://www.africom.mil/what-we-do/security-cooperation/state-partnership-program"
SOUTHCOM_SOURCE="https://www.southcom.mil/Commanders-Imperatives/State-Partnership-Program-in-Latin-America-and-the-Caribbean/"
AFRICA_EFFECTIVE={c for c,records in AFRICA_RECORDS.items() if any(r["status"] in ("In force in source snapshot","Provisionally applied in source snapshot") for r in records)}
# Official listings indicate program cooperation, not a military alliance or identical policies.
AFRICA_SPP=frozenset("AGO BEN GHA TGO BWA MWI ZMB BFA CPV CIV DJI GAB KEN LBR SLE MUS SYC MAR NER NGA RWA SEN ZAF TZA TUN".split())
LATAM_SPP=frozenset("GTM URY TTO JAM GUY ATG BRB DMA GRD KNA LCA VCT ARG ECU BLZ HTI PRY PAN SLV CRI BRA HND DOM COL SUR CHL PER".split())
DORMANT_SPP=frozenset("VEN BOL NIC".split())
# Listings for Burkina Faso and Niger persist despite the changed security situation; do not classify as active US ties.
US_SPP=(AFRICA_SPP-{"BFA","NER"})|LATAM_SPP

UNMEMBER_SOURCE="https://www.un.org/en/about-us/member-states"
OBSERVER_SOURCE="https://www.un.org/en/about-us/non-member-states"
NATO_SOURCE="https://www.nato.int/en/what-we-do/partnerships-and-cooperation/natos-partnerships"
SCO_SOURCE="https://eng.sectsco.org/20260306/2185609.html"
COFA_SOURCE="https://www.doi.gov/ocl/cofa-amendments-act"
SAHEL_SOURCE="https://www.reuters.com/world/africa/russia-vows-military-backing-sahel-juntas-joint-force-2025-04-04/"
LATAM_SOURCE="https://www.armyupress.army.mil/Journals/Military-Review/Online-Exclusive/2025-OLE/Comparative-Analysis/"
VENEZUELA_SOURCE="https://www.reuters.com/business/energy/putin-maduro-sign-strategic-partnership-agreement-2025-05-07/"
NATO_PARTNERS=frozenset("ARM AUT AZE BIH GEO IRL KAZ KGZ MLT MDA SRB CHE TJK TKM UKR UZB DZA EGY ISR JOR MRT MAR TUN BHR KWT QAT ARE AUS COL IRQ JPN MNG NZL PAK KOR".split())
SCO_MEMBERS=frozenset("BLR IND IRN KAZ CHN KGZ PAK RUS TJK UZB".split())
SCO_DIALOGUE=frozenset("AZE ARM BHR EGY KHM QAT KWT LAO MDV MMR NPL ARE SAU TUR LKA".split())
SCO_OBSERVERS=frozenset("AFG MNG".split())
COFA=frozenset("FSM MHL PLW".split())
SAHEL=frozenset("MLI BFA NER".split())
# Dated evidence of cooperation, not a current mutual-defence guarantee.
LATAM=frozenset("CUB NIC VEN".split())
RUSSIA_LINKS=SAHEL|LATAM|{"CAF"}
NORTH_PARTNERS=SCO_MEMBERS|SCO_DIALOGUE|SCO_OBSERVERS|RUSSIA_LINKS
VOTE_LABELS={
 2:"Voting cluster with Russia (mostly G77 / Non-Aligned Movement members)",
 3:"Voting cluster with United Kingdom (mostly NATO / EU members)",
 4:"Voting cluster with United States and Israel",
 5:"Voting cluster of Nauru and Palau",
 1:"Separate voting pattern — Argentina",
 6:"Separate voting pattern — South Sudan",
}
VOTE_COLORS={2:"#66A6A0",3:"#E2A65B",4:"#C55C6E",5:"#7D77C5",1:"#D6A1D8",6:"#A2B56B"}
NSGT=frozenset("ASM AIA BMU VGB CYM FLK PYF GIB GUM MSR NCL PCN SHN TKL TCA VIR ESH".split())
NZ_ASSOC=frozenset("COK NIU".split())
NONMEMBER="No separate UN member-state vote — country or territory"
NONMEMBER_COLOR="#B09AC7"
VOTES={"Y":"Yes","N":"No","A":"Abstained","X":"Did not vote"}

# These groups fill only locations not occupied by stronger documented categories.
def political_groups():
    overlap=NATO_PARTNERS&NORTH_PARTNERS
    return [
      (tr("U.S. Compact of Free Association — defence responsibility"),COFA,"#DA8179"),
      (tr("Russia-linked security cooperation — documented, dated records"),RUSSIA_LINKS,"#456FB4"),
      (tr("Overlapping NATO partnership and SCO relationship"),overlap,"#B08ACB"),
      (tr("NATO partnership — cooperation, not collective defence"),NATO_PARTNERS,"#DDA187"),
      (tr("SCO membership — regional security cooperation"),SCO_MEMBERS,"#548CB5"),
      (tr("SCO dialogue or observer status — not a defence treaty"),SCO_DIALOGUE|SCO_OBSERVERS,"#75B4CD"),
      (tr("Taiwan — unofficial U.S. relationship"),{"TWN"},"#D99B86"),
      (tr("Cook Islands and Niue — free association with New Zealand"),NZ_ASSOC,"#C68E86"),
      (tr("UN-listed non-self-governing territories"),NSGT,"#BC91C3"),
      (tr("UN non-member observer states"),{"VAT","PSE"},"#AD9ACF"),
      *[(tr(VOTE_LABELS[i]),{code for code,c in CLUSTERS.items() if c==i},VOTE_COLORS[i]) for i in (2,3,4,5,1,6)]
    ]

def vote_groups(world_codes):
    return [(tr(VOTE_LABELS[i]),sorted(code for code,c in CLUSTERS.items() if c==i),VOTE_COLORS[i]) for i in (2,3,4,5,1,6)]+[(tr(NONMEMBER),sorted(set(world_codes)-CLUSTERS.keys()),NONMEMBER_COLOR)]

def sources_for(code):
    out=[]
    if code in AFRICA_RECORDS: out.append(("Russia–Africa security agreements — March 2026 snapshot",FOI_SOURCE))
    if code in AFRICA_SPP: out.append(("U.S. Africa Command — State Partnership Program listing",AFRICOM_SOURCE))
    if code in LATAM_SPP: out.append(("U.S. Southern Command — State Partnership Program",SOUTHCOM_SOURCE))
    if code in DORMANT_SPP: out.append(("U.S. Southern Command — dormant partnership",SOUTHCOM_SOURCE))
    if code in COFA: out.append(("U.S. Compact of Free Association",COFA_SOURCE))
    if code in SAHEL: out.append(("Russia–Sahel security cooperation (April 2025)",SAHEL_SOURCE))
    if code in LATAM: out.append(("Russian military cooperation in Latin America — dated research",LATAM_SOURCE))
    if code=="VEN": out.append(("Russia–Venezuela strategic agreement (May 2025)",VENEZUELA_SOURCE))
    if code in NATO_PARTNERS: out.append(("NATO partnership — not NATO membership",NATO_SOURCE))
    if code in SCO_MEMBERS: out.append(("SCO member",SCO_SOURCE))
    if code in SCO_DIALOGUE: out.append(("SCO dialogue partner",SCO_SOURCE))
    if code in SCO_OBSERVERS: out.append(("SCO observer",SCO_SOURCE))
    if code=="TWN": out.append(("United States — unofficial relations with Taiwan (2022)", "https://2021-2025.state.gov/u-s-relations-with-taiwan"))
    if code=="COK": out.append(("New Zealand — Cook Islands free association", "https://www.mfat.govt.nz/en/countries-and-regions/australia-and-pacific/cook-islands"))
    if code=="NIU": out.append(("New Zealand — Niue free association", "https://www.mfat.govt.nz/en/countries-and-regions/australia-and-pacific/niue"))
    if code in NSGT: out.append(("UN — non-self-governing territories (2026)", "https://transcripts.un.org/en/ga/c4/81/2"))
    if code=="ESH": out.append(("UN Security Council — Western Sahara", "https://main.un.org/securitycouncil/en/content/repertoire/africa"))
    if code in CLUSTERS: out.append(("UN voting cluster (2017–2026)",DATA["source"]))
    else: out.append(("UN membership / observer status",OBSERVER_SOURCE if code in {"VAT","PSE"} else UNMEMBER_SOURCE))
    return out

def show_country_votes(code, name):
    if code in AFRICA_RECORDS:
        with st.expander(tr("Russia–Africa security agreement records")):
            st.caption(tr("Documented agreement dates and legal status from the Swedish Defence Research Agency report, based on the Russian Foreign Ministry treaty database as of March 20, 2026. Agreements vary in scope and do not establish mutual defence."))
            for item in AFRICA_RECORDS[code]:
                st.write(item["date"]+" — "+tr(item["status"]))
            st.markdown(f"[FOI-R--5983--SE]({FOI_SOURCE})")
    if code in US_SPP:
        st.caption(tr("U.S. State Partnership Program listing indicates security cooperation, not a mutual-defence treaty."))
    if code in {"BFA","NER"}:
        st.caption(tr("U.S. partnership listing remains visible, but current activities are not established here following changes in security relations."))
    if code in DORMANT_SPP:
        st.caption(tr("The U.S. Southern Command lists this State Partnership Program relationship as dormant."))
    st.markdown("**"+tr("Diplomatic voting evidence")+"**")
    if code not in CLUSTERS:
        st.info(tr("This location has no separate UN General Assembly member-state vote in these records. No vote or alliance is imputed from another government."))
        return
    st.write(tr(VOTE_LABELS[CLUSTERS[code]]))
    rows=[]
    for sym,record in DATA["votes"].items():
        v=record["votes"]
        rows.append({tr("Resolution"):sym+" · "+record["date"],tr(name):tr(VOTES[v[code]]),
                     tr("Russia"):tr(VOTES[v["RUS"]]),tr("United States"):tr(VOTES[v["USA"]]),
                     tr("United Kingdom"):tr(VOTES[v["GBR"]])})
    # A leading power cannot create a duplicate dataframe column.
    if name in ("Russia","United States","United Kingdom"):
        rows=[]
        for sym,record in DATA["votes"].items():
            v=record["votes"]
            rows.append({tr("Resolution"):sym+" · "+record["date"],tr("Russia"):tr(VOTES[v["RUS"]]),
                         tr("United States"):tr(VOTES[v["USA"]]),tr("United Kingdom"):tr(VOTES[v["GBR"]])})
    st.dataframe(rows,hide_index=True,use_container_width=True)
    st.caption(tr("Three 2022–2023 votes show agreement between the United States and United Kingdom but opposition from Russia. In 2025 and 2026 the United States and United Kingdom voted differently. Abstention and non-voting do not mean support for Russia."))
    st.caption(tr("These five votes concern Ukraine. The separate ten-year voting cluster covers all recorded General Assembly topics. Neither proves an alliance."))
    with st.expander(tr("Voting records and methodology")):
        for sym,record in DATA["votes"].items():
            st.markdown(f"[{sym} — {tr(record['title'])}]({record['url']})")
        st.markdown(f"[UNIndex — 2017–2026]({DATA['source']}) · [UN — General Assembly voting data]({DATA['un_dataset']})")
        st.caption(tr("UNIndex uses six hierarchical voting clusters (average linkage, minimum 20 shared votes, same yes/no/abstain position). UN data version 6, through September 17, 2026. Retrieved December 27, 2026. Non-commercial research with attribution."))
