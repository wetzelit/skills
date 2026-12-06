---
name: video-cut-review
description: "Use before any test clip, excerpt, preview or final cut goes to the user: an independent technical pass and an independent story pass review timestamped stills, plus a picture-versus-sound pass for lip sync and pauses, and a short first-viewer check. The maker never reviews its own cut."
license: MIT
metadata:
  suite: music-video-studio
  version: "1.0.0"
---

# Video cut review

> Part of the Music Video Studio skill set. The hub is the `music-video-studio` skill: its house rules H1 to H8, spend rule and posting rule (H5) apply here. "Hub spend rule" and "hub H5" below mean those sections of the hub. Helper scripts (the `qa/` and `scripts/` files named in these skills) are in the helpers repo: https://github.com/wetzelit/music-video-studio-helpers . If a named script cannot be run, that check is NOT RUN, never PASS.

## Terms used in this skill

- QA: quality assurance.
- fps: frames per second.
- JSON: JavaScript Object Notation, a plain-text data format.
- H3: the hub rule that characters default to warm, expressive and engaged.

## When to use this skill

- Use before any test clip, excerpt, preview or final cut goes to the user.
- Do not generate, spend, send or post from inside this review.

This skill's two-reviewer method and first-viewer questions are adapted, credited work. It is not a copy of anyone else's prompts or role names.

Video cut review: two-reviewer method (contact sheets at 2 frames per second plus two frames per shot, a fault list that grows with every note, a reviewer judging against a reference film, fix and re-review until no high-severity fault is left) adapted from a public thread by Taprooted (@taprooted_), https://x.com/taprooted_/status/2111913439413067809, posted 2026-10-18. License: none stated; method re-expressed, no text copied.

First-viewer questions adapted from Tuan Le (@tuanle), 'A Masterclass On The Psychology Behind Addictive Storytelling', https://x.com/tuanle/status/2127094045239566601, posted 2026-11-29. License: none stated; method re-expressed, no text copied.

## Roles

- Maker: the run that built the cut. It writes the brief and applies fixes. It never scores its own cut.
- Technical reviewer: looks only for faults (sync, identity, type, edit errors, generation defects).
- Story reviewer: judges the cut against the project's stated reference, if one is named, and whether a first-time viewer can follow it.

The two reviewers work separately, with no shared context (a new chat, or a separate run if the agent cannot start one). Neither sees the other's report or the maker's self-score. They read only this skill, the brief and the review stills. They do not load the production skills.

A reviewer who already reviewed this cut does not act as a reviewer again on the same cut. Do not soften a reviewer's row before it is logged.

## 1. Build timestamped stills (free, local)

From this skill folder, run:

```
python3 scripts/contact_sheets.py cut.mp4 --out review/sheets --shots review/cuts.json
```

Shot times in `cuts.json` can come from a cut list. The helpers repo includes `qa/cuts.py` as one way to build that list; if that script cannot be run, say so and pass a cut list another way, or omit `--shots` (per-shot frames are then skipped and said so). If `contact_sheets.py` itself cannot be run, that stills step is NOT RUN, never PASS, and the reviewers work from whatever frames can be extracted with ffmpeg.

Outputs: a strip of the whole film at a low frame rate, each tile stamped with its time, plus two large frames from each shot (when a cut list is present), stamped with shot id and time. For later review rounds, use a 540-pixel-tall preview, not the final render.

## 2. Write the brief (maker)

One page: the project, the review stage, the reference film if the lock sheet names one (do not invent a default film), the lock-sheet location, the pacing target, and a list of deliberate choices (planned holds, slams, approved exceptions) so reviewers do not flag them as faults.

## 3. Technical review (faults only)

Check the stills, and the measured picture-versus-sound data in step 5, against this list. Report only what is visible or audible. Worst first, each row: timestamp, severity (high, medium or low), what is wrong, and a short fix. Stop at a short list; do not pad.

