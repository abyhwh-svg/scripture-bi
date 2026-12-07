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
Restored earth|Isaiah 11:6–9|Revelation 21:3–4|Future|Future restoration according to Jehovah's Witness interpretation."""

def messiah_panel():
    st.header("Jesus Christ — the promised Messiah")
    st.caption("Preliminary scriptural cross-reference catalog. Status follows Christian and Jehovah's Witness interpretation; not independent historical verification.")
    st.caption("Art direction: short neatly groomed dark hair, groomed beard, first-century Jewish clothing; no halos or crucifixes. Exact appearance is unknown (1 Corinthians 11:14–15).")
    df = pd.read_csv(StringIO(RECORDS), sep="|", names=["Expectation","Hebrew Scriptures","Greek Scriptures","Status","Context"])
    cols = st.columns(3)
    for col, status in zip(cols, ["Fulfilled","Continuing","Future"]):
        col.metric(status, int((df.Status == status).sum()))
    choice = st.selectbox("Fulfillment status", ["All","Fulfilled","Continuing","Future"], key="messiah_status")
    rows = df if choice == "All" else df[df.Status == choice]
    for _, r in rows.iterrows():
        mark = {"Fulfilled":"✓","Continuing":"◷","Future":"○"}[r.Status]
        with st.expander(mark + " " + r.Expectation):
            st.markdown("**Hebrew Scriptures:** " + r["Hebrew Scriptures"])
            st.markdown("**Christian Greek Scriptures:** " + r["Greek Scriptures"])
            st.write(r.Context)
            st.caption(r.Status)
    st.download_button("Download Messiah research CSV", df.to_csv(index=False), "messiah_research.csv", "text/csv", key="messiah_csv")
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
    st.link_button("Study Bible source collection", "https://www.jw.org/en/library/bible/study-bible/")
