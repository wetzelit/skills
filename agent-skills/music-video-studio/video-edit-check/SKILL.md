---
name: video-edit-check
description: "Edits, exports and quality-checks video: modes for edit and export, stills and clips at a named range, and highlights from long recordings; finishing specs, quality control (QC) with ffmpeg checks, cut-pace gate, picture edit, light continuity, sound design, lo-fi finish, vertical cutdowns, and the storyboard audit that blocks paid generation. Use when working from footage that exists or before approving a cut."
license: MIT
metadata:
  suite: music-video-studio
  version: "1.0.0"
---

# Video edit and checks

> Part of the Music Video Studio skill set. The hub is the `music-video-studio` skill: its house rules H1 to H8, spend rule and posting rule (H5) apply here. "Hub spend rule" and "hub H5" below mean those sections of the hub. Helper scripts (the `qa/` and `scripts/` files named below) are in the helpers repo: https://github.com/wetzelit/music-video-studio-helpers . If a named script cannot be run, that check is NOT RUN, never PASS.

## Terms used in this skill

- LUFS / LU: loudness (Loudness Units relative to Full Scale).
- LRA: loudness range.
- dBTP / TP: true-peak level, in decibels true peak.
- WCAG: Web Content Accessibility Guidelines.
- EBU: European Broadcasting Union.
- ITU-R: International Telecommunication Union Radiocommunication Sector (ITU-R).
- BS.1770: the ITU-R loudness recommendation (BS.1770).
- ATSC: Advanced Television Systems Committee.
- HUD: on-screen heads-up display graphics.
- QA / QC: quality assurance / quality control.
- UI: user interface.
- WAV / MP3 / MP4: audio and video file formats.
- H.264 / AAC: video and audio formats; AAC-LC (Low Complexity) is an AAC profile; yuv420p is the usual 8-bit video colour format.
- TBD: to be decided (ask, never guess).
- Foley: everyday sound effects matched to visible action.
- rgbashift: a colour-fringe finish effect.
- luma: brightness.
- ffprobe / ffmpeg: free local tools for reading and editing media.
- blackdetect / freezedetect / silencedetect / ebur128: ffmpeg filters for black frames, frozen frames, silence, and loudness.
- 1080p60: video 1080 pixels tall at 60 frames per second.
- px: pixels.
- dB: decibels.
- kHz: kilohertz.
- Mbps: megabits per second.
- Blender: a local 3D render tool.
- HH:MM:SS.mmm: hours:minutes:seconds.milliseconds.

Modes: A edit and export; B stills and clips at a named frame or range, with caption and alt text; C highlights from a long recording (20–90 s, 9:16 unless asked, captioned, no mid-sentence cuts, no clips whose key line falls in an unclear transcript span). Lo-fi finish and vertical cutdowns are finishing passes. A plain resize is mode A. A new vertical topic video uses the `cinematic-video-pipeline` skill.

Rules for every mode:
- Never overwrite, rename, or delete the source.
- Every render is a new dated file.
- Never invent shots, quotes, speakers, or timecodes.
- Timecodes are HH:MM:SS.mmm from source start.
- Log segments.
- Every deliverable is a draft by default.
- Posting: see hub H5.
- Never delete without an explicit yes.
- Finish to the specs below.
- If ffprobe shows a missing stream or a duration far short of the ask, report it and stop.
- Also file to durable storage.
- If a public link needs a sign-in or blocks the download, stop and ask for the file; never work around it.

Finishing specs:

- No letterbox.
- Presets: 9:16 1080×1920, 4:5 1080×1350, 1:1 1080×1080, 16:9 1920×1080.
- Encode: H.264 MP4, High Profile, yuv420p, Fast Start; bitrate at least the YouTube guide (1080p60 about 12 Mbps); AAC-LC 48 kHz stereo; no clipping, no watermark.
- Loudness: social and music −14 LUFS integrated, true peak −1 dBTP or lower; spoken word −16 LUFS; motion-design / UI −24 LUFS, TP −2 dBTP, LRA 11. Measure loudness with a meter that follows Recommendation ITU-R BS.1770. −24 LUFS with true peak −2 dBTP is the United States (US) broadcast target in ATSC (Advanced Television Systems Committee) A/85; the European Broadcasting Union (EBU) R 128 target is −23 LUFS with true peak −1 dBTP. The −14 and −16 LUFS levels are common streaming and podcast norms, not part of either standard.
- Captions whenever speech is present; subtitle file beside the render; real text, Web Content Accessibility Guidelines (WCAG) contrast ≥4.5:1 normal, ≥3:1 large; on 9:16, key text in the middle third; no flashing more than 3 times per second (the WCAG three-flashes guidance).

QC:

