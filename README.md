# कार्यालय व्यवस्थापन: Audio Notes (Django)

Audio version of the handwritten Nepali notes `1000071877 (1).pdf` (20 pages, Office Management).

## What is here

| Path | What |
|---|---|
| `notes/content.py` | Full transcription of the PDF, split into 13 sections |
| `notes/glossary.py` | Word explanations (शब्दार्थ) for every key term, as Python code |
| `notes/audio.py` | Builds the spoken scripts (plain, with explanations, glossary) |
| `notes/management/commands/build_audio.py` | `python manage.py build_audio` makes the MP3s |
| `media/audio/notes_full.mp3` | Audio 1: whole notes read aloud |
| `media/audio/notes_explained.mp3` | Audio 2: notes read with each term explained after the line it appears in |
| `media/audio/glossary.mp3` | Audio 3: every term and its meaning |
| `media/audio/reading/`, `media/audio/explained/` | The same, one file per section |

## Run

```
pip install -r requirements.txt
python manage.py build_audio        # only needed if media/audio is empty (needs internet)
python manage.py runserver
```

Open http://127.0.0.1:8000/ for the players, `/section/<slug>/` for each section's text and terms,
`/glossary/` for the word explanations in code format, and `/glossary.json` to download them.

Voice: `ne-NP-HemkalaNeural` (Microsoft Edge TTS). `python manage.py build_audio --force --rate=-10%` rebuilds slower.

## Git

At the starting phase

git init 

For every time in the new change
git add .
git commit -m "comment or message"
git branch
git push origin <branch name>
