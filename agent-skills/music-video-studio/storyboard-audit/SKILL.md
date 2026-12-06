---
name: storyboard-audit
description: "Use after every edit to a shot board and before any paid generation: run automated pass-or-fail gates on the board (including the look-probe gate before clip spend) and produce a one-card-per-shot review sheet. A fail blocks review and spend. Not for editing existing finished footage (use video-edit-check)."
license: MIT
metadata:
  suite: music-video-studio
  version: "1.0.0"
---

# Storyboard audit

> Part of the Music Video Studio skill set. The hub is the `music-video-studio` skill: its house rules H1 to H8, spend rule and posting rule (H5) apply here. "Hub spend rule" and "hub H5" below mean those sections of the hub. Helper scripts (the `qa/` and `scripts/` files named in these skills) are in the helpers repo: https://github.com/wetzelit/music-video-studio-helpers . If a named script cannot be run, that check is NOT RUN, never PASS.

## Terms used in this skill

- TBD: to be decided (ask, never guess).
- H1: the hub rule that a short test clip comes before a full generation run.
- H2: the hub rule that graphics and text never cover a character's face, unless the user gives an explicit yes for that one shot.

## When to use this skill

- Use after every edit to a shot board, and before any paid generation. This audit must pass, or fail closed, before spend.
- Not for editing existing finished footage (use `video-edit-check`).
- Do not replace the lock sheet. Gates read the lock sheet; they do not invent missing fields.
- The same audit is also summarized in `video-edit-check`. If the two ever disagree, `video-edit-check` wins. The gate lists in both skills should match item for item.

## Gates (a fail blocks review and spend)

| Gate | Fails when | Fix |
| --- | --- | --- |
| tile | a gap or overlap in song time | extend a neighbour to the shared beat |
| cuts | a cut off-beat beyond tolerance and not a declared hit | snap to the nearest beat |
| cut pace | planned average shot length (excluding holds and title or graphic cards) is shorter than the pacing-profile floor (slow: 5 s; default: 2.8 s; bar-cut: 3 s; fast: 2.2 s), or planned cuts per minute exceed the shot budget (default 16–21 per minute) by more than 10%, or any two consecutive sung-line shots are both under 1.2 s and are not marked as a declared hit or slam | recut the board to the profile; after the excerpt and the master, run the cut-pace gate in `video-edit-check` |
| dead air | a sung line has the lead on screen with neither a lip-sync shot nor an overlay or graphic carrying the line, or a span of 2 seconds or more has no sung word, planned motion or overlay and is not a marked hold | make it a lip-sync shot, add the overlay or graphic, or cut to a shot that carries the line |
| repeats | a repeated word or short phrase inside 2 seconds is planned as a fresh lip-sync on each repeat | one sung pass, then a glitch or flash repeat |
| hook | the frame at about 1 second lacks the lead or a readable premise line; the premise is not on screen by 3 seconds | re-order or add text |
| hook split | a hook line spans a cut | move the cut or shorten the line |
| graphics | a line marked for a graphic has none, or graphics exceed the cap (sparse by default; chosen per line) | add or drop |
| identity | a face-visible shot fails the lock-sheet identity check (eye colour, asymmetry side and length) | re-pick or regenerate the still |
| one clock | two clocks or time readouts on screen at once | drop one |
| panel cap | more overlay panels than the lock-sheet cap | drop or merge |
| lead share | lead on-screen share below target | convert inserts; do not relabel |
| budget | planned paid seconds over the cap | demote the weakest shots to a free method |
| clip windows | a sung window is outside model limits or does not start in a word gap | move the start into the gap |
| unique | the same still on two shots that are not one moment | a sibling still, a new still, or a graphic shot |
| same treatment | the same treatment or transition twice in a row | change one |
| adjacent shots | two adjacent picture shots have the same camera move and the same framing | change the move or framing of one; run `qa/adjacent_shots.py` from the helpers repo; re-check after a drop; if the script cannot be run, the check is NOT RUN, never PASS |
| todo | a placeholder or missing framing | write it |
| hold | the lock sheet status is hold and the board plans any render, generation or spend | keep the board as planning text; nothing renders until the user restarts the project |
| look probe | the board plans any paid clip and the lock sheet `look` is TBD, has no user pick on record (date and words), or has no probe-sheet path | run the `video-lock-sheet` look probe (three looks of one key frame next to the reference), get the user's pick, write it into `look` |
| design components | the board plans any generation and the design-components field has no confirmation from the user on record | send the component card and wait |
| test first | a full-run step has no user-approved test clip on record | plan the pilot of the two or three riskiest shots (H1), get the user's yes, then the full run |
| figure count | a shot's framing shows a figure count or formation other than the locked count and formation, and is not a listed allowed exception marked for user review | reframe to show the locked count and formation, or mark the shot as the allowed exception |
| structure source | a shot's camera or figure positions are not taken from the structure source (no camera id from that file) | cite the camera id; re-derive framing from the structure file |
| structure input | a formation or multi-figure shot would be generated from text only, or from a plate with no render pass from the structure source (depth or outline) | attach the render pass as the structural input |
| vendor | a tool or model outside the allowed list, or on the never list, appears as a plan or a fallback | remove it; use an allowed tool from the user's vendor profile |
| performance | a face-visible shot has no performance line in the lock sheet, or three or more shots in a row share one emotion word without a marked held mood | write the line (`video-lock-sheet` performance direction) |
| light match | two adjacent first-frame stills in one scene break the lock-sheet continuity tolerances (brightness or warm/cool jump) and the cut is not a listed planned light change | fix the outlier still (re-roll or edit, naming the `look` light lines) before spend; a free local correction is for clips, after assembly |
| stale board | the board is older than the current structure source or lock-sheet version | re-check every row against the newer file and bump the board version |

The look-probe gate comes before test first: the test clip itself is a paid clip, so it is shot in the picked look. Passing the probe never opens spend by itself; the spend cap and the user's yes on the exact total still apply (hub spend rule). H2 still applies to any planned text or graphic.

## Lock-sheet fields these gates read

`status`, design components, `look`, `continuity`, `performance`, test-approved, figure count, formation, allowed exceptions, structure source (file, version, camera ids), and the allowed and never vendor lists. A missing field fails as `todo`: ask for it, never guess it.

The cut-pace gate reads the pacing profile and shot budget from the shot plan (and the lock sheet if those fields have been copied there). If both are missing, use the defaults in the gate row (2.8 s floor, 16–21 per minute). Do not invent a profile.

## Before each take

Before any single image or video generation call, re-run the gates for that one shot. Image-to-video starts only from a first frame that passed identity and, for formation shots, a count and position overlay against the matching structure-source frame. Paid clips use the palette, light and lens in `look`. A take that fails is not shown; fix the input and re-run.

## Review sheet

One card per shot: frame or prompt start, id, time, lyric, framing, action, graphic, an identity-risk badge. Cover page: chapter map, lead share, clip count, cost estimate, and the locked look (number and one-line values). Send once; collect flags by shot id.

## Done when

Every gate is PASS or a named FAIL with its fix row started; missing lock-sheet fields are `todo` (asked, never guessed); no paid generation ran while any gate FAILS, `look` is unpicked, or `status` is hold; the one-card-per-shot review sheet (or a fail-closed list of gate ids) is ready to send once. If a check cannot run, report NOT RUN, never PASS.
