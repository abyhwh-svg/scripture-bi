"""Worldwide context for Daniel 11. Diplomatic/defence designations are not prophetic identities."""
import json
from pathlib import Path
import streamlit as st
from geopolitical_localization import tr
from political_evidence import political_groups, sources_for, NONMEMBER, NONMEMBER_COLOR, CLUSTERS, AFRICA_EFFECTIVE, US_SPP, NATO_PARTNERS, RUSSIA_LINKS, FOI_SOURCE, AFRICOM_SOURCE, SOUTHCOM_SOURCE

ROOT = Path(__file__).parent
WORLD = json.loads((ROOT / "geopolitical_countries.json").read_text(encoding="utf-8"))
WORLD_CODES = frozenset(WORLD)
# Selected dated source categories: do not imply collective-defence obligations.
MNNA = frozenset("ARG AUS BHR BRA COL EGY ISR JPN JOR KEN KWT MAR NZL PAK PER PHL QAT SAU KOR THA TUN".split())
# Saudi Arabia's BRICS status differs across published sources; do not classify it as a member here.
BRICS = frozenset("BRA RUS IND CHN ZAF EGY ETH IDN IRN ARE".split())
BRICS_PARTNERS = frozenset("BLR BOL KAZ CUB MYS NGA THA UGA UZB VNM".split())
MNNA_SOURCE = "https://samm.dsca.mil/glossary/major-non-nato-allies"
BRICS_SOURCE = "https://brics.br/en/about-the-brics"
COLOMBIA_SOURCE = "https://www.nato.int/en/what-we-do/partnerships-and-cooperation/relations-with-colombia"
OTHER = NONMEMBER


def extend_groups(base):
    # The original military/treaty/strategic layers retain priority and are not double-colored.
    # Cross-membership is documented in profiles even when the primary map category remains unchanged.
    occupied = {code for _, codes, _ in base for code in codes}
    known=set(occupied)
    groups=list(base)
    more=political_groups()
    # Specific documented defence/security arrangements take priority before economic relationships.
    # All overlap remains inspectable in each profile.
    categories=[
        (tr("Documented Western cooperation and Russian security agreements — overlapping"),(AFRICA_EFFECTIVE|RUSSIA_LINKS)&(US_SPP|MNNA|NATO_PARTNERS),"#A783CD"),
    ]+more[:2]+[
        (tr("Russian security agreements — in force or provisional in 2026 source"),AFRICA_EFFECTIVE,"#578AB9"),

        (tr("Overlapping US designation and BRICS cooperation"),MNNA & (BRICS | BRICS_PARTNERS),"#b68cde"),
        (tr("US major non-NATO ally designation — not mutual defence"), MNNA, "#e9a16f"),
        (tr("BRICS members — political and economic cooperation"), BRICS, "#408c83"),
        (tr("BRICS partners — political and economic cooperation"), BRICS_PARTNERS, "#77bfae"),
        (tr("U.S. State Partnership Program — security cooperation"),US_SPP,"#DFAC87"),
    ]+more[2:]
    for label,codes,color in categories:
        fresh=set(codes)-known
        if fresh:
            groups.append((label,sorted(fresh),color))
            known.update(fresh)
    groups.append((tr(OTHER),sorted(WORLD_CODES-known),NONMEMBER_COLOR))
    return groups



def expand_profiles(original, groups):
    profiles = dict(original)
    occupied = {v[0] for v in original.values()}
    by_code = {code: label for label, codes, _ in groups for code in codes}
    for code, item in WORLD.items():
        if code in occupied:
            continue
        name = item["name"]
        if code in MNNA:
            source = MNNA_SOURCE
        elif code in BRICS or code in BRICS_PARTNERS:
            source = BRICS_SOURCE
        else:
            source = sources_for(code)[0][1]
        label = by_code.get(code, tr(OTHER))
        if label == tr(OTHER):
            description = tr("This location has no separate UN General Assembly member-state vote in these records. No vote or alliance is imputed from another government.")
            distinction = tr("Country names and designations do not imply that the inhabitants share a political position.")
        else:
            description = tr("Map category: ") + label
            distinction = tr("The color indicates documented political cooperation or voting similarity, not a prophetic identity or proof of an alliance.")
        profiles[name] = (code, description, distinction, source)
    return profiles


def region_countries(profiles, region):
    if region == "All countries":
        # Preserve the original default profile (Russia) on initial load.
        return ["Russia"] + sorted((n for n in profiles if n != "Russia"), key=lambda n: tr(n).casefold())
    result = [n for n,v in profiles.items() if WORLD.get(v[0],{}).get("region") == region]
    return sorted(result, key=lambda n: tr(n).casefold())


def relationship_sources():
    st.markdown("**"+tr("Worldwide relationship coverage")+"**")
    st.caption(tr("All 193 UN members have voting evidence. The map covers 249 countries and territories, with separate country profiles for Africa and South America."))
    st.caption(tr("BRICS is a political and economic coordination forum, not a mutual-defence treaty. A US major non-NATO ally designation grants defense-cooperation benefits, not a security guarantee. The two categories can overlap."))
    st.caption(tr("These political classifications do not identify countries as the prophetic kings or their permanent allies."))
    st.markdown(" · ".join(f"[{tr(label)}]({url})" for label,url in [
        ("US Defense Security Cooperation Agency — major non-NATO allies", MNNA_SOURCE),
        ("BRICS official member and partner information", BRICS_SOURCE),
        ("NATO — relations with Colombia", COLOMBIA_SOURCE),
        ("Russia–Africa security agreements — March 2026 snapshot",FOI_SOURCE),
        ("U.S. Africa Command — State Partnership Program listing",AFRICOM_SOURCE),
        ("U.S. Southern Command — State Partnership Program",SOUTHCOM_SOURCE)]))


def country_relationship_details(code):
    entries = []
    if code in MNNA:
        entries.append(("US major non-NATO ally", MNNA_SOURCE))
    if code in BRICS:
        entries.append(("BRICS member", BRICS_SOURCE))
    if code in BRICS_PARTNERS:
        entries.append(("BRICS partner", BRICS_SOURCE))
    if code=="COL":
        entries.append(("NATO — relations with Colombia", COLOMBIA_SOURCE))
    entries.extend(sources_for(code))
    if entries:
        with st.expander(tr("Additional country relationship records")):
            st.caption(tr("Selected country and region may include more than one political relationship."))
            for label,url in entries:
                st.markdown(f"[{tr(label)}]({url})")
            st.caption(tr("Sources document selected relationships and similarities. A voting cluster is not a military alliance."))
