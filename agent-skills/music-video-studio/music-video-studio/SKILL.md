---
name: music-video-studio
description: "Use when / Read first on any video job: planning and making music videos, cinematic topic videos, narrated explainers, and edits of existing footage with AI (artificial intelligence) tools. Holds the house rules (test clip first, no text over faces, warm expressive characters, figure realism, never post without a yes, minimal vendors, no real likenesses), the spend rule, the reference-match sample gate, the ear-check list, take naming, and the checker. Then follow its route to the pipeline and check skills."
license: MIT
metadata:
  suite: music-video-studio
  version: "1.1.0"
---

# Music Video Studio (hub)

> Helper scripts (the `qa/` and `scripts/` files named in these skills) are in the helpers repo: https://github.com/wetzelit/music-video-studio-helpers . If a named script cannot be run, that check is NOT RUN, never PASS. All helper scripts: exit 0 is PASS (or SKIP / N/A), exit 1 is FAIL, anything else is NOT RUN, never PASS.

## Terms used in this skill

- LUFS / LU: loudness (Loudness Units relative to Full Scale).
- LRA: loudness range.
- dBTP / TP: true-peak level, in decibels true peak.
- BPM: beats per minute.
- MAR: mouth aspect ratio; mouth opening divided by mouth width, from face landmarks.
- WCAG: web accessibility contrast standard.
- CTA: call to action.
- HUD: on-screen heads-up display graphics.
- AI: artificial intelligence.
- QA / QC: quality assurance / quality control.
- UI: user interface.
- srt / vtt: caption file formats.
- WAV / MP3 / MP4: audio and video file formats.
- H.264 / AAC: video and audio formats; AAC-LC (Low Complexity) is an AAC profile; yuv420p is the usual 8-bit video colour format.
- mcp: a connected app tool (Model Context Protocol).
- API: application programming interface.
- TBD: to be decided (ask, never guess).
- N/A: not applicable.
- Foley: everyday sound effects matched to visible action.
- rgbashift: a colour-fringe finish effect.
- luma: brightness.
- ffprobe / ffmpeg: free local tools for reading and editing media.
- blackdetect / freezedetect / silencedetect / ebur128: ffmpeg filters for black frames, frozen frames, silence, and loudness.
- demucs: a local stem splitter.
- Remotion and Blender: local render tools.
- SVG / HTML: markup used for motion graphics and text.
- fps: frames per second.
- 1080p60: video 1080 pixels tall at 60 frames per second.
- px: pixels.
- ms: milliseconds.
- dB: decibels.
- kHz: kilohertz.
- Mbps: megabits per second.
- VHS: a tape-look finish effect.
- mux: combine video and audio into one file.
- Node: the JavaScript runtime used with Remotion.
- 8-count: a dance phrase of eight beats.
- pip: Python's package installer.
- H1–H8: the house rules in this skill (H5 is the posting rule).

## How skills call tools