1. Mouth movement on silence or between lines.
2. Hair lock broken: streak side or length, curl texture, colour. Run the lock-sheet hair-lock check.
3. A repeated word lip-synced on every repeat. Repeats get one sung pass, then a glitch or flash repeat.
4. Speech or music pause problems: a vocal gap the music does not carry, a clipped line, or a jump as if a bar was cut.
5. Cuts too fast: average shot length under the pacing target, or two short sung-line shots in a row.
6. The lead on screen during a sung line, neither singing nor carrying an overlay or graphic; any dead pause in picture.
7. Identity drift against the locked lead, eye colour, never-list items, a fixed wide toothy grin.
8. A flat or blank expression (H3: "alive, warm and engaged, or flat?" Flat fails).
9. Text or graphics over a face, unless listed as an approved exception.
10. Figure count or formation wrong for the lock sheet; clones not identical.
11. Generation faults: hands, feet, teeth, melting edges, a prop popping in, effects from the wrong source, flicker.
12. Type: spelling against the lyric sheet or script, readability on a phone, text in the safe area.
13. Edit: flash frames, jump cuts, a hook line split across a cut, a repeated still or treatment twice in a row.

## 4. Story review

If the lock sheet names a reference film, judge the cut against that reference. If it does not, say that no reference was named and judge only the questions below. Report timestamped notes, then the single highest-impact change.

Score the framing and layout, how varied the shots are, whether the opening holds attention, whether the cutting sits with the music, whether type stays readable on a phone, and whether any stretch looks like a stock template. Then answer these first-viewer questions, one line each, PASS or FAIL:

- Opening frame: does the first half-second give a reason to keep watching, in a shape a viewer can recognise, with something they cannot already predict?
- Orientation: in the first few seconds, can a new viewer tell who this is, where we are, and what kind of piece it is? A product or logo should not lead the opening.
- Connection: does each beat follow from the last, and do the pictures carry the story the words tell?
- Payoff: does the ending pay off what was set up? A shot that adds no new information should be cut.
- After: can the piece be retold in one sentence, and is the feeling clear?

## 5. Picture versus sound (stills cannot catch this)

Run by the technical reviewer from measured data, not from the stills:

- The mouth-to-vocal and lip-sync quality checks in `audio-check` on every sung shot (silent spans checked frame by frame, and the repeat-word check).
- The vocal-to-music pause check and balance check on the combined cut.
- Cut pace from the cut list against the pacing target (`video-edit-check` cut-pace gate).

Any FAIL is a high-severity row. If a named check cannot be run, it is NOT RUN, never PASS.

## 6. Confirm automatic flags

For each automatic flag from a gate or script (mouth-to-vocal, lip-sync, pause, balance, cut pace, hair lock, light, or any other script FAIL):

1. If there are no flags, skip this section.
2. Extract an 8-second clip starting about 3 seconds before the timestamp, plus a still frame at the timestamp for picture flags. A local helper or ffmpeg can do the extracts. If a named helper cannot be run, do the extracts with ffmpeg and say so.
3. Open that clip (and frame, if any). Keep the flag only if the fault is visible or audible in that media. Drop it if the media does not show the fault, and write one line why.
4. Only confirmed flags may appear in a reviewer report, the ear-check list, or the packet that goes to the user.

This is a few extra steps per flagged clip, and nothing when nothing was flagged. No spend.

## 7. Fix and re-review

If any high-severity technical row remains, or any first-viewer question FAILS, the maker fixes it, re-renders only that stretch at preview size, and both reviewers re-check that stretch and its neighbours. At most three rounds. After that, the cut goes to the user only with the open gaps named in the packet; it is never called passed.

Nothing reaches the user until both reviews have no remaining high-severity faults and no failing first-viewer question, or the three-round cap is hit and the gaps are named. Notes the user gives after watching become new technical-checklist lines, with a date.

## 8. Log

In the project run log: review stage, rows found and fixed, rounds used, measured pace, and the first-viewer results.
