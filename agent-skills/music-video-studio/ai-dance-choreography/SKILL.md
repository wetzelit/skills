---
name: ai-dance-choreography
description: "Use when planning dancing in an artificial-intelligence (AI) generated video (a music video, group dance, synchronized formation, statues or clones dancing): beat-map the track into 8-counts, write the count sheet, set the energy arc and theme-fit of gestures, choose moves that generate reliably, and plan clone unison, mirrored pairs and freezes, before any dance clip is generated."
license: MIT
metadata:
  suite: music-video-studio
  version: "1.0.0"
---

# Artificial-intelligence dance choreography

> Part of the Music Video Studio skill set. The hub is the `music-video-studio` skill: its house rules H1 to H8, spend rule and posting rule (H5) apply here. "Hub spend rule" and "hub H5" below mean those sections of the hub. Helper scripts (the `qa/` and `scripts/` files named in these skills) are in the helpers repo: https://github.com/wetzelit/music-video-studio-helpers . If a named script cannot be run, that check is NOT RUN, never PASS.

## Terms used in this skill

- AI: artificial intelligence.
- BPM: beats per minute.
- DAW: digital audio workstation.
- H3: the hub rule that characters default to warm, expressive and engaged.
- 8-count: a dance phrase of eight beats.

## When to use this skill

- Use when a video needs planned dancing, formations, clone unison or mirrored pairs.
- Do the planning as text and get the user's sign-off before any paid generation (hub spend rule).
- If the master audio is missing, stop and ask; do not invent a beat map.

## Required inputs

- Master audio (a path or link) for the track.
- Target BPM if already known (otherwise measure in step 1).
- Whether the piece uses clones, mirrored pairs, a lead and group, or a solo.

## 1. Beat-map the track into 8-counts

1. Measure the BPM, and the downbeat time of the first count 1, with a beat tracker (for example a local library such as librosa, example only, not required) or from the DAW. Confirm both by ear against the waveform.
2. One 8-count lasts 8 × 60 / BPM seconds (for example, 3.33 seconds at 144 BPM).
3. Number the 8-counts from the first full downbeat as 1 through N. Any lead-in before that downbeat is row 0. The start of 8-count n is first_downbeat + (n − 1) × length. Check the last row against the track length; an off-by-one error shows up as an end time past the end of the track.
4. Mark the section boundaries (intro, verse, chorus, bridge, outro) on 8-count lines. If the last row runs long because of a held note or a freeze, record its real length.
5. Save the beat map as a table showing 8-count number, start and end times, section and lyric.

If the beat tracker and ear disagree by more than about 2 BPM, or the first downbeat cannot be confirmed on the waveform, stop and ask the user which BPM and downbeat to lock. Do not generate pilots on a guessed map.

## 2. Write the count sheet

Use one row per 8-count. The columns are: number, timecode, section, lyric, the lead's moves, the group or formation moves, the formation shape, and any freeze or hit. Give the moves by count (1–2, 3–4, 5–6, 7–8) in plain words such as step, hit, arm wave, head snap, shoulder roll, lean or pose. Repeat a phrase for every repeat of the chorus, because repeated phrases read as choreography and reuse master clips. Every 8-count ends in a position the next one can start from cleanly.

## 3. One master clip per 8-count

- Each 8-count is generated or restyled as one master clip that is a little longer than the 8-count, then trimmed to the beat. Never ask one generation to cover several 8-counts, because the timing drifts.
- The most reliable base is real footage: someone films the moves to a click track, and video-to-video restyles it into the characters. Text-to-video or image-to-video dancing rarely holds the beat. Video-to-video is often the costliest method per second, so restyle one 8-count in the pilot before any batch. A named vendor is an example only, not required; use the method recorded in the user's vendor profile.
- Lock the tempo in the edit. Trim each clip so its count 1 lands on the beat-map time, and judge the sync by the hits (the accented counts), not by every frame.

## 4. Moves that generate well, and moves to avoid

These usually render well: upright footwork in place, arm and hand shapes, head snaps, shoulder and chest isolations, leans, slow turns of a quarter turn or less, held poses and freezes, steps forward and back in a lane, and simple level changes such as a bend or a plié.

These usually render badly, so avoid them:

