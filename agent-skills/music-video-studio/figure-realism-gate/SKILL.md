---
name: figure-realism-gate
description: "Use before any still or clip with people or figures in it goes to the user: four pass-or-fail checks (figure count, per-row scale against a three-dimensional scene, ground contact and shadows, hands and footwear against a real reference), each with evidence attached. Not for diagrams, icons or type with no people in them."
license: MIT
metadata:
  suite: music-video-studio
  version: "1.0.0"
---

# Figure realism gate

> Part of the Music Video Studio skill set. The hub is the `music-video-studio` skill: its house rules H1 to H8, spend rule and posting rule (H5) apply here. "Hub spend rule" and "hub H5" below mean those sections of the hub. Helper scripts (the `qa/` and `scripts/` files named in these skills) are in the helpers repo: https://github.com/wetzelit/music-video-studio-helpers . If a named script cannot be run, that check is NOT RUN, never PASS.

## Terms used in this skill

- 3D: three-dimensional.
- px: pixels.
- URL: web address.
- QA: quality assurance.
- Blender: a local 3D render tool (example only, not required; any scene with a camera, ground mask or depth pass can fill this role).

## When to use this skill

- Use on every still or clip frame with people or figures in it, before anything reaches the user. For a clip, run it on the first, middle and last frame of each shot, plus any frame where a foot lands.
- Not for diagrams, icons or type with no people in them.
- This skill holds the same figure-realism checks as the figure-realism section in `video-lock-sheet` (hub H4). Keep the checks aligned. If this skill and that section ever disagree, `video-lock-sheet` wins.

## Inputs

- The image or frames at delivery size.
- The locked figure count from the video's lock sheet.
- The 3D scene (camera, ground mask or depth pass) when there is one.

## Checks (each one PASS or FAIL, with evidence)

1. Count: count the figures and list each one with its bounding box. FAIL if the count is not the locked number. If there is no locked count, ask for it before this check.
2. Scale per row: measure each figure's height in pixels, from the top of the head to the sole, and group the figures by row. Compare each with the height the scene's camera projects for that row. FAIL if any row spreads more than 1%, or any figure is more than 1% off its scene value. Attach the table. Clones are identical copies, so only true camera perspective may change size between rows.
3. Ground contact: for every foot, the lowest sole pixel sits on the ground plane from the ground mask or depth pass, within 1 px at delivery size, and a contact shadow is visible under it. Attach a 100% crop of every foot. FAIL on any gap or missing shadow.
4. Hands, feet and footwear: put a 100% crop of every hand and every shoe or bare foot next to one real photo of the same footwear type and period. A separate reviewer, not the maker, answers "would this pass as a photo?" for each crop. Any no FAILS, and the report names that crop. Put the reference photo's source URL under it. For a period with no surviving photos, use a photo of a museum piece or a faithful reconstruction and say which.

## Rules

- No crops, no pass. A check reported without its evidence image counts as FAIL.
- One FAIL fails the image. Fix it and rerun all four checks, not only the one that failed.
- No 3D scene for this image: checks 2 and 3 cannot be measured against it. Mark them NOT RUN (no 3D scene) with the crops attached and say so at the top of the sheet; never mark them PASS. A sheet passes when every check that runs passes and each check that cannot run is marked NOT RUN with its crops.
- The evidence sheet (count list, scale table, foot crops, hand and footwear crops beside the reference) goes with the image to the user. Save the sheet in durable storage next to the image, never only on a working disk that can be wiped.
