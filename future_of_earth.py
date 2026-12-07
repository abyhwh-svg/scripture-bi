"""Reading sequence on Kingdom rule and restoration."""

from prophecy_reading import passage_sequence

PASSAGES = {
    "Daniel 2:44": (
        "A kingdom that will stand forever",
        "Daniel describes a kingdom set up by God that replaces the other kingdoms and endures forever.",
        "Notice who establishes the Kingdom and how its future differs from the kingdoms it replaces.",
    ),
    "Psalm 37:29": (
        "The righteous live on the earth",
        "The psalm describes the righteous inheriting the earth and living on it forever.",
        "Compare who inherits the earth in verse 29 with the description in verse 11.",
    ),
    "Revelation 21:3–4": (
        "Death and suffering removed",
        "The vision describes God dwelling with mankind and bringing an end to death, mourning, outcry, and pain.",
        "Notice how the vision moves from God’s presence in verse 3 to the changes people experience in verse 4.",
    ),
}


def future_of_earth_panel(art_path):
    passage_sequence(
        PASSAGES, art_path, key="future_of_earth_passage",
        art_caption="Illustration of a restored earth",
    )
