---
name: music-video-getting-started
description: "Use on first run after installing the Music Video Studio skills: what the skill set does, which accounts to connect, the first-run walkthrough, and what it will never do without the user's yes. Not for planning one video (use a pipeline skill) and not for changing an already-saved vendor profile (use video-vendor-setup)."
license: MIT
metadata:
  suite: music-video-studio
  version: "1.0.0"
---

# Music video getting started

> Part of the Music Video Studio skill set. The hub is the `music-video-studio` skill: its house rules H1 to H8, spend rule and posting rule (H5) apply here. "Hub spend rule" and "hub H5" below mean those sections of the hub. Helper scripts (the `qa/` and `scripts/` files named in these skills) are in the helpers repo: https://github.com/wetzelit/music-video-studio-helpers . If a named script cannot be run, that check is NOT RUN, never PASS.

This skill set helps an AI (artificial intelligence) agent plan and make music videos, cinematic topic videos, narrated explainers, and edits of footage the user already has. It checks the cut, the sound, and the faces before anything goes out.

House rules, spend, the test-clip rule, and H5 (posting) live in the `music-video-studio` skill. Vendor setup lives in `video-vendor-setup`. This skill is the first conversation after the skills are installed. A copy of the same walkthrough also lives at `music-video-studio/references/getting-started.md` in this repository; if the two ever disagree, the hub and that reference win, and this skill should be updated to match.

## Terms used in this skill

- AI: artificial intelligence.
- H5: the posting rule in the `music-video-studio` hub.
- QA: quality assurance.

## What to connect first

Connect these before the first paid job, one at a time:

1. A video or image generator account the user already has (the one they want to make stills and clips with).
2. A music source: a song-vendor account, or a finished song they will hand over.

Optional later:

- A lip-sync vendor if the user wants a character to sing the words.
- ffmpeg and ffprobe (free local media tools).
- Python packages the helpers repo lists, installed only with the user's yes.
- The helper scripts, from the helpers repo linked above.

## First-run walkthrough

The agent asks one question at a time, then writes the answers into a vendor profile and the project notes:

1. What to call the user.
2. Which video or image vendor to use, and which the user never wants used.
3. Spend caps. Every cap starts at 0. Before any paid step the agent shows an estimate of the total and waits for the user's yes. The yes covers the shown estimate: the billed amount may be lower, and is never higher without a new yes.
4. A music source, if the user has one.
5. Default format (for example 16:9 or 9:16).
6. Where to save finished files (conversation only, or a folder or page the user names).

Then it checks that the tools and the free local checks are ready, including a first-run fetch of the helpers repo if it is not already on disk. A paid smoke test (the smallest unit, only to prove a vendor works) runs only if the user says yes.

After setup, the user can ask for a video. The first paid step on a job is always a short test clip the user approves. For a song-driven video, a lyric package comes before any paste into a song vendor; the user confirms generation in the song vendor (they press the vendor's own create or generate control) unless they have set a different method and said yes for that song.

For the vendor questions in full, read the `video-vendor-setup` skill. If a prompt names `video-bot`, that skill routes the job and then points here for the first conversation.

## What it will never do without the user's yes

- Spend: every cap starts at 0 (see hub spend rule).
- Post or upload: it never posts or uploads without the user's explicit yes on that exact post. If it cannot ask and wait for the reply, it hands the user the file and the user does it themselves.
- Confirm generation in a song vendor (the user presses the vendor's own control, unless they have set a different method and said yes for that song).
- Change the user's vendor plan, sign up, or buy usage: it never does these, even with a yes; the user does them in the vendor's app.
- Delete a song or video project: only with the user's explicit yes.

It will also never invent a spend cap, skip the test clip, or treat a plan as a finished video.
