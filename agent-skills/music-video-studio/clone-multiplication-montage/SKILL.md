---
name: clone-multiplication-montage
description: "Use when the story calls for one character appearing as many copies (scale, replacement, or mass production) using free compositing instead of extra generations. Face-locked leads need a yes-or-no clones decision on the lock sheet before any tiles are built. Not for generating each copy as a separate paid clip when an approved still can be composited."
license: MIT
metadata:
  suite: music-video-studio
  version: "1.0.0"
---

# Clone multiplication montage

> Part of the Music Video Studio skill set. The hub is the `music-video-studio` skill: its house rules H1 to H8, spend rule and posting rule (H5) apply here. "Hub spend rule" and "hub H5" below mean those sections of the hub. Helper scripts (the `qa/` and `scripts/` files named in these skills) are in the helpers repo: https://github.com/wetzelit/music-video-studio-helpers . If a named script cannot be run, that check is NOT RUN, never PASS.

## Terms used in this skill

- QA: quality assurance.
- H3: the hub rule that characters default to warm, expressive and engaged.

## When to use this skill

- Use when one character should appear as many copies, built by compositing approved stills.
- Do not generate a fresh paid clip for each tile when an approved still can be composited.
- Standing lock-sheet rule, also in `video-lock-sheet`: clones are identical copies; figures in one row stand at the same height; only true camera perspective changes size between rows.

## Rules

- Face-locked leads: decide per video. Clones are allowed, but each video's lock sheet must record a clones yes or no from the user before any are built. If that video has a no-double or one-lead-per-frame rule, clones stay off. Every tile passes the identity check. Faceless or motif leads may proceed.
- Screen-wall reuse: when the lyric or story points to a wall of screens showing the lead, fill the screens with the same approved lead stills (same face lock). Mixing wardrobe across tiles is encouraged: pull from the video's approved looks, or from other videos' looks when the lock sheet allows it. Face, eyes and hair stay locked on every tile; only wardrobe varies. The identical-clones rule still applies to multiplied figures in a scene; the wardrobe mix is the exception for screen-wall tiles.

## Steps

1. Source stills: 4–12 approved stills of the same character, same framing (chest-up). Before building, open the video's lock sheet. If no clones yes or no is recorded for a face-locked lead, ask the user "Clones in [video name]: yes or no?" and build nothing until it is recorded. Fewer than four approved stills: stop at the 2-up rung or ask for more stills to be approved. Never fill a tile with an unapproved still or a fresh generation.
2. Escalation ladder (one rung per beat or bar): 2-up split, 4-up, 16, then a 64-or-more wall; optional large centre tile.
3. Build with a grid compositor (ffmpeg xstack, or the motion-graphics tool). Clones are identical copies: no random scale, size or appearance drift. Small per-tile start offsets only. Figures in the same row stand at the same height; only true camera perspective may change size between rows. Save each rung's render in the video's project folder next to its lock sheet, with a short note of which still fills which tile, so the wall can be rebuilt the same way after a fix.
4. Labels (optional) from the overlay layer only, never generated text.
5. Use one to three times per video, at climaxes.
6. Per-tile QA: every tile passes identity checks from the lock sheet (eye colour, hair streak side and length, never-list); one failing tile fails the wall. Fix a failing tile by swapping in another approved still and re-running the check on the whole wall. If no approved still passes, drop to the last rung that passes. Never retouch a face to make it pass. If a check cannot run, report NOT RUN, never PASS.

## Checks

- H3 applies whenever a person or character is on screen: prompts, lock and character files stay warm and engaged; a fresh reviewer asks "alive, warm and engaged, or flat?" Flat fails.
- Spend: compositing approved stills is the default. Any new paid still or clip still needs the user's yes on the total shown (hub spend rule).
