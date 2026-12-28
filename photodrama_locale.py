"""Display-only 1914 study translations; independent of canonical event IDs."""
import json
from functools import lru_cache
from pathlib import Path

@lru_cache(maxsize=1)
def catalog():
    return json.loads(Path(__file__).with_name("photodrama_translations.json").read_text(encoding="utf-8"))

def translate(text, locale, fallback=None):
    if not isinstance(text, str):
        return text
    if locale == "en":
        return text
    value = catalog().get(locale, {}).get(text)
    return value if value else (fallback(text) if fallback else text)
