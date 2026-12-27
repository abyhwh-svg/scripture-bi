from view_only import view_chart
from network_language import translate as t
import plotly.graph_objects as go
import pandas as pd
import streamlit as st
from io import StringIO

RECORDS = """Offspring of the woman|Genesis 3:15|Galatians 4:4; Hebrews 2:14; Revelation 20:10|Continuing|The promised offspring and final defeat of Satan.
Abraham's offspring|Genesis 22:18|Galatians 3:16; Matthew 1:1|Fulfilled|Paul identifies Christ as the offspring.
Judah's tribe|Genesis 49:10|Hebrews 7:14|Fulfilled|Jesus descended from Judah.
David's heir|2 Samuel 7:12–16|Luke 1:32–33|Fulfilled|Gabriel announces Davidic kingship.
Bethlehem|Micah 5:2|Matthew 2:1–6|Fulfilled|Matthew connects the birthplace to prophecy.
Virgin birth|Isaiah 7:14|Matthew 1:22–23|Fulfilled|Matthew explicitly applies the passage.
Preparing the way|Isaiah 40:3; Malachi 3:1|Matthew 3:1–3; 11:10|Fulfilled|John the Baptist prepares the way.
Messiah's appearance|Daniel 9:25|Luke 3:1–23|Fulfilled|Chronological connection according to Jehovah's Witness interpretation.
Galilee ministry|Isaiah 9:1–2|Matthew 4:12–16|Fulfilled|Matthew explicitly connects the ministry.
Healing|Isaiah 35:5–6|Matthew 11:4–5|Fulfilled|Jesus points to his works.
Good news|Isaiah 61:1–2|Luke 4:16–21|Fulfilled|Jesus explicitly applies the passage.
Illustrations|Psalm 78:2|Matthew 13:34–35|Fulfilled|Matthew identifies the connection.
Entry into Jerusalem|Zechariah 9:9|Matthew 21:4–9|Fulfilled|Entry on a donkey.
Betrayal|Psalm 41:9|John 13:18–26|Fulfilled|Jesus quotes the psalm.
Thirty silver pieces|Zechariah 11:12–13|Matthew 26:14–16; 27:3–10|Fulfilled|Textual parallel; Matthew names Jeremiah in his fulfillment formula.
Silence before accusers|Isaiah 53:7|Matthew 27:12–14|Fulfilled|Narrative parallel.
Suffering for sins|Isaiah 53:4–5|1 Peter 2:24–25|Fulfilled|Peter applies suffering imagery.
Garments divided|Psalm 22:18|John 19:23–24|Fulfilled|John explicitly identifies fulfillment.
Unbroken bones|Psalm 34:20; Exodus 12:46|John 19:33–36|Fulfilled|John identifies scriptural fulfillment.
Pierced|Zechariah 12:10|John 19:34–37|Fulfilled|John quotes the passage.
Buried with the rich|Isaiah 53:9|Matthew 27:57–60|Fulfilled|Burial in Joseph's tomb.
Resurrection|Psalm 16:10|Acts 2:25–32|Fulfilled|Peter applies the psalm to Christ.
Exaltation|Psalm 110:1|Acts 2:33–36|Fulfilled|Peter applies the psalm.
High priest|Psalm 110:4|Hebrews 7:15–25|Continuing|Priesthood like Melchizedek.
Kingdom authority|Daniel 7:13–14|Revelation 11:15|Continuing|Kingdom application according to Jehovah's Witness interpretation.
End of human rulership|Daniel 2:44|Revelation 19:11–21|Future|Future prophetic application.
Restored earth|Isaiah 11:6–9|Revelation 21:3–4|Future|Future restoration according to Jehovah's Witness interpretation.
Called out of Egypt|Hosea 11:1|Matthew 2:14–15|Fulfilled|Matthew applies Israel's earlier history typologically to Jesus.
Children mourned|Jeremiah 31:15|Matthew 2:16–18|Fulfilled|Matthew applies Rachel's lament to the events around Bethlehem.
Zeal for God's house|Psalm 69:9|John 2:13–17|Fulfilled|Disciples recall the psalm.
Rejected stone|Psalm 118:22–23|Matthew 21:42; Acts 4:11|Fulfilled|Jesus and Peter apply the stone imagery.
Hated without cause|Psalm 35:19; 69:4|John 15:25|Fulfilled|Jesus identifies the scriptural connection.
Shepherd struck|Zechariah 13:7|Matthew 26:31, 56|Fulfilled|Jesus applies the passage to the scattering of disciples.
Numbered with transgressors|Isaiah 53:12|Luke 22:37|Fulfilled|Jesus explicitly applies the passage.
Offered sour wine|Psalm 69:21|John 19:28–30|Fulfilled|Narrative and scriptural parallel.
Light to nations|Isaiah 49:6|Luke 2:29–32; Acts 13:47|Continuing|Simeon applies light imagery to Jesus; Acts also applies the commission to preaching.
Prophet like Moses|Deuteronomy 18:15–19|Acts 3:20–23|Fulfilled|Peter identifies the promised prophet.
Gentiles hope in him|Isaiah 11:10|Romans 15:12|Continuing|Paul quotes Isaiah concerning hope among nations."""