- Watch the full render; ffprobe and extracted stills; no placeholder or private information.
- Then local checks: blackdetect, freezedetect, silencedetect, ebur128.
- `qa/cuts.py` from the helpers repo (counts the real cuts, ignoring a static HUD and fades to or from black).
- `qa/zoom_trend.py` on every picture shot that holds a camera move (a restart, bob, reversal, or loop can pass a scene detector). A zoom_trend.py FAIL is fixed by choosing a different span, not excused; re-run after any trim.
- If cuts.py or zoom_trend.py cannot be run, that check is NOT RUN, never PASS.
- A failing render is re-rendered under a new dated name; never sent with a caveat.
- Then the cut-pace gate on the 20–40 s excerpt and again on the master.

Cut-pace gate (hard):
- Fail if average shot length (excluding holds and title or graphic cards) is shorter than the profile floor (slow 5 s, default 2.8 s, bar-cut 3 s, fast 2.2 s).
- Fail if cuts per minute exceed shot_budget (default 16–21/min, average 2.8–3.8 s) by more than 10%.
- Fail if two consecutive sung-line shots are both under 1.2 s and are not a declared hit or slam.
- Recut to the profile; do not send a too-fast cut with a note.
- Run qa/gates.py cut_pace on the shot list.

Picture edit:
- Rank by performance and story, not cost.
- Land the peak on the hook downbeat.
- Hold the lead's face through at least one full bar at the peak.
- Cut on action; consistent eyelines.
- No three same-size shots in a row.
- No two adjacent picture shots with the same camera move and the same framing (run `qa/adjacent_shots.py` from the helpers repo; re-check after a drop; if the script cannot be run, the check is NOT RUN, never PASS).
- Leave a beat after a strong sung line unless a slam is marked.
- Cut weak shots even if paid.
- Never overrides cut-pace.

Light continuity:
- After assembly, before lo-fi and text.
- Flag luma or warm/cool jumps over continuity defaults 20 and 7 (planned changes exempt).
- Fix toward the scene median with free ffmpeg.
- Re-check faces; if the correction is more than twice the tolerance, or skin drifts, regenerate the still (retry cap).
- The eye test wins when it disagrees with the numbers; log that.
- Run qa/gates.py light_continuity.

Sound design:
- Only when sound_design is not none.
- No new vendor.
- At most one transition sound per section change.
- Foley only on visible action.
- Never over a sung hook word.
- Duck under the vocal.
- Peaks at least 6 dB under the music.
- Then re-run the balance check.
- The user can drop the layer with one word.

Lo-fi finish:
- Only the lock-sheet level; do not pick one.
- Cap rgbashift on face shots (default 2 px).
- Glitch hits 4–12 frames; never across a sung hook word.
- Text after the finish unless text should degrade too.
- QC 3 face frames against the locked eye close-up.
- Re-run from the pre-finish master.
- Never overwrite that master.

Vertical cutdowns:
- Never overwrite the 16:9 master.
- If deliverables, safe areas, asymmetry, or lead_type is missing, stop and ask.
- Never crop through a face; every asymmetric feature stays visible.
- Re-place text off faces, lower-middle safe zone, top and bottom ~15% reserved.
- A generated replacement counts against spend_cap and the retry cap.
- A failing shot is not delivered with a note.

Don't shoot or script new video, pick a look, or generate unfilmed frames. Posting: see hub H5.

Storyboard audit must pass or fail closed before paid generation. Gates that fail and block spend:

- times gap or overlap
- a cut off-beat that is not a declared hit
- planned average shot length (excluding holds and title or graphic cards) misses cut-pace floors (slow 5 s, default 2.8 s, bar-cut 3 s, fast 2.2 s) or budget, or two consecutive sung-line shots under 1.2 s without a slam
- a sung line with the lead on screen has neither a lip-sync shot nor an overlay or graphic carrying the line, or a span of 2 seconds or more has no sung word, planned motion or overlay and is not a marked hold (dead air)
- a repeated word or short phrase inside 2 seconds is planned as a fresh lip-sync on each repeat
- hook missing at ~1 s or premise not on screen by 3 s
- a hook line spans a cut
- missing or over-cap graphics
- identity fail
- two clocks
- panel cap exceeded
- lead share below target
- planned paid seconds over the cap
- sung window outside model limits or not starting in a word gap
- the same still on two shots that are not one moment
- the same treatment twice in a row
- adjacent picture shots with the same move and framing
- a placeholder
- status is hold and the board plans render or spend
- look is TBD or has no user pick (look probe first; the test clip is a paid clip, so it is shot in the picked look; the probe never opens spend by itself)
- design-components has no user confirmation on record and the board plans any generation
- a full-run step has no user-approved test clip on record (test first)
- wrong figure count or formation
- positions not from structure_source (where the formation positions come from: a Blender scene or a measured reference frame)
- a formation shot from text only, with no depth or outline pass
- a tool or model outside allowed_vendors or on the never list
- a missing performance line, or 3+ shots in a row with one emotion word and no held mood
- adjacent stills break continuity without a planned light change
- the board is older than the current lock sheet or structure_source

A missing field is todo: ask, never guess. Re-run gates before each take. No paid generation while any gate FAILS, look is unpicked, or status is hold.
