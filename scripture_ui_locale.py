"""Scripture-specific navigation and atlas display labels.

Canonical research identifiers, references and dataset values stay unchanged.
Missing entries remain visibly incomplete: no fabricated translations, no
external translation services or silent replacement of language selection.
"""
import json
from pathlib import Path

CATALOG_PATH = Path(__file__).with_name("scripture_ui_translations.json")

def catalog():
    return json.loads(CATALOG_PATH.read_text(encoding="utf-8"))

def register(translations):
    """Merge into the shared network dictionary before widgets are rendered."""
    from globe_locale import catalog as globe_catalog
    merged = catalog()
    for language, labels in globe_catalog().items():
        merged.setdefault(language, {}).update(labels)
    for language, labels in merged.items():
        target = translations.get(language)
        if target is not None:
            for key, text in labels.items():
                if language == "en":
                    target.setdefault(key, text)
                else:
                    target[key] = text

def globe_labels(language, existing):
    """Apply exact locale terms; do not overwrite translations with English."""
    localized = catalog().get(language,{})
    return {key: localized.get(key, value) for key,value in existing.items()}
