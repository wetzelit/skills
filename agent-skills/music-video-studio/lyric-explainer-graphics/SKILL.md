---
name: lyric-explainer-graphics
description: "Use when a music video should make a lyric line land for viewers who miss the reference, by pairing the line with a real, beat-timed graphic (a counter, chart, label, interface or diagram). Sparse by default. Not for the sung words themselves as on-screen text (use kinetic-lyric-type), and not for a full motion-design explainer with no song (use explainer-video-pipeline)."
license: MIT
metadata:
  suite: music-video-studio
  version: "1.0.0"
---

# Lyric explainer graphics

> Part of the Music Video Studio skill set. The hub is the `music-video-studio` skill: its house rules H1 to H8, spend rule and posting rule (H5) apply here. "Hub spend rule" and "hub H5" below mean those sections of the hub. Helper scripts (the `qa/` and `scripts/` files named in these skills) are in the helpers repo: https://github.com/wetzelit/music-video-studio-helpers . If a named script cannot be run, that check is NOT RUN, never PASS.

## Terms used in this skill

- QC: quality control.
- H2: the hub rule that graphics and text never cover a character's face, unless the user gives an explicit yes for that one shot.
- H3: the hub rule that characters default to warm, expressive and engaged.

## When to use this skill

- Use when a music video should pair chosen lyric lines with a graphic that explains the line.
- Do not use for the sung words themselves as on-screen text (`kinetic-lyric-type`), or for a full motion-design explainer with no song (`explainer-video-pipeline`).
- The short style rules also live in `text-overlay-styles`. Styles, the panel cap and the one-clock rule come from the lock sheet (`video-lock-sheet` or `studio-video-lock-sheet`).

## Inputs

- The final lyric sheet with word times.
- The beat grid.
- The lock sheet (styles, panel cap, one-clock rule).
- The project log that holds sources.

## Steps

1. Pick the lines. Sparse by default: about 30–50% of lines get a graphic, chosen per line for meaning. For each chosen line, pick the kind:
   - number: counter, chart, tally or gauge;
   - claim or category: classifier tag, label or stamp;
   - process or place: map, leader lines, spec sheet, board;
   - speech or tech: chat, terminal, post mockup, voice trace;
   - correction: strike-through or redaction.
2. Rules: draw it from something in frame where possible; it enters on the word that names it; it animates on the beat grid; it is real (computed numbers, plausible interfaces), never clip-art; it reads at a glance on a phone; vary the kinds, and never use the same kind three lines running.
3. Facts: any real number or claim gets a source in the project log and micro-type on screen when shown as fact; mark illustrative curves as illustrative. If a number or claim has no source you can open, label it illustrative or drop the graphic; never show it as fact. A post mockup uses an invented handle and no real logo or real person's account.
4. Sparse override: if the brief wants stillness, write which lines get no graphic and why.
5. Build in the motion-graphics tool from data (a local render tool such as Remotion is an example only, not required). Styles come from the lock sheet. The lock sheet's panel cap and one-clock rule win over any graphic. Never over a face (H2); an exception needs the user's explicit yes for that one shot, logged in the lock sheet. If a graphic would break the panel cap or cover a face, drop it rather than shrink it below phone legibility.
6. QC: freeze-frame each graphic on a phone; facts checked against the log. If a check cannot run, report NOT RUN, never PASS.

## Return

The graphics layer (or composited cut) built from data, and a line table in the project log: line, kind, entry word and time, source or "illustrative", and the lines left bare with the reason.

## Checks

- H3 applies whenever a person or character is on screen: prompts, lock and character files stay warm and engaged; a fresh reviewer asks "alive, warm and engaged, or flat?" Flat fails.