METADATA = """Offspring of the woman|Promise and restoration|Not mapped|Moses|Paul; John
Abraham's offspring|Lineage|Not mapped|Moses|Paul; Matthew
Judah's tribe|Lineage|Not mapped|Moses|Paul (traditional attribution)
David's heir|Birth and childhood|Nazareth|Samuel tradition; attribution uncertain|Luke
Bethlehem|Birth and childhood|Bethlehem|Micah|Matthew
Virgin birth|Birth and childhood|Not mapped|Isaiah|Matthew
Preparing the way|Ministry|Jordan region|Isaiah; Malachi|Matthew
Messiah's appearance|Ministry|Jordan region|Daniel|Luke
Galilee ministry|Ministry|Galilee|Isaiah|Matthew
Healing|Ministry|Not mapped|Isaiah|Matthew
Good news|Ministry|Nazareth|Isaiah|Luke
Illustrations|Ministry|Galilee|Asaph (Psalm heading)|Matthew
Entry into Jerusalem|Final week|Jerusalem|Zechariah|Matthew
Betrayal|Final week|Jerusalem|David (Psalm heading)|John
Thirty silver pieces|Final week|Jerusalem|Zechariah|Matthew
Silence before accusers|Final week|Jerusalem|Isaiah|Matthew
Suffering for sins|Final week|Jerusalem|Isaiah|Peter
Garments divided|Final week|Jerusalem|David (Psalm heading)|John
Unbroken bones|Final week|Jerusalem|David (Psalm heading); Moses|John
Pierced|Final week|Jerusalem|Zechariah|John
Buried with the rich|Final week|Jerusalem|Isaiah|Matthew
Resurrection|Resurrection and exaltation|Jerusalem|David (Psalm heading)|Luke
Exaltation|Resurrection and exaltation|Not mapped|David (Psalm heading)|Luke
High priest|Heavenly responsibility|Not mapped|David (Psalm heading)|Paul (traditional attribution)
Kingdom authority|Heavenly responsibility|Not mapped|Daniel|John
End of human rulership|Future restoration|Not mapped|Daniel|John
Restored earth|Future restoration|Not mapped|Isaiah|John
Called out of Egypt|Birth and childhood|Egypt|Hosea|Matthew
Children mourned|Birth and childhood|Bethlehem|Jeremiah|Matthew
Zeal for God's house|Ministry|Jerusalem|David (Psalm heading)|John
Rejected stone|Ministry|Jerusalem|Unknown psalmist|Matthew; Luke
Hated without cause|Final week|Jerusalem|David (Psalm headings)|John
Shepherd struck|Final week|Jerusalem|Zechariah|Matthew
Numbered with transgressors|Final week|Jerusalem|Isaiah|Luke
Offered sour wine|Final week|Jerusalem|David (Psalm heading)|John
Light to nations|Heavenly responsibility|Not mapped|Isaiah|Luke
Prophet like Moses|Ministry|Not mapped|Moses|Luke
Gentiles hope in him|Heavenly responsibility|Not mapped|Isaiah|Paul"""

