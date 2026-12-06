---
name: music-video-pipeline
description: "Step-by-step pipeline for a song-driven music video from concept brief to hand-over: runtime and budget, lyrics and scansion, song generation, beat map and word timing, shot plan, character and world lock, first frames, motion prompts, generation, quality assurance (QA), assembly, scoring, plus rules for clones and dance. Use when planning or making a music video. Requires the hub house rules and the lock sheet."
license: MIT
metadata:
  suite: music-video-studio
  version: "1.0.0"
---

# Music video pipeline

> Part of the Music Video Studio skill set. The hub is the `music-video-studio` skill: its house rules H1 to H8, spend rule and posting rule (H5) apply here. "Hub spend rule" and "hub H5" below mean those sections of the hub. Helper scripts (the `qa/` and `scripts/` files named below) are in the helpers repo: https://github.com/wetzelit/music-video-studio-helpers . If a named script cannot be run, that check is NOT RUN, never PASS.

## Terms used in this skill

- LUFS / LU: loudness (Loudness Units relative to Full Scale).
- dBTP / TP: true-peak level, in decibels true peak.
- BPM: beats per minute.
- QA / QC: quality assurance / quality control.
- WAV / MP3 / MP4: audio and video file formats.
- fps: frames per second.
- VHS: a tape-look finish effect.
- 8-count: a dance phrase of eight beats.

Steps in order. Motion ladder: (1) hold, free; (2) parallax, free, never twice in a row; (3) volume image_to_video; (4) face-lock hero. Only 3–4 spend.

1. Concept brief: title, one_idea, audience, message, tone, runtime_tier, references (3–5), ending. No real people.
2. Runtime and budget:
- Teaser 15–30 s, single song 2:30–3:30, full-length as acts (steps 3–12 per act, assemble in 13).
- About 16–21 shots/min.
- Estimate paid seconds × price × 2.
- Stills from takes_per_shot (default 1).
- Any quality complaint stops all spending.
- Cap written before generation.
- Deliverables: 16:9 master plus vertical cuts under 3:00.
- Flag any mid-video silence of 2 s or more.
- When the edit is rendered from code, render a sample frame alone and after its neighbour; any pixel difference fails.
3. Lyrics, then lyric-scansion before any generate_song paste.
4. generate_song, cleanest take, lossless WAV.
5. Beat map and forced-alignment word times. Lip-sync windows start in a word gap and never end inside a word. Never scale times from the plan.
6. Shot plan tiles the song with no gaps (validate in code). Lead on screen ≥70% and never off more than 2 bars. Storyboard audit (`video-edit-check` skill) after every board edit and before spend. Hook: lead/premise readable at ~1 s, premise on screen by 3 s.
7. Lock character and world.
- Age as a number or decade; never write "young" for an adult.
- Identity under ~800 characters.
- Make a lead face plate, a full-body plate, and 2–3 world plates.
- Use the full-body plate for wide shots, a short identity text for wide shots, and the full identity text for close shots.
- Four test stills before any batch.
- Look probe before the first paid clip.
8. First frames.
- Hard gates before motion: the identity gate (`video-lock-sheet` skill) against the lead face plate, and motion-readiness (reject open palms, raised or counting fingers, parted lips or visible teeth on non-singing shots, painted-on hair or makeup).
- Fix the still, not the prompt.
- Keep stills you didn't pick in candidates/ and never delete them.
- Never mark a set ready while any identity check has failed.
- No generated speech or voice-reference lip sync on music-video shots.
9. Motion prompts:
- Exactly one named camera move, look lighting pasted word for word, constant light, end state, performance line, mouth closed unless lip_sync, no Audio: line, under 1,000 characters.
- Don't ask the generator for grain, VHS or glitch; don't burn titles, prices or captions into generated clips.
- Pick the model before the full run (`pick-model-before-full-run` skill).
- Yes on the ×2 estimate (see hub spend rule), 3-clip pilot, then the reference-match sample (hub, Reference-match sample gate) before batch spend.
10. Generate with allowed models only, per model not platform.
- Lip-synced shots (marked W in the shot plan: the character sings the words on camera) need a lip_sync vendor; else closed-mouth motion with the line as text off faces.
- One take per shot; retries follow the retry cap (hub spend rule).
- A shot still failing after two regenerations (retry cap) becomes a cutaway or moves down a tier.
11. QA action and camera. audio-check Part B and hair-lock before picking a face-visible take. Cut at divergence; never stretch a drifting take.
12. Beat-snapped cut sheet; on-screen text word for word.
13. 20–40 s excerpt against the song before the full cut. Assemble 1920×1080 24 fps. Mux wav at about −14 LUFS. Run picture edit, continuity, sound design if not none, cut-pace, pause and balance checks, then vertical cutdowns.
14. Safety and canon scan (no real likenesses, no stray text or logos, matches the locked character, world and style); re-run identity and hair-lock on master frames. Fix the source; don't paint over.
15. Score each 1–5, total 44/55 or more, nothing under 3. Video: V1 look fidelity, V2 character and world consistency (≤2 if any face-visible still fails identity), V3 beat sync, V4 motion and lip-sync quality, V5 pacing, V6 idea and ending. Audio: A1 hook, A2 vocal and mix clarity, A3 loudness (about −14 LUFS, true peak −1 dBTP or lower), A4 style fit, A5 arc and ending.
16. Fix the lowest score and re-render. Third fail: log why in 18.
17. Hand over. See hub H5.
18. run-log.md row; read the last 3 rows before the next run.

Clones:
- Record a clones yes/no on the lock sheet before building any for a face-locked lead.
- Every tile passes identity.
- 4–12 approved stills only.
- Identical copies.
- Screen-wall may mix wardrobe only.
- Use 1–3 times per video, at climaxes.
- Fewer than 4 approved stills: stop at the 2-up split or ask for more.
- Never fill a tile with an unapproved still or a new generation.
- One failing tile fails the wall.
- Swap an approved still.
- Never retouch a face.

Dance:
- 8-counts from measured audio (do not invent a map).
- Stop if BPM or downbeat is unconfirmed.
- One master clip per 8-count.
- Avoid floor work, lifts, partner contact, fast spins, crossing paths, very fast footwork.
- Unison by copying one clip.
- Mirrors by flipping (check text and asymmetry).
- Pilot 2–3 8-counts with a yes on the total before the batch (see hub spend rule).
- Hits within ~2 frames or re-trim or regenerate (retry cap).
- Adjacent shots may not have the same move and framing (run `qa/adjacent_shots.py` from the helpers repo).
- If the script cannot be run, the check is NOT RUN, never PASS.
- No lip sync on instrumental or on repeated words (glitch or flash instead).
