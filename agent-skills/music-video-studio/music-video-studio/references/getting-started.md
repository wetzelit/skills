# Getting started

This skill set helps an AI (artificial intelligence) agent plan and make music videos, cinematic topic videos, narrated explainers, and edits of footage you already have. It checks the cut, the sound, and the faces before anything goes out.

House rules, spend, the test-clip rule, and H5 (posting) live in the `music-video-studio` skill (`SKILL.md`). Vendor setup lives in `video-vendor-setup`. Pipelines (music, cinematic, explainer, lyric packaging, on-screen text) live in `music-video-pipeline`, `cinematic-video-pipeline`, `explainer-video-pipeline`, `lyric-scansion` and `text-overlay-styles`. The lock sheet, edit checks, and audio checks live in `video-lock-sheet`, `video-edit-check` and `audio-check`. This file is the first conversation after you install the skills. Terms and acronyms: see the terms list at the top of the hub `SKILL.md`.

On first run, fetch the helper scripts from https://github.com/wetzelit/music-video-studio-helpers (`git clone https://github.com/wetzelit/music-video-studio-helpers.git`, or the zip at https://github.com/wetzelit/music-video-studio-helpers/archive/refs/heads/main.zip). After clone: `qa/` (gates.py, hair_lock.py, cuts.py, zoom_trend.py, adjacent_shots.py, face_track.py, hair_feat.py, lint_wording.py, validate.py (the common input check), probe_invalid.py (the invalid-input self-check), tolerances.json, models/), `scripts/flat-emotion-check.sh`, `audio/` (align_lyrics.py, generate_song-notes.md), `vendor/` (setup notes, vendors.example.yaml, capabilities.md, adapter-pattern.md, pricing-note.md), and requirements.txt and run_regression.py at the repo root. Some checks use those scripts plus free local tools (ffmpeg, Python). If a tool or named script is not set up, that check reports NOT RUN, never PASS.

## What to connect first

Connect these before the first paid job, one at a time:

1. A video or image generator account you already have (the one you want to make stills and clips with).
2. A music source: a song-vendor account, or a finished song you will hand over.

Optional later:

- A lip-sync vendor if you want a character to sing the words.
- ffmpeg and ffprobe.
- Python packages numpy, opencv-python, and mediapipe (installed only with your yes).
- MediaPipe's face landmarker model, downloaded from Google's official public storage (https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task) into `qa/models/face_landmarker.task` in the helpers repo, or any path you save as `face_model_path`.
- The helper scripts, from the helpers repo above.

## First-run walkthrough

The agent asks one question at a time, then writes the answers into a vendor profile and the project notes:

1. What to call you.
2. Which video or image vendor to use, and which you never want used.
3. Spend caps. Every cap starts at 0. Before any paid step the agent shows an estimate of the total and waits for your yes. The yes covers the shown estimate: the billed amount may be lower, and is never higher without a new yes.
4. A music source, if you have one.
5. Default format (for example 16:9 or 9:16).
6. Where to save finished files (conversation only, or a folder or page you name).

Then it checks that the tools and the free local checks are ready, including a first-run fetch of the helpers repo if it is not already on disk. A paid smoke test (the smallest unit, only to prove a vendor works) runs only if you say yes.

After setup, ask for a video. The first paid step on a job is always a short test clip you approve. For a song-driven video, a lyric package comes before any paste into a song vendor; you press Create unless you have set a different method and said yes for that song.

For the vendor questions in full, read the `video-vendor-setup` skill.

## What it will never do without your yes

- Spend: every cap starts at 0 (see hub spend rule).
- Post or upload: it never posts or uploads without your explicit yes on that exact post. If it cannot ask you and wait for the reply, it hands you the file and you do it yourself.
- Press Create on a song vendor (you press it, unless you have set a different method and said yes for that song).
- Change your vendor plan, sign up, or buy usage: it never does these, even with a yes; you do them in the vendor's app.
- Delete a song or video project: only with your explicit yes.

It will also never invent a spend cap, skip the test clip, or treat a plan as a finished video.
