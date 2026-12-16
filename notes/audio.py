"""Builds the spoken scripts (plain reading, reading with word explanations, glossary)."""

from .content import SECTIONS, parse_body, section_speech
from .glossary import GLOSSARY, terms_in

VOICE = "ne-NP-HemkalaNeural"  # Nepali female neural voice (Microsoft Edge TTS)


def _sentence(text):
    text = text.strip()
    return text if text.endswith(("।", ",", ":", "?", "!")) else text + "।"


def reading_script(section):
    """Section read as written."""
    return section_speech(section)


def explained_script(section, already):
    """Section read block by block; after each block, the new terms in it are explained.

    `already` is a set of words explained in earlier sections; it is updated in place.
    """
    parts = [f"{section['title']}।", section["question"]]
    for _kind, text in parse_body(section["body"]):
        parts.append(_sentence(text))
        new_terms = terms_in(text, already)
        if new_terms:
            parts.append("शब्दार्थ।")
            for g in new_terms:
                parts.append(f"{g['word']}: यसको अर्थ हो, {g['meaning']}।")
                already.add(g["word"])
    return "\n".join(parts)


def glossary_script():
    parts = ["कार्यालय व्यवस्थापन: सम्पूर्ण शब्दार्थ संग्रह।"]
    for i, g in enumerate(GLOSSARY, 1):
        parts.append(f"{i}. {g['word']}: {g['meaning']}।")
    return "\n".join(parts)


def section_terms():
    """{slug: [glossary entries first explained in that section]} in reading order."""
    already, out = set(), {}
    for s in SECTIONS:
        terms = terms_in(s["title"] + "\n" + s["question"] + "\n" + s["body"], already)
        out[s["slug"]] = terms
        already.update(g["word"] for g in terms)
    return out
