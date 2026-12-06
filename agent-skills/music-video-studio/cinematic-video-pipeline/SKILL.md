---
name: cinematic-video-pipeline
description: "Pipeline for a vertical 9:16 cinematic topic video with no song: concept bible, style and character bible, shot list, model pick, generation pack with keyframes first, assembly and optimisation inside the retry cap. Use when the user wants a short generated cinematic video for social posting."
license: MIT
metadata:
  suite: music-video-studio
  version: "1.0.0"
---

# Cinematic video pipeline

> Part of the Music Video Studio skill set. The hub is the `music-video-studio` skill: its house rules H1 to H8, spend rule and posting rule (H5) apply here. "Hub spend rule" and "hub H5" below mean those sections of the hub. Helper scripts (the `qa/` and `scripts/` files named in the other skills of this set) are in the helpers repo: https://github.com/wetzelit/music-video-studio-helpers . If a named script cannot be run, that check is NOT RUN, never PASS.

## Terms used in this skill

- VHS: a tape-look finish effect.
- 8-count: a dance phrase of eight beats.

Default 9:16 1080×1920, 10–20 shots, no song. Never letterbox. Phases in order:

1. Concept bible.
2. Style and character bible, including the vertical 9:16 1080×1920 phrase.
3. Shot list.
4. Pick the model before the full run (`pick-model-before-full-run` skill). Generation pack, keyframes first, then image-to-video; every prompt ends with "vertical 9:16 composition, exactly 1080x1920 resolution, cinematic vertical framing optimized for vertical social video, clean composition with safe margins". Don't ask the generator for grain, VHS or glitch; don't burn titles, prices or captions into generated clips.
5. Assembly to video-edit-check specs.
6. Optimize inside the retry cap.

One named camera move.
- Locked-off test first.
- Paste look lighting.
- Constant light.
- Next-shot frame taken from the previous take (never ask the user to upload it).
- If the face drifts, stop and restart from a cleaner frame of the original take.
- Never build on a drifted frame.
- Cut on count 1, at most one angle change per 8-count.
- Pilot extreme angles.
- Identity gate in the `video-lock-sheet` skill.
- H5.
