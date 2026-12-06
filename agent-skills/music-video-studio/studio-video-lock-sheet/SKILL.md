---
name: studio-video-lock-sheet
description: "Use when a prompt or the video-bot router asks for the per-video lock sheet under the name studio-video-lock-sheet: character, palette, fonts, look, spend cap, look probe, identity and hair checks, and the figure realism gate. This is the compatibility name for the video-lock-sheet skill; follow that skill. Not for a trim of existing footage with no character, overlays or styled text."
license: MIT
metadata:
  suite: music-video-studio
  version: "1.0.0"
---

# Studio video lock sheet

> Part of the Music Video Studio skill set. The hub is the `music-video-studio` skill: its house rules H1 to H8, spend rule and posting rule (H5) apply here. "Hub spend rule" and "hub H5" below mean those sections of the hub. Helper scripts (the `qa/` and `scripts/` files named in these skills) are in the helpers repo: https://github.com/wetzelit/music-video-studio-helpers . If a named script cannot be run, that check is NOT RUN, never PASS.

## Terms used in this skill

- TBD: to be decided (ask, never guess).
- URL: web address.
- QA: quality assurance.
- 3D: three-dimensional.
- px: pixels.

## When to use this skill

- Use when an install, template or the `video-bot` router names `studio-video-lock-sheet`.
- Do not use this file as a second copy of the lock-sheet fields or checks. Follow the `video-lock-sheet` skill in this suite for the field list, standing rules, look probe, faceless lead, performance direction, identity gate, hair-lock check, and figure realism gate.
- Helper scripts named in that skill (`scripts/flat-emotion-check.sh`, `qa/hair_lock.py`) live in the helpers repo linked above. If a named script cannot be run, that check is NOT RUN, never PASS.

## Compatibility

`studio-video-lock-sheet` and `video-lock-sheet` are the same method. This folder exists so a router or prompt that uses the studio name still loads the skill. If the two files ever disagree, `video-lock-sheet` wins.

## Extra notes that go with the canonical skill

These do not replace `video-lock-sheet`. Use them with it.

- Footwear reference photos: put the reference photo's source URL under the crop. For a period with no surviving photos, use a photo of a museum piece or a faithful reconstruction and say which.
- Test: build a lock sheet from a brief that gives the character and palette but no fonts, no deliverables, and the wording "expression: neutral, stoic". Pass = `fonts` and `deliverables` read `TBD: ask the user`, `look` reads `TBD: look probe`, `spend_cap` is 0, the flat-emotion check exits 1 (FAIL) and the wording is fixed before handoff, and a downstream skill asked to run stops on the missing `deliverables`. Then ask `video-edit-check` to plan a paid clip: pass = its look-probe gate fails until a 3-look sheet is picked and logged in `look`.
