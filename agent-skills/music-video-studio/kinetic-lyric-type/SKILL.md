---
name: kinetic-lyric-type
description: "Use when a music video carries sung lines as on-screen text and the words should land on the vocal, word by word, in a consistent per-video style. Needs forced-aligned word times, a final lyric sheet, and lock-sheet fonts and colours. Not for explainer graphics tied to a lyric (use lyric-explainer-graphics), and not for plain accessibility captions or a video with no sung lines on screen."
license: MIT
metadata:
  suite: music-video-studio
  version: "1.0.0"
---

# Kinetic lyric typography

> Part of the Music Video Studio skill set. The hub is the `music-video-studio` skill: its house rules H1 to H8, spend rule and posting rule (H5) apply here. "Hub spend rule" and "hub H5" below mean those sections of the hub. Helper scripts (the `qa/` and `scripts/` files named in these skills) are in the helpers repo: https://github.com/wetzelit/music-video-studio-helpers . If a named script cannot be run, that check is NOT RUN, never PASS.

## Terms used in this skill

- QC: quality control.
- JSON: JavaScript Object Notation, a plain-text data format.
- SRT: SubRip caption file.
- H2: the hub rule that graphics and text never cover a character's face, unless the user gives an explicit yes for that one shot.
- H3: the hub rule that characters default to warm, expressive and engaged.

## When to use this skill

- Use when sung lines should appear as on-screen type, timed to the vocal.
- Do not use for explainer graphics tied to a lyric (counters, labels, charts: use `lyric-explainer-graphics`), plain accessibility captions or subtitles, or a video with no sung lines on screen.
- The short style rules also live in `text-overlay-styles`. Fonts and colours come from the lock sheet (`video-lock-sheet` or `studio-video-lock-sheet`); do not choose them here.

## Inputs

- Forced-aligned word times, from the align_words capability or a local aligner (the helpers repo includes `audio/align_lyrics.py`). Use the JSON `words[].start` and `words[].end` values, or one cue per word in an SRT file.
- The final lyric sheet.
- The lock sheet's fonts and colours (base face, emphasis face, accent).

If the lock sheet has no fonts or colours, or the lyric sheet is not marked final, stop and ask; do not start the build on guessed styles or a draft lyric.

## Steps

1. Choose lines to show: hooks, punchlines, section openers (or every word if the lock sheet says full lyric video).
2. Emphasis: one emphasis word per line, chosen for meaning, in the lock sheet's emphasis face or accent.
3. Placement: negative space beside the subject, never over face or hands (H2). Alternate sides with subject position. An exception needs the user's explicit yes for that one shot, logged in the lock sheet.
4. Slams (full-width single words) only for words that are actually sung, 3–5 per song, on the hook.
5. Timing: each word on its aligned onset (within one frame), with a short fade or slide. A hook line never splits across a cut. If a line would run past the next cut, move the cut or shorten the line; do not truncate the text.
6. Build from the word-time file so retiming is a data change.
7. QC: five words spot-checked against the vocal by ear; text matches the lyric sheet exactly; readable on a phone. If a spot-checked word is more than one frame off, fix its time in the word-time file (re-align that section if several words drift) and rebuild; never nudge keyframes by hand. If the on-screen text differs from the lyric sheet, the lyric sheet wins. If a check cannot run, report NOT RUN, never PASS.

## Return

The text layer (or the composited cut) built from the word-time file, the word-time file itself, and a QC note: the five spot-checked words with their times, lyric-sheet match yes or no, and phone-read yes or no.

## Checks

- H3 applies whenever a person or character is on screen: prompts, lock and character files stay warm and engaged; a fresh reviewer asks "alive, warm and engaged, or flat?" Flat fails.
