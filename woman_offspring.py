"""Passage sequence for the woman and her offspring."""

from prophecy_reading import passage_sequence

PASSAGES = {
    "Genesis 3:15": (
        "Promise concerning the woman and offspring",
        "The promise describes hostility between the serpent and the woman and between their offspring.",
        "Notice the difference between the wound to the head and the wound to the heel.",
    ),
    "Galatians 3:16, 29": (
        "Christ and those belonging to him",
        "Paul identifies Christ as Abraham’s offspring and describes those belonging to Christ as heirs of the promise.",
        "Compare how Paul speaks about Christ in verse 16 and those who belong to Christ in verse 29.",
    ),
    "Revelation 12:1–17": (
        "Symbolic woman and opposition",
        "The vision depicts a woman, her child, and a dragon. It identifies the dragon as the original serpent and describes its opposition to the rest of her offspring.",
        "Compare the relationship between the serpent, the woman, and her offspring with Genesis 3:15.",
    ),
    "Revelation 20:1–10": (
        "Final defeat of Satan",
        "The vision describes Satan being bound, later released, and finally defeated.",
        "Compare the temporary restraint in verses 1–3 with the final outcome in verse 10.",
    ),
}


def woman_offspring_panel(art_path):
    passage_sequence(
        PASSAGES, art_path, key="woman_offspring_passage",
        art_caption="Artwork for the woman and offspring",
        note="The passages include symbolic scenes without assigned map locations.",
    )