- Floor work, such as rolls, slides and knee drops. The body meets the floor in strange poses, limbs melt into the ground, and the model loses track of which leg is which.
- Lifts. Two bodies carrying weight together confuse the model about where one body ends, so hands sink into torsos and the lifted person floats or slips.
- Partner contact, such as holds, hand-in-hand moves and spins together. Touching bodies merge, and fingers and arms fuse at the contact points.
- Fast spins. The face and back swap too fast for the model to keep identity, so the face changes, or the head turns without the body, and motion blur smears.
- Crossing paths. When dancers pass in front of each other, one hides the other, and the model swaps or merges them and comes out of the overlap with the wrong costume or face.
- Very fast footwork and jumps. Feet slide or skate, and landings lose contact with the floor.

When a move has to change, keep the musical accent and swap in a safe move that lands on the same count.

## 5. Energy arc, speed and meaning

- Hook with contrast, not a slow warm-up move. Open a section with a dead-still hold: every figure stares straight into the lens, only breathing and blinking. Stillness reads as intent; a slow bow or slow lift reads as filler.
- Arc: still, then slow, then hard. Stillness, then one slow groove (a sway or breath-like rock), then fast hard hits. Keep exactly one slow moment per section so the hits land harder by contrast.
- Default speed is fast. Outside the one slow moment, put a sharp move on every count (1 through 8), a quick snap then a dead-still hold, not one move per two counts. Write "fast, sharp hits on every beat, no slow motion" in the prompt and name a move for each count.
- Gestures must fit the theme. Before locking a move, ask what it means to a viewer. Arms raised overhead, palms up, or gazes tilted upward can read as worship or an appeal to the supernatural; avoid them unless the theme wants that. For a theme about human reason and creativity, use human-agency gestures instead: a finger tap to the temple, an open palm offered to the camera, a point at the lens, a fist pump at chest height. Write "every gaze stays level on the camera" when upward looks would be off-theme.
- Name shapes the model can actually make. A "V" or other geometric shape needs explicit arm angles and hand height; if the shape is not legible in the test clip, swap it for a gesture rather than retrying the same words.
- Review clips shown to the user may carry a burned-in elapsed-time counter in a corner away from faces, matching the timestamps in the review message.

## 6. Clone unison and mirrored pairs

- Unison clones. Generate one dancer's clip once and copy it to each position in the edit. Clones are identical copies: no random scale, size or brightness changes; figures in one row stand at the same height, and only true camera perspective changes size between rows (also a standing rule in `video-lock-sheet`). This stays in sync and costs almost no extra paid units. Do not generate each clone separately. Face-locked leads still need a clones yes or no on the lock sheet; see `clone-multiplication-montage`.
- Mirrored pairs. Flip the master clip horizontally for the partner, so they are exactly mirrored. Check for anything that would read wrong when flipped, such as text, asymmetric costume details or a part on one side.
- The lead and the group are separate passes, with the lead on top. Keep each dancer in their own lane so no one crosses another.
- Formations. Use simple shapes such as a triangle, lines, a V or a block, with clear space between dancers so composited copies never overlap.

## 7. Freezes and holds

- Put a freeze on a hit (count 1, or count 8 of the section end) as a held pose in the base footage, or as a frame hold in the edit. A frame hold is cheaper and in perfect sync.
- Use the ending freeze as the final pose. Plan a slight breath, ember or light movement on a held frame so it does not look broken.

## 8. Sync and quality gates

- Watch every clip against the beat-map overlay before assembly. If the hits land more than about two frames off, re-trim; if they are still off, regenerate (hub spend rule, regeneration cap).
- Do one identity check per clip: face, costume and props stay correct through the move. H3 applies whenever a person or character is on screen.
- The pilot is two or three 8-counts, reviewed with `video-cut-review`, then shown to the user with the credit or cost estimate. The paid batch needs the user's yes on the exact total shown (hub spend rule).
- No lip sync during instrumental or silent stretches. For repeated words, use a glitch or flash repeat instead of lip sync on every repeat.

## Return

A count sheet and beat map (text), a list of moves flagged for AI risk with swaps, the clone and mirror plan, the pilot plan with a cost estimate, and a camera plan if the job has one.