Skills call capabilities (generate_still, image_to_video, text_to_video, lip_sync, frame_control, upscale, generate_song, split_stems, voice_tts, align_words, edit_assemble, render_text_overlay, measure_audio, measure_video), never vendor names. vendors.yaml picks vendor, model, and method. Read vendors.yaml from the path saved as vendors_yaml_path (the user's chosen save location, also recorded in the project notes); if it does not exist, run the `video-vendor-setup` skill first. The vendor-neutral tool layer and an example mapping (Suno and Runway as examples only, neither required) are in `video-vendor-setup`, `references/capability-mapping.md`.

Route: `references/getting-started.md` (first conversation). Pipelines: `music-video-pipeline`, `cinematic-video-pipeline`, `explainer-video-pipeline`, with `lyric-scansion`, `text-overlay-styles` and `pick-model-before-full-run`. Checks: `video-edit-check`, `video-lock-sheet`, `audio-check`. Channel plan: `channel-slate`. First run, or a vendor, cap, or house-look change: `video-vendor-setup`. To understand a video link: Watch and summarize, below.

## House rules

A vendor swap cannot turn these off.

- H1 Test clip first. Once the concept is locked, make a short test video (music videos and any singing or speaking character: the reference-match sample) and get the user's yes before any full generation run.
- H2 No text over faces (face boxes from measure_video). An exception needs the user's explicit yes for that one shot, logged in the lock sheet.
- H3 Warm, expressive characters by default (alive eyes; a slight natural smile or a natural open laugh is welcome; only a fixed, posed, wide toothy grin stays out).
- Flat no-emotion wording (serious neutral, no smile, stoic, blank, deadpan, expressionless) is banned unless the user explicitly asked for it.
- Before generating, run `scripts/flat-emotion-check.sh` from the helpers repo on the prompt, lock, and character files: exit 0 PASS, exit 1 FAIL (mark a user-requested line with the literal marker `owner-asked-flat`, which the script looks for), anything else NOT RUN, never PASS.
- "Lips closed" on non-singing shots is mouth control and is fine.
- Before anything visual goes to the user, a reviewer asks "alive, warm and engaged, or flat?"
- Flat fails and is redone like an identity failure (retry cap, Spend); log it next to the identity check.
- H4 Figure realism. Any still or clip with people or figures ships only with the figure realism sheet in the `video-lock-sheet` skill. Every row that runs PASSes; rows that cannot run are NOT RUN with crops attached, never PASS.
- H5 Never post or upload without the user's explicit yes on that exact post. This is the one posting rule.
  - Sending a file or message to anyone other than the user needs the same explicit yes.
  - Every deliverable is a draft handed back as a file.
  - To post or upload, show the user the exact post (title, text, file, visibility, destination) and wait. The only yes is the user's own explicit written yes on that exact post. Silence, a yes to something else, or a general "go ahead" is not a yes.
  - One yes per post: a yes on one post is not a yes on the next, and every retry, including after an error, needs a new yes. After an error, check whether it went through before asking again.
  - If the agent cannot show the post to a person and wait for the reply (for example, it runs unattended), it does not post or upload: it prepares everything and the user uploads it themselves.
  - Saving to the user's own storage (filing) is not posting.
  - `scripts/flat-emotion-check.sh` is a keyword aid: it catches the listed phrases and their common forms, not every rewording. The agent never posts or publishes on its own; the user's own explicit yes is the only way anything goes public, so a missed keyword cannot post anything.
- H6 Minimal vendors.
- Use only vendors and models vendors.yaml allows, checked per model, not per platform.
- Check the never list on every call.
- Never add a vendor without a short reason and the user's yes; default to a feature of a vendor already in use.
- Never sign up, top up a balance, or change a plan (the user does that).
- Local tools (ffmpeg, Remotion, Blender, a local aligner) are not vendors; check each licence before commercial use.
- H7 No real likenesses: no real people's faces or voices, celebrity likenesses, named characters, logos, or recreated film shots, unless the user owns the rights and says so.
- H8 Decisions go to the user with the image: one numbered choice with the matching contact sheet or still. Never ask about a visual without the image.

## Spend

- spend_caps in vendors.yaml (one per currency or account; copied into lock sheet spend_cap) default to 0.
- Before any paid call, show shot count, clips and stills planned, and estimated cost (money or the vendor's usage units) per capability (units × unit_cost, with source and date; re-check a price older than 30 days).
- Paid stills count like clips. A song Create counts against the song account's cap.
- Any paid unit, or anything over a cap, needs the user's yes on the total shown. The yes covers the shown estimate: the billed amount may be lower, and is never higher without a new yes. Silence is not a yes. With no yes, hand over copy-ready prompts and stop.
- Track spend at every milestone (song locked, board approved, stills, clips, master, cutdowns). Stop and ask before crossing the cap.
- Regeneration cap (the retry cap): takes_per_shot first takes (default 1) plus at most two regenerations per shot, for every cause (identity or lock FAIL, a flat face, a beat miss, colour drift, a failed figure-realism or motion-readiness check), inside the approved estimate.
  - Every "redo" or "regenerate" means this cap.
  - Song Creates use song_create_retries (setup).
- If monthly_cap is set, add up the month's billed spend (from the provider's bill, recorded in the run logs) and stop and ask before crossing it. After the cap, show the best take, the failed prompts, and the extra cost, and ask.
- If a call errors or times out, check whether the asset was produced before resubmitting, so nothing is paid for twice.
- Quote actual spend only from the provider's bill.

## Reference-match sample gate (hard gate, before any batch spend)

For every music video and any piece with a singing or speaking character, after the song, lock sheet, and references exist, before batch stills-to-motion or clip generation:

1. Re-watch every reference the user gave and write, with timestamps, how much vocal time shows lip-sync on screen, performance between lines, overlay style and timing, and cuts per bar in verse and chorus; save Reference-Breakdown_vYYYY.MM.DD.md.
2. Build a 15–20 s sample on the real master vocal, lip-synced to the actual sung words with lip_sync (pilot one window first), kinetic overlays timed word by word, and the reference's pacing, on a stretch that holds a hook line — or, if lip_sync is none, closed-mouth motion with the sung line as on-screen text kept off faces, timed word by word, and say plainly the finished video will not be lip-synced.
3. Show the sample next to matching reference frames (full size), the batch cost estimate, and the lip_sync model (or "none").
4. The user approves the sample before the batch runs — no yes, no batch spend; if it misses the reference, fix and re-show; don't scale a miss.

## Reference-match check (after a piece is built from a reference)

Run this after a prop, set piece or shot is generated or rebuilt from a reference (the test clip and batch generation), and before the edit and review checks. Skip it when nothing in the job was built from a reference.

1. **Pair.** For each rebuilt prop, set piece or shot, take its clearest frame and its source reference frame (from the lock sheet references or the shot-by-shot breakdown). Put the two side by side at the same size on one labelled sheet, in `reference-match/` under the project folder.
2. **Score** each pair 0 to 3 on four lines: shape and proportions; layout and placement; color and light; details (textures, markings, small objects). Pass bar: every line 2 or higher, and 10 or more of 12 in total.
3. **Optional pre-check.** A decision model may score each line on each side-by-side sheet (range 0 to 3, pass at 2 or higher). It only points at misses. A fresh checker that did not make the piece confirms the scores. If the pre-check cannot run, record NOT RUN with the reason in the run log, do not switch to another model, and let the fresh checker score the pairs against the same bar.
4. **Misses** (any line under 2, or under 10 of 12) go back to the maker with the lowest line named, are regenerated, and are checked again. At most 3 rounds; after that, show the piece to the user only with the open gap named, and never call it passed. Regeneration spend stays inside the approved batch estimate.
5. **Log** each pair's sheet path, four scores, total, rounds and PASS or FAIL in the project run log.

Not the same as `reference-diff-gate`, which diffs text and format deliverables against a locked spec, not pictures, or `video-cut-review`, which judges the assembled cut later. This check never replaces either. The reference-match sample gate above stays the approval before batch spend; this check scores each piece on its own.

Idea: @echtzeittokyo's AI (artificial intelligence) rebuild of a film apartment set, which compares each prop with its reference ([X post](https://x.com/echtzeittokyo/status/2132880266549174458)). Idea only; nothing from it is installed.

## Ear-check list (every song take, video, or audio cut handed to the user)

Never hand over a cut with only "sounds good" or "looks good." Up to 5 timestamped spots the checks flagged (lyric mishearings against the dated lyric sheet, slurred lines, beat drift, cut-to-beat misses, identity drift, motion glitches, text errors, audio pops).
- Each gets an ~8 s clip starting ~3 s before the spot and one line on what to listen or look for.
- If nothing is flagged, still give the 2 most important moments (hook or opening, and the ending).
- Log what the user heard at each spot.
- A misheard hook line is fixed before stills or motion are timed to that take.

## Take and file naming

Every song take gets one unique name used in the vendor title, the conversation, the log, and the metadata: <Song> v<lyrics version> R<run #><take letter>.
- A new full run increments R.
- Section edits keep the parent name plus -e<n>.
- Never call a take just "Take A/B" across runs.
- File names: no spaces, hyphens between words, underscore before vYYYY.MM.DD; a second version the same day adds a letter.
- Display titles keep spaces.

## Checker and status

- Fresh check: at each hard gate (shot plan, stills, the full set of motion prompts and pilot, picked takes, master), the maker writes a self-score, then a fresh check (a subagent with no shared context, or a new session if the agent cannot start subagents) scores the output against the job's rubric.
- Default rubric: score out of 10, pass at 8/10; below that, revise and resend, at most 3 passes, then deliver with the gap named. A self-score never counts as the check.
- Hard fails: stale results reused; an unapproved send, spend, or delete; a missing log row; an unsourced number or name; contradicting a lock.
- Status gate: before saying how many steps remain, or that the next step is the render, ship, or final export, rebuild the list from the project's pending.md (created at start; never rebuilt from recollection).
  - Write numbered remaining steps (user, waiting on yes/no, cost or unknown, due date) plus one Done line.
  - Have a fresh check confirm it against pending.md.
- Checks run inside the job's own agent. The user gets one status per milestone. Decisions go as numbered choices (H8).

## Filing

The agent's working disk can be wiped. At the end of a job, copy the master, cutdowns, lock sheet, run log, and evidence sheets to the user's chosen durable storage (filing in vendors.yaml) and link those copies. Copy, don't post: handing a copy to a public place counts as posting (H5).

## Watch and summarize a video link

- Use when someone sends a video link and the ask is to understand it. A bare link counts. To cut clips, stills, or captions, use the `video-edit-check` skill.
- Watch or read the video; do not invent points from the title or a blurb. For a long video (over ~15 min), read the timestamped transcript first, find the moments that answer the ask, and look closer only there. Cite each point with its timestamp.
- If the video can't be reached or has no transcript and can't be downloaded, say exactly that and stop; a summary from the title or comments is not a fallback.
- Reply as a bulleted list of key points, no prose recap. If the video states a CSF (qualitative critical success factor) or a KPI (quantitative key performance indicator), give each its own bullet labelled CSF or KPI. Keep the list to what the video actually said; drop a point you cannot source.
- If the user keeps a notes location (filing), save the link and key points there; update an existing entry for the same link instead of adding a second. Ask before writing if the location is unclear. A video that could not be watched is not saved.

