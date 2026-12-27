"""Compare Genesis and Hindu flood accounts without equating traditions or treating artwork as event evidence."""
from pathlib import Path
import streamlit as st
from network_language import translate as t

TEXT = "https://titus.uni-frankfurt.de/didact/idg/indi/sbbeispn.htm"
BL = "https://searcharchives.bl.uk/catalog/032-003453098"
MET = "https://www.metmuseum.org/art/collection/search/78267"
VAM = "https://collections.vam.ac.uk/item/O68636/vishnu-as-matsya-painting-unknown/"
ART_SOURCE = "https://commons.wikimedia.org/wiki/File:Matsya_and_Manu.jpg"
ART_IMAGE = Path(__file__).parent / "assets" / "study" / "matsya-and-manu-1840.jpg"

COMPARE = {
    "Warning": ("Jehovah warns Noah about the impending flood (Genesis 6:13–18).",
                "A fish warns Manu that a devastating flood is approaching (Śatapatha Brāhmaṇa 1.8.1.2–4).",
                "Vishnu, in the form of Matsya, warns the king about the coming flood (Bhāgavata Purāṇa, book 8)."),
    "Vessel": ("Noah constructs the Ark to God’s specifications (Genesis 6:14–16).",
               "Manu prepares a ship and ties it by a rope to the fish’s horn (Śatapatha Brāhmaṇa 1.8.1.4–5).",
               "The boat carries Manu and the seven sages, and Matsya tows it using the serpent Vasuki."),
    "Survivors": ("Noah, his wife, three sons and their wives survive with animals (Genesis 6:18–20; 7:13–16).",
                  "In the early version, Manu alone survives the deluge (Śatapatha Brāhmaṇa 1.8.1.6).",
                  "Later accounts describe Manu, the seven sages and preservation of living things or seeds."),
    "After the flood": ("The Ark rests in the mountains of Ararat, the waters recede and life resumes (Genesis 8–9).",
                       "The fish guides Manu to a northern mountain; Manu descends as the flood recedes (Śatapatha Brāhmaṇa 1.8.1.5–6).",
                       "In the later account the boat is preserved until Brahma resumes creation."),
    "Meaning": ("Genesis frames the Flood as divine judgment on human wickedness and describes a covenant (Genesis 6:5–13; 9:8–17).",
                "The Vedic narrative describes Manu’s rescue and subsequent ritual and renewal of life.",
                "Purāṇic versions connect the flood with cosmic cycles and Vishnu’s protective role."),
}

def flood_traditions(key):
    st.subheader(t("Flood traditions — Genesis, Manu and Matsya"))
    st.write(t("Hindu sacred literature preserves accounts of an all-encompassing deluge. An early Vedic version is found in the Śatapatha Brāhmaṇa 1.8.1; later Purāṇic versions describe Matsya, Vishnu’s fish avatar. Compare each version separately with Genesis 6–9."))
    aspect=st.selectbox(t("Compare a part of the flood narratives"),list(COMPARE),key=f"{key}_flood_aspect",format_func=t)
    for title,description in zip(("Genesis — Noah","Vedic account — Manu","Purāṇic account — Matsya"),COMPARE[aspect]):
        st.markdown("**"+t(title)+"**")
        st.write(t(description))
    st.link_button(t("Read Genesis 6"),"https://www.jw.org/en/library/bible/study-bible/books/genesis/6/")
    st.link_button(t("Read Genesis 8"),"https://www.jw.org/en/library/bible/study-bible/books/genesis/8/")
    st.link_button(t("Read the Vedic account — Goethe University Frankfurt, Eggeling translation (1882)"),TEXT)
    st.link_button(t("British Library — Purāṇic account and drawing (1740–50)"),BL)
    st.markdown("#### "+t("Historical depictions of Manu and Matsya"))
    st.image(str(ART_IMAGE),caption=t("Mewar painting, c. 1840, artist unknown: Manu and seven sages in a boat, with Matsya. Public-domain reproduction via Wikimedia Commons."),use_container_width=True)
    st.link_button(t("Artwork provenance and public-domain status"),ART_SOURCE)
    st.link_button(t("V&A — Vishnu as Matsya, c. 1860–70 (depicts Manu and the seven sages aboard a boat)"),VAM)
    st.link_button(t("Metropolitan Museum of Art — Matsya print, c. 1900–15"),MET)
    st.caption(t("The flood narratives are ancient literary traditions; the illustrated works linked here are much later, not ancient eyewitness depictions. Similar stories show shared narrative motifs, but do not independently establish a single historical worldwide flood, the date of a flood, or the location of Noah’s Ark. These Hindu texts are presented as comparative literature, not Scripture in the 66-book Witness canon."))

