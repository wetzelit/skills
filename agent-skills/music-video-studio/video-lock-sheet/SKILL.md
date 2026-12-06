---
name: video-lock-sheet
description: "Defines and maintains the video lock sheet, the required input to every video skill: character, asymmetry, look, fonts, overlay styles, performance lines, spend cap and more, plus the look probe, faceless lead rules, performance direction, identity gate, hair lock and figure realism checks. Use before any video job with a character, overlays or styled text, and whenever a lock-sheet field is missing."
license: MIT
metadata:
  suite: music-video-studio
  version: "1.0.0"
---

# Video lock sheet

> Part of the Music Video Studio skill set. The hub is the `music-video-studio` skill: its house rules H1 to H8, spend rule and posting rule (H5) apply here. "Hub spend rule" and "hub H5" below mean those sections of the hub. Helper scripts (the `qa/` and `scripts/` files named below) are in the helpers repo: https://github.com/wetzelit/music-video-studio-helpers . If a named script cannot be run, that check is NOT RUN, never PASS.

## Terms used in this skill

- TBD: to be decided (ask, never guess).
- rgbashift: a colour-fringe finish effect.
- luma: brightness.
- px: pixels.
- Blender: a local 3D render tool.

Required input to every video skill. Skills read values from here and never pick styles fresh. If a needed field is missing, stop and ask; never guess. Not needed for a trim, caption, or export of existing footage with no character, overlays, or styled text.

Create lock-sheet.md with:

- character (identity, outfit, negative, and house-style blocks kept separate; locked reference set: front, three-quarter, profile, full body, back, key expressions; locked eye close-up)
- asymmetry (each one-sided feature in both frames, plus length where it matters)
- never_list
- props_never_list
- lead_type (face-locked or faceless/masked)
- source_and_license
- accents (named hex colours with roles; no unnamed colours)
- fonts
- overlay_styles (frame type, one-clock rule, panel cap, positions, safe areas for 16:9 and 9:16)
- name_on_screen
- marks
- look (number, palette, light, lens, grade, probe sheet path, user's pick with date and words; TBD: look probe until picked; paste lighting and color-grade lines word for word into every motion prompt, leave finish notes in finish, and include "The light stays constant through the whole clip, with no flicker or sudden changes.")
- styling_per_shot
- hook_rules (hooks and slams use sung words only; a hook line never splits across a cut)
- finish (level, max rgbashift on face shots, default 2 px)
- continuity (luma jump default 20 of 255, warm/cool jump default 7, plus exempt planned light changes)
- performance (one line per face-visible shot)
- sound_design (none | transitions | transitions+foley; default none for music videos unless the user asks)
- deliverables
- spend_cap (default 0)

Fill only from approved references and stated choices.
- A field with no source yet reads TBD: ask <who>.
- Locking the character set and locking look need the user's yes.
- Only the user raises spend_cap above 0, by naming a number (see hub spend rule).
- Version it: lock-sheet.md is current.
- Save the previous as lock-sheet_vYYYY.MM.DD.md; keep a durable copy.
- Before handoff, run `scripts/flat-emotion-check.sh` from the helpers repo (exit 0 PASS, exit 1 FAIL, anything else is marked NOT RUN, never PASS), and every field is filled, TBD, or n/a with a reason.

Standing rules:
- Follow H2.
- Multi-figure shots use Blender geometry and a depth or outline pass (text-only formation shots are banned).
- Clones are identical copies, same-row height, only perspective changes size between rows.
- Single-song default runtime 2:30–3:30.
- lip_sync takes the isolated vocal stem only, never the full song.
- `scripts/flat-emotion-check.sh` is a keyword aid: it catches the listed phrases and their common forms, not every rewording. The agent never posts or publishes on its own; the user's own explicit yes is the only way anything goes public, so a missed keyword cannot post anything.

Look probe before spend:
- Before the first paid clip, make 3 genuinely different stills of one key frame (vary palette, light, and lens), on one contact sheet next to the reference.
- Run identity, figure, and realism checks first; a failing look is fixed or replaced, never shown.
- The user picks one number; write it into look.
- Once per job, not per shot, and not stacked on the music-video test-stills budget.
- If a look was already picked on a side-by-side sheet, log that pick.
- Not for banners, existing-footage edits, or text-only motion graphics.
- Probe stills are paid and need a yes on the total (see hub spend rule); the probe never authorises clip spend on its own.

Faceless lead: only when lead_type is faceless or masked. Motif bible (3–5 fixed sentences reused word for word), palette lock, silhouette lock, motif schedule. A still that shows neither palette nor motif is regenerated from the same template (retry cap), not rescued with a new motif.

Performance direction:
- One line per face-visible shot (wants, feels, beat change, eyeline, one micro-action) before first frames.
- Emotion moves with the lyric section; three or more shots in a row with the same emotion word fails unless a held mood is marked.
- Default H3.
- One micro-action per clip.
- A take that plays the wrong emotion fails like an action miss; fix the still or prompt, not the line.
- Mouth rules stay in audio-check.

Identity gate (every regen or remake):
- Always paste the full identity block.
- Never rely on references alone.
- Never write a fix prompt that only names the one change.
- Prefer a minimal edit from the original shot plus a locked headshot.
- Side-by-side with the original and a locked headshot before anyone sees it.
- If skin, face shape, eyes, makeup, hair, or streak side differs, discard and redo (retry cap).
- Never send a failing candidate.
- Never overwrite the approved original; new letter suffix.

Hair-lock:
- On every face-visible clip before it is picked, and on a sample of master frames.
- Extract first, middle, last, plus turns or hair-over-face frames.
- Compare colour, curl, length, parting, and every lock-sheet asymmetry.
- Fails on a new, missing, or swapped streak, a length change, or a mid-shot texture change.
- Run `qa/hair_lock.py` from the helpers repo: drift (max ÷ min) of 1.35 or more is a FAIL on a delivered shot; on a raw take, eye-check and trim (light flares can trip it); SKIP if the face is under 120 px wide in most frames (then eye-check).
- Streak and colour are eye-only.
- One FAIL discards the take.
- If the script cannot be run, the check is NOT RUN, never PASS.

Figure realism: every still or clip frame with people, before it reaches the user (clip: first, middle, last, plus foot-lands).

- (1) Count matches the locked number. Ask for the locked count before check 1.
- (2) Scale per row within 1% of the Blender projection; no row spreads more than 1%.
- (3) Ground contact within 1 px, with a visible contact shadow; 100% foot crops.
- (4) Hand and footwear 100% crops beside a real photo; a separate reviewer, not the maker, answers "would this pass as a photo?" No crops, no pass.
- One FAIL fails the image; rerun all four after a fix. With no Blender scene, checks 2 and 3 are NOT RUN with crops attached, never PASS. File the evidence sheet next to the image in durable storage.
