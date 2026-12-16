"""
python manage.py build_audio [--force]

Creates, under MEDIA_ROOT/audio/:
    reading/NN-slug.mp3     each section read aloud
    explained/NN-slug.mp3   each section with word-by-word explanations
    notes_full.mp3          all sections, plain reading
    notes_explained.mp3     all sections, with explanations
    glossary.mp3            every term and its meaning
Needs internet (Microsoft Edge neural TTS via the edge-tts package).
"""

import asyncio
from pathlib import Path

import edge_tts
from django.conf import settings
from django.core.management.base import BaseCommand

from notes.audio import VOICE, explained_script, glossary_script, reading_script
from notes.content import SECTIONS


async def _speak(text, path, rate):
    await edge_tts.Communicate(text, VOICE, rate=rate).save(str(path))


def _concat(parts, target):
    with open(target, "wb") as out:
        for p in parts:
            out.write(Path(p).read_bytes())


class Command(BaseCommand):
    help = "Generate the Nepali audio versions of the notes."

    def add_arguments(self, parser):
        parser.add_argument("--force", action="store_true", help="Rebuild files that already exist")
        parser.add_argument("--rate", default="-5%", help="Speaking rate, e.g. -10%% or +0%%")

    def handle(self, *args, force=False, rate="-5%", **opts):
        root = Path(settings.MEDIA_ROOT) / "audio"
        (root / "reading").mkdir(parents=True, exist_ok=True)
        (root / "explained").mkdir(parents=True, exist_ok=True)

        jobs, reading_files, explained_files, already = [], [], [], set()
        for i, s in enumerate(SECTIONS, 1):
            name = f"{i:02d}-{s['slug']}.mp3"
            r, e = root / "reading" / name, root / "explained" / name
            jobs += [(reading_script(s), r), (explained_script(s, already), e)]
            reading_files.append(r)
            explained_files.append(e)
        jobs.append((glossary_script(), root / "glossary.mp3"))

        for text, path in jobs:
            if path.exists() and path.stat().st_size and not force:
                self.stdout.write(f"skip   {path.relative_to(root)}")
                continue
            for attempt in range(3):
                try:
                    asyncio.run(_speak(text, path, rate))
                    break
                except Exception as exc:  # network hiccups
                    if attempt == 2:
                        raise
                    self.stderr.write(f"retry  {path.name}: {exc}")
            self.stdout.write(f"wrote  {path.relative_to(root)}  ({path.stat().st_size // 1024} KB)")

        _concat(reading_files, root / "notes_full.mp3")
        _concat(explained_files, root / "notes_explained.mp3")
        self.stdout.write(self.style.SUCCESS("Done: notes_full.mp3, notes_explained.mp3, glossary.mp3"))