EVENTS = """2 BCE|Birth and childhood|Birth in Bethlehem|Matthew 2:1–6; Luke 2:1–7|Bethlehem
Early childhood|Birth and childhood|Flight to Egypt and return|Matthew 2:13–23|Egypt
c. 12 CE|Birth and childhood|Jesus at the temple aged twelve|Luke 2:41–50|Jerusalem
29 CE|Ministry|Baptism and anointing|Matthew 3:13–17; Luke 3:21–23|Jordan region
30 CE|Ministry|Temple cleansing|John 2:13–22|Jerusalem
Ministry period|Ministry|Reading Isaiah in Nazareth|Luke 4:16–21|Nazareth
Ministry period|Ministry|Teaching and healing in Galilee|Matthew 4:12–25|Galilee
33 CE, Nisan 9|Final week|Entry into Jerusalem|Matthew 21:1–11; John 12:12–15|Jerusalem
33 CE, Nisan 14|Final week|Final meal, arrest, trial and death|Matthew 26–27; John 18–19|Jerusalem
33 CE, Nisan 16|Resurrection and exaltation|Resurrection|Matthew 28:1–10; John 20:1–18|Jerusalem
33 CE, forty days after resurrection|Resurrection and exaltation|Ascension|Acts 1:3–12|Mount of Olives"""

EVIDENCE = """Offspring of the woman|Prophetic synthesis|Not a single earthly event
Abraham's offspring|Explicit apostolic identification|Lineage testimony
Judah's tribe|Genealogical connection|Lineage testimony
David's heir|Explicit narrative connection|Gabriel's announcement
Bethlehem|Explicit fulfillment|Birth in Bethlehem
Virgin birth|Explicit fulfillment|Birth in Bethlehem
Preparing the way|Explicit fulfillment|John's preparatory ministry
Messiah's appearance|Chronological interpretation|Baptism and anointing
Galilee ministry|Explicit fulfillment|Teaching and healing in Galilee
Healing|Narrative parallel|Teaching and healing in Galilee
Good news|Explicit self-application|Reading Isaiah in Nazareth
Illustrations|Explicit fulfillment|Teaching and healing in Galilee
Entry into Jerusalem|Explicit fulfillment|Entry into Jerusalem
Betrayal|Explicit self-application|Final meal, arrest, trial and death
Thirty silver pieces|Textual parallel|Final meal, arrest, trial and death
Silence before accusers|Narrative parallel|Final meal, arrest, trial and death
Suffering for sins|Apostolic application|Final meal, arrest, trial and death
Garments divided|Explicit fulfillment|Final meal, arrest, trial and death
Unbroken bones|Explicit fulfillment|Final meal, arrest, trial and death
Pierced|Explicit fulfillment|Final meal, arrest, trial and death
Buried with the rich|Narrative parallel|Burial
Resurrection|Explicit apostolic identification|Resurrection
Exaltation|Explicit apostolic identification|Heavenly exaltation
High priest|Explicit apostolic identification|Continuing priesthood
Kingdom authority|Prophetic synthesis|Heavenly kingship
End of human rulership|Prophetic synthesis|Future
Restored earth|Prophetic synthesis|Future
Called out of Egypt|Explicit typological application|Flight to Egypt and return
Children mourned|Explicit typological application|Children killed near Bethlehem
Zeal for God's house|Explicit narrative connection|Temple cleansing
Rejected stone|Explicit self-application|Temple teaching
Hated without cause|Explicit self-application|Final meal, arrest, trial and death
Shepherd struck|Explicit self-application|Final meal, arrest, trial and death
Numbered with transgressors|Explicit self-application|Final meal, arrest, trial and death
Offered sour wine|Narrative parallel|Final meal, arrest, trial and death
Light to nations|Prophetic synthesis|Simeon's testimony and later preaching
Prophet like Moses|Explicit apostolic identification|Peter's testimony
Gentiles hope in him|Explicit apostolic identification|Paul's testimony"""

def display_writers(value):
    localized=t(value)
    return localized if localized != value else "; ".join(t(part.strip()) for part in value.split(";"))


