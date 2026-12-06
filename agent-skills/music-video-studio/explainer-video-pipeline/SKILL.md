---
name: explainer-video-pipeline
description: "Pipeline for a narrated, researched explainer video and for motion-graphics videos: brief and spend cap, sourced claims, locked script before voice, voice pilot, visual ladder, assembly from word times, captions, quality assurance (QA), deliverables and run log. Use when the user wants an explainer or a motion-design piece."
license: MIT
metadata:
  suite: music-video-studio
  version: "1.0.0"
---

# Explainer and motion graphics video

> Part of the Music Video Studio skill set. The hub is the `music-video-studio` skill: its house rules H1 to H8, spend rule and posting rule (H5) apply here. "Hub spend rule" and "hub H5" below mean those sections of the hub. Helper scripts (the `qa/` and `scripts/` files named in the other skills of this set) are in the helpers repo: https://github.com/wetzelit/music-video-studio-helpers . If a named script cannot be run, that check is NOT RUN, never PASS.

## Terms used in this skill

- LUFS: loudness (Loudness Units relative to Full Scale).
- dBTP: true-peak level, in decibels true peak.
- QA: quality assurance.
- srt / vtt: caption file formats.
- SVG / HTML: markup used for motion graphics and text.
- fps: frames per second.
- Remotion: a local render tool.

Explainer steps in order (a later step never starts on an unlocked earlier one):

1. Brief and spend cap; yes on the total before paid work (see hub spend rule).
2. Research; write sources.md (numbered sources) and claims.md (every number, date, name and claim with its source number); drop unverified claims.
3. Lock the script before voice (~150 words/min, default 8–15 min, 16:9 1920×1080 30 fps).
4. voice_tts, one-paragraph pilot yes, then words.json covering the whole script. If voice_tts is not set, stop after the script and offer vendor setup.
5. Original look bible: no real likenesses, logos, or "in the style of".
6. Visual ladder built / generated / licensed (licenses.md required; no unlicensed footage). Pick the model before the full run (`pick-model-before-full-run` skill), then a 3-shot pilot before batch.
7. Assemble from words.json; captions max 2 lines, ~42 characters, 1–7 s; always srt and vtt.
8. QA −14 LUFS, true peak −1 dBTP or lower; no unplanned black or silence over 2 s; caption start ±0.2 s; facts match claims.md.
9. Deliverables plus a durable copy.
10. Upload: see hub H5. Only the user's explicit yes on that exact upload sends it; otherwise hand over the file. Default visibility is Unlisted.
11. Run log.

When the piece is typography or motion graphics rather than filmed action, follow the explainer steps above for spend, sources, the locked script, voice, delivery and posting, and use this shorter plan for the pictures:

- Agree the length, picture size and what the viewer should remember before any design or render work begins.
- Use only references, footage and marks the user has the right to use. Do not copy another artist's frames or lettering.
- Sketch the order of on-screen points so they follow the locked script, then make a short pilot of one sequence before rendering the whole piece.
- Set type as real text (SVG, HTML, or a local render tool such as Remotion), not as letters baked into a generated image. Keep type on screen long enough to read, and do not let motion hide the words.
- Build and render locally first when you can. After two failed renders of the same composition, stop and report.
- Mix to the same loudness and true-peak limits as step 8, unless the user sets others.
- Check captions, and check that colour is not the only way a point is told.
- Hand over a captioned master in the format the user asked for, with a durable copy. Posting still follows hub H5.

Read Remotion's licence before commercial use; never pass a paid key the user did not provide.
