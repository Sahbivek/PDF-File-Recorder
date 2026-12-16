import json
from pathlib import Path

from django.conf import settings
from django.http import Http404, JsonResponse
from django.shortcuts import render

from .audio import section_terms
from .content import SECTIONS, get_section, parse_body
from .glossary import GLOSSARY


def _audio(rel):
    """MEDIA URL of an audio file if it has been generated, else None."""
    path = Path(settings.MEDIA_ROOT) / "audio" / rel
    return settings.AUDIO_URL + "audio/" + rel if path.exists() else None


def _with_audio(i, s):
    name = f"{i:02d}-{s['slug']}.mp3"
    return {**s, "num": i, "reading": _audio(f"reading/{name}"), "explained": _audio(f"explained/{name}")}


def index(request):
    return render(request, "notes/index.html", {
        "sections": [_with_audio(i, s) for i, s in enumerate(SECTIONS, 1)],
        "full": _audio("notes_full.mp3"),
        "explained": _audio("notes_explained.mp3"),
        "glossary_audio": _audio("glossary.mp3"),
        "term_count": len(GLOSSARY),
    })


def section(request, slug):
    s = get_section(slug)
    if not s:
        raise Http404
    i = SECTIONS.index(s) + 1
    return render(request, "notes/section.html", {
        "s": _with_audio(i, s),
        "blocks": parse_body(s["body"]),
        "terms": section_terms()[slug],
        "prev": SECTIONS[i - 2] if i > 1 else None,
        "next": SECTIONS[i] if i < len(SECTIONS) else None,
    })


def glossary(request):
    code = "GLOSSARY = " + json.dumps(GLOSSARY, ensure_ascii=False, indent=4)
    return render(request, "notes/glossary.html", {
        "glossary": GLOSSARY,
        "code": code,
        "glossary_audio": _audio("glossary.mp3"),
    })


def glossary_json(request):
    resp = JsonResponse(GLOSSARY, safe=False, json_dumps_params={"ensure_ascii": False, "indent": 2})
    resp["Content-Disposition"] = 'attachment; filename="glossary.json"'
    return resp