def messiah_prophecy_explorer(rows):
    places = {
        "Nazareth": (32.70, 35.30), "Bethlehem": (31.70, 35.20),
        "Jordan region": (31.84, 35.55), "Galilee": (32.85, 35.55),
        "Jerusalem": (31.78, 35.23), "Egypt": (30.0, 31.0),
    }
    if rows.empty:
        st.info(t("No prophecy connections match the current filters."))
        return

    entries = rows.set_index("Expectation")
    overview = "All matching expectations"
    options = [overview, *entries.index]
    key = "messiah_expectation"
    if st.session_state.get(key) not in options:
        st.session_state[key] = overview
    expectation = st.selectbox(t("Explore a prophecy"), options, key=key, format_func=t)
    selected = entries.loc[expectation] if expectation != overview else None
    region = selected["Event region"] if selected is not None else None

    references, map_column = st.columns([1, 1], gap="large")
    with references:
        if selected is None:
            st.write(t("{count} prophecy connections match the current filters.").format(count=len(rows)))
        else:
            st.subheader(t(expectation))
            st.markdown("**"+t("Hebrew Scriptures")+"**")
            st.write(selected["Hebrew Scriptures"])
            st.markdown("**"+t("Christian Greek Scriptures")+"**")
            st.write(selected["Greek Scriptures"])
            st.write(t(selected["Context"]))
            st.caption(f'{t(selected["Status"])} · {t(selected["Evidence type"])}')
            st.write(t("Specific event or testimony")+": "+t(selected["Specific event"]))
            with st.expander(t("Writers and book completion")):
                st.write(t(selected["Stage"]))
                st.write(f'{display_writers(selected["Hebrew writer"])} → {display_writers(selected["Greek writer"])}')
                st.write(t("Hebrew book completion")+": "+selected["Hebrew book completion"])
                st.write(t("Greek book completion")+": "+selected["Greek book completion"])
                st.caption(t("Book completion dates can differ from the dates of individual prophecies."))

    with map_column:
        if selected is not None and region not in places:
            st.info(t("This entry has no mapped historical location."))
        else:
            counts = rows["Event region"].value_counts()
            mapped = [name for name in counts.index if name in places]
            if not mapped:
                st.info(t("The current filters contain no mapped historical locations."))
                return
            context = [name for name in mapped if name != region]
            fig = go.Figure(go.Scattergeo(
                lat=[places[name][0] for name in context],
                lon=[places[name][1] for name in context],
                text=[t("{name}: {count} connections").format(name=t(name),count=counts[name]) for name in context],
                mode="markers",
                marker=dict(
                    size=[8 + min(int(counts[name]), 12) for name in context],
                    color="#a47834",
                    line=dict(color="#fff2c4", width=1.5),
                ),
                hovertemplate="%{text}<extra></extra>",
            ))
            # Draw the selected point last so close regional markers cannot cover it.
            if region in places:
                lat, lon = places[region]
                fig.add_trace(go.Scattergeo(
                    lat=[lat], lon=[lon], text=[t(region)], mode="markers+text",
                    textposition="top center",
                    marker=dict(size=24, color="#ffe294", line=dict(color="#fff2c4", width=2)),
                    hovertemplate="%{text}<extra>"+t("Selected region")+"</extra>", showlegend=False,
                ))
                st.markdown("**"+t("Historical region")+" · "+t(region)+"**")
            else:
                lat, lon = 30, 35
                st.markdown("**"+t("Historical regions")+"**")
            fig.update_geos(
                projection_type="orthographic", projection_rotation=dict(lon=lon, lat=lat),
                showland=True, showocean=True,
            )
            fig.update_layout(height=420, margin=dict(l=0, r=0, t=0, b=0),
                              showlegend=False, uirevision=expectation)
            view_chart(fig, use_container_width=True, key="messiah_globe")
            st.caption(t("Markers identify approximate regions. Egypt and Jordan indicate broad areas."))


