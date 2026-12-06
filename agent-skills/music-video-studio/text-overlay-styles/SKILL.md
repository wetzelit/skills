---
name: text-overlay-styles
description: "Rules for on-screen text in a video: kinetic lyrics, explainer graphics, and heads-up-display layers, including timing to word onsets, no text over faces or hands, and legibility limits. Use when a video carries on-screen text and the lock sheet names the styles."
license: MIT
metadata:
  suite: music-video-studio
  version: "1.0.0"
---

# Text overlay styles

> Part of the Music Video Studio skill set. The hub is the `music-video-studio` skill: its house rules H1 to H8, spend rule and posting rule (H5) apply here. "Hub spend rule" and "hub H5" below mean those sections of the hub. Helper scripts (the `qa/` and `scripts/` files named in the other skills of this set) are in the helpers repo: https://github.com/wetzelit/music-video-studio-helpers . If a named script cannot be run, that check is NOT RUN, never PASS.

## Terms used in this skill

- HUD: on-screen heads-up display graphics.

Styles from the lock sheet; H2 applies; stop if fonts or a final lyric sheet are missing.

- Kinetic lyrics:
  - One emphasis word per line.
  - Never over face or hands.
  - Slams only for sung hook words, 3–5 per song.
  - Each word on its onset (±1 frame).
  - A hook line never splits across a cut.
  - Lyric sheet wins.
  - Fix times in the word-time file, never by hand.
- Explainer graphics:
  - Sparse (~30–50% of lines).
  - Enter on the named word.
  - Unsourced numbers are illustrative or dropped, never shown as fact.
  - One-clock and panel-cap rules win.
  - Never the same kind three lines running.
  - Drop rather than shrink below legibility.
- HUD:
  - A separate layer, never from the video model.
  - One story variable.
  - One clock at a time.
  - Max two panels.
  - Never on the face.
  - Render as an alpha layer.
