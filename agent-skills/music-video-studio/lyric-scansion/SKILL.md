---
name: lyric-scansion
description: "Checks and packages a song lyric so it sings cleanly before it goes to a song-generation vendor: section tags, syllable targets, hit words, pause rules, known-miss respelling, and flagged-line-only edits. Use before any lyric is pasted or sent to a song generator (new, regenerate, or section replace). Not for writing a lyric from scratch."
license: MIT
metadata:
  suite: music-video-studio
  version: "1.0.0"
---

# Lyric scansion

> Part of the Music Video Studio skill set. The hub is the `music-video-studio` skill: its house rules H1 to H8, spend rule and posting rule (H5) apply here. "Hub spend rule" and "hub H5" below mean those sections of the hub. Helper scripts (the `qa/` and `scripts/` files named in the other skills of this set) are in the helpers repo: https://github.com/wetzelit/music-video-studio-helpers . If a named script cannot be run, that check is NOT RUN, never PASS.

## Terms used in this skill

- mcp: a connected app tool (Model Context Protocol).

Before any lyric goes to generate_song (new, regenerate counting against song_create_retries, or section replace). Not for writing a lyric from scratch.

- Read the take log and watchlist first (both live in the project folder). The take log is one row per song take: name, what was misheard, fix. The watchlist is words that were misheard before.
- Runtime ~20 s per section; under a cap, aim about 20 s under. Tag sections. Syllabify. Targets: spoken 10–13 syllables per two bars; hooks 4–8.
- Lint: no direction words in parentheses; cues only in [section tags]. Respell only known misses; numbers as spoken words. Pause: line breaks; no "X: y. Z: w." on one line; never run a hard consonant into a vowel across a pause (put the pause between them).
- Hit-word plan: 3–5 hits, each tagged just before. Word changes need the user's yes.
- Change only the flagged lines; copy every other line and tag exactly. On an edit, never re-scan lines that aren't being replaced. If the fix doesn't fit one section replace, offer two section replaces or a full regenerate (retry cap) and wait for the user to pick.
- Package in vendor field order. The agent never pastes or presses Create unless method is mcp and the user said yes for this song. Take-log after each audio check.