def messiah_panel():
    st.header(t("Jesus Christ — the promised Messiah"))
    st.caption(t("Preliminary scriptural cross-reference catalog. Status follows Christian and Jehovah's Witness interpretation; not independent historical verification."))
    st.caption(t("Art direction: short neatly groomed dark hair, groomed beard, first-century Jewish clothing; no halos or crucifixes. Exact appearance is unknown (1 Corinthians 11:14–15)."))
    df = pd.read_csv(StringIO(RECORDS), sep="|", names=["Expectation","Hebrew Scriptures","Greek Scriptures","Status","Context"])
    meta = pd.read_csv(StringIO(METADATA), sep="|", names=["Expectation","Stage","Event region","Hebrew writer","Greek writer"])
    df = df.merge(meta, on="Expectation", validate="one_to_one")
    evidence = pd.read_csv(StringIO(EVIDENCE), sep="|", names=["Expectation","Evidence type","Specific event"])
    df = df.merge(evidence, on="Expectation", validate="one_to_one")
    book_dates = {"Genesis":"1513 BCE","Exodus":"1512 BCE","Deuteronomy":"1473 BCE","2 Samuel":"c. 1040 BCE","Psalm":"c. 460 BCE (collection completion)","Isaiah":"after 732 BCE","Jeremiah":"580 BCE","Daniel":"c. 536 BCE","Hosea":"after 745 BCE","Micah":"before 717 BCE","Zechariah":"518 BCE","Malachi":"after 443 BCE"}
    testimony_dates = {"Matthew":"c. 41 CE","Mark":"c. 60–65 CE","Luke":"c. 56–58 CE","John":"c. 98 CE","Acts":"c. 61 CE","Romans":"c. 56 CE","Galatians":"c. 50–52 CE","Hebrews":"c. 61 CE","1 Peter":"c. 62–64 CE","Revelation":"c. 96 CE"}
    def dates_for(refs, dates):
        return "; ".join(book + ": " + date for book,date in dates.items() if any(ref.strip().startswith(book+" ") for ref in refs.split(";")))
    df["Hebrew book completion"] = df["Hebrew Scriptures"].map(lambda refs: dates_for(refs,book_dates))
    df["Greek book completion"] = df["Greek Scriptures"].map(lambda refs: dates_for(refs,testimony_dates))
    df.loc[df.Expectation == "David's heir","Hebrew writer"] = "Gad; Nathan (NWT book attribution)"
    st.caption(t("Evidence types distinguish explicit biblical applications from parallels and interpretive synthesis. They do not indicate independent archaeological confirmation."))
    st.caption(t("Writer attributions follow traditional Bible book attributions where indicated. Regions are approximate event locations, not writing locations."))
    cols = st.columns(3)
    for col, status in zip(cols, ["Fulfilled","Continuing","Future"]):
        col.metric(t(status), int((df.Status == status).sum()))
    choice = st.selectbox(t("Fulfillment status"), ["All","Fulfilled","Continuing","Future"], key="messiah_status", format_func=t)
    rows = df if choice == "All" else df[df.Status == choice]
    stage = st.selectbox(t("Historical stage"), ["All"] + list(df.Stage.unique()), key="messiah_stage", format_func=t)
    if stage != "All":
        rows = rows[rows.Stage == stage]
    evidence_type = st.selectbox(t("Evidence type"), ["All"] + sorted(df["Evidence type"].unique()), key="messiah_evidence", format_func=t)
    if evidence_type != "All":
        rows = rows[rows["Evidence type"] == evidence_type]
    messiah_prophecy_explorer(rows)
    events = pd.read_csv(StringIO(EVENTS), sep="|", names=["Date","Stage","Event","Scriptures","Region"])
    events = events[events.Stage.isin(rows.Stage.unique())]
    st.markdown("**Chronology of Christ's earthly life**")
    st.caption("Preliminary chronology follows Jehovah's Witness dating conventions. Exact dates and appendix references await source audit. Sequence spacing is not proportional to elapsed time.")
    if not events.empty:
        fig_time = go.Figure(go.Scatter(x=list(range(len(events))), y=[0]*len(events), mode="lines+markers", text=events.Event, customdata=events[["Date","Scriptures","Region"]].values, hovertemplate="%{text}<br>%{customdata[0]}<br>%{customdata[1]}<br>%{customdata[2]}<extra></extra>", marker=dict(size=12,color="#d4af37")))
        fig_time.update_xaxes(tickmode="array",tickvals=list(range(len(events))),ticktext=events.Date.tolist(),tickangle=-35)
        fig_time.update_yaxes(visible=False)
        fig_time.update_layout(height=260,margin=dict(l=10,r=10,t=10,b=100))
        view_chart(fig_time,use_container_width=True,key="messiah_chronology")
        event = st.selectbox("Explore an event",events.Event.tolist(),key="messiah_event")
        selected_event = events[events.Event == event].iloc[0]
        st.write(selected_event.Date + " — " + selected_event.Region)
        st.write(selected_event.Scriptures)
        st.caption("Directly linked expectations for this event:")
        linked = rows[rows["Specific event"] == event]
        if linked.empty:
            st.caption("No specific fulfillment link in the current selection.")
        else:
            st.dataframe(linked[["Expectation","Hebrew Scriptures","Greek Scriptures","Evidence type","Status"]],hide_index=True,use_container_width=True)
    else:
        st.info("No earthly events in the selected stage.")
    with st.expander("Gospel writing chronology — separate from event dates"):
        st.table(pd.DataFrame([["Matthew","c. 41 CE"],["Mark","c. 60–65 CE"],["Luke","c. 56–58 CE"],["John","c. 98 CE"]],columns=["Account","Approximate completion"]))
        st.caption("Preliminary dates following NWT book-table conventions; exact source comparison pending.")
    with st.expander("Compare book completion with earthly fulfillment"):
        st.caption("Elapsed years from book completion, not original prophecy. No year zero.")
        st.table(pd.DataFrame([["Micah","before 717 BCE","2 BCE","more than 715 years"],["Daniel","c. 536 BCE","29 CE","about 564 years"],["Zechariah","518 BCE","33 CE","550 years"]],columns=["Book","Completion","Selected event year","Elapsed interval"]))
        st.link_button("Official Bible book table","https://wol.jw.org/en/wol/d/r1/lp-e/1001070071")
    st.subheader("Christ's existence and responsibilities")
    for title, refs in [
        ("Prehuman existence","John 1:1–3; Colossians 1:15–17; John 17:5"),
        ("Promised offspring","Genesis 3:15; Galatians 3:16"),
        ("Earthly ministry and ransom","Luke 3:21–23; Matthew 20:28"),
        ("Resurrection and exaltation","Acts 2:32–36"),
        ("Heavenly authority","Daniel 7:13–14; Revelation 12:7–10"),
        ("Restoration and return of Kingdom authority","Revelation 21:3–4; 1 Corinthians 15:24–28")]:
        with st.expander(title):
            st.write(refs)
    from word_study import word_study
    word_study("messiah")
    from revelation_speakers import revelation_study
    with st.expander(t("Revelation — speakers and titles"), expanded=False):
        revelation_study("messiah_revelation",initial=1)
    with st.expander("Manuscripts and historical evidence"):
        from pathlib import Path
        sources = pd.read_csv(Path(__file__).with_name("historical_sources.csv"), keep_default_na=False)
        selected_sources = sources[sources["name"].isin(["Great Isaiah Scroll (1QIsaᵃ)","Tacitus","Josephus","Codex Vaticanus","Codex Sinaiticus"])]
        st.caption("Existing Scripture historical-source catalog. Research links are starting points; source verification remains pending.")
        for _, source in selected_sources.iterrows():
            st.markdown("**" + source["name"] + " — " + source["record"] + "**")
            st.write(source["date"] + " | " + source["location"])
            st.write(source["evidence_and_limits"])
            if source["name"] == "Great Isaiah Scroll (1QIsaᵃ)":
                st.write("Related Messiah passages: Isaiah 7:14; 9:1–2; 35:5–6; 53; 61:1–2. This pre-Christian copy establishes textual antiquity, not the fulfillment of these passages.")
            st.link_button("Research source: " + source["name"] + " — " + source["record"],source["research_portal"])
        st.markdown("**Additional archaeological research leads**")
        leads = pd.DataFrame([
            ["Pilate inscription","Caesarea Maritima","Luke 3:1; John 19:1–16","Attests Pontius Pilate and his office; not a record of Jesus' trial."],
            ["Pool of Siloam","Jerusalem","John 9:1–11","Historical setting of the account; not evidence of the healing itself."],
            ["Caiaphas ossuary","Jerusalem","Matthew 26:57","Possible identification with the high priest's family; identification is not certain."],
            ["Josephus, Antiquities 20.9.1","Literary testimony","Galatians 1:19","Mentions James, brother of Jesus called Christ; later testimony."],
            ["Josephus, Antiquities 18.3.3","Literary testimony","Jesus' ministry and death","Surviving wording contains disputed Christian additions; original wording debated."]
        ],columns=["Research lead","Setting","Related passage","Evidence limits"])
        st.dataframe(leads,hide_index=True,use_container_width=True)
        st.caption("Additional leads are provisional and have not yet been checked against primary publications.")
    st.link_button("Study Bible source collection", "https://www.jw.org/en/library/bible/study-bible/")
