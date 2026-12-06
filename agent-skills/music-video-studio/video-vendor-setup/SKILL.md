---
name: video-vendor-setup
description: "First-run and change setup for the vendor-neutral tool layer of the Music Video Studio skills: records which vendor, model and method fills each capability (stills, image-to-video, lip sync, song, stems, alignment, voice), spend caps, allowed and never lists, filing location, and prerequisites in a vendors.yaml file. Use on first run, or when adding or changing a vendor, a cap or the house look. Not for use while making a video."
license: MIT
metadata:
  suite: music-video-studio
  version: "1.0.0"
---

# Video vendor setup

> Part of the Music Video Studio skill set. The hub is the `music-video-studio` skill: its house rules H1 to H8, spend rule and posting rule (H5) apply here. "Hub spend rule" and "hub H5" below mean those sections of the hub. Helper scripts (the `qa/` and `scripts/` files named below) are in the helpers repo: https://github.com/wetzelit/music-video-studio-helpers . If a named script cannot be run, that check is NOT RUN, never PASS.

## Terms used in this skill

- QA / QC: quality assurance / quality control.
- mcp: a connected app tool (Model Context Protocol).
- API: application programming interface.
- ffprobe / ffmpeg: free local tools for reading and editing media.
- demucs: a local stem splitter.
- fps: frames per second.
- Node: the JavaScript runtime used with Remotion.
- pip: Python's package installer.
- Remotion: a local render tool.
- MediaPipe: Google's free face-landmark library, used by the face checks.

Fills vendors.yaml (vendor, model, method per capability). Helper setup notes and vendors.example.yaml live in `vendor/` in the helpers repo (fetch it on first run; the web address is in the note at the top of this skill). Write vendors.yaml in the user's chosen save location, record that path as vendors_yaml_path in the project notes, and file a copy there. Never signs up, tops up a balance, or upgrades; the only paid step is the optional smoke test (step 7), with a yes. Do not use while making a video.

Fixed rules:
- test_clip_first and approval_before_publish always on.
- Caps start at 0.
- Only the user raises one by naming a number.
- A cap is a ceiling, never a yes.
- Quality gates (test clip, spend yes, warm faces, figure realism, lip-sync, cut pace, no text over faces, H5) run whatever vendor is picked.
- Never ask for, store, or echo an API key, password, or payment card number in the conversation or vendors.yaml.
- Keys live in the vendor's own connector sign-in.

Ask one question at a time. Never guess. Silence or "skip" means vendor: none.

1. Allowed and never lists (vendors or countries). Check later answers against both, per model, not per platform. If you cannot tell who made a model or where, mark unknown, treat as not allowed while any never entry is set, and ask the user.
2. Spend caps (see hub spend rule): default 0; one cap per account as {unit, amount}; generate_song against the song cap; with no song cap, every Create needs its own yes. Then: monthly_cap (default none); takes_per_shot (default 1). Stop at the cap mid-run and report what was made.
3. Capabilities in order: generate_song → split_stems → generate_still → image_to_video → lip_sync → frame_control → upscale → text_to_video → align_words → voice_tts (optional).
   - Reuse one tool across jobs when the user says it covers them.
   - For each: tool; method (mcp / browser / manual / local); unit_cost with source and checked_on (unknown until confirmed).
   - For image_to_video and lip_sync: record supports (end frame / audio); unknown = false.
   - For image_to_video: model = volume model; face_lock_models for close-ups (else close-ups use model and the user is told).
   - If lip_sync is set and split_stems is none, offer the song vendor's stem tool or a manual split (paid splits need a yes), or local demucs (install only with a yes); if all declined, keep split_stems: none and use closed-mouth motion.
4. Connector check (free).
   - Confirm each mcp namespace is ready; never route around a missing connector (pending_connect: true; treat as vendor: none until connected).
   - Record plan and billing_mode from a free status tool only; never spend to find out.
   - Flag when connector calls bill differently from the app (a flat-rate app mode may still charge for connector usage).
   - If the plan lacks the model, mark vendor: none; never open checkout or upgrade.
   - If the balance is below one test clip, say so before planning a job.
5. One question each (silence keeps the default):
   - house_look: saved values, or probe_each_job; a saved look requires one probe still and a yes before the first paid clip (see hub spend rule).
   - Characters: own, or a consent note; never generate a real person's face or voice without it.
   - Filing: chat_only or a folder or page the user names; file or hand back anything worth keeping.
   - Approvals: the user alone; no second approver; silence is not a yes; H5; hand the file back by default.
   - default_format (16:9, 24 fps).
   - Song Create (if generate_song is set):
     - Default: the user presses Create.
     - Offer the agent pressing Create only when method is mcp and the user opts in.
     - Even then, only after yes for that song.
     - One Create per song.
     - song_create_retries: 1 allows one extra Create only if every take from the first fails QA.
     - Never top up a balance or upgrade a plan.
     - Publishing a song is posting (H5).
     - Record generate_song.unit_cost against the song cap.
   - Defaults stated, not asked:
     - sound_design none unless the user asks on that job
     - lip sync uses the isolated vocal stem, never the full mix, on by default for a face-visible sung or spoken line
     - no lip_sync vendor → say so, closed-mouth motion, text off faces (performance video, not lip-synced)
     - pacing_profile default (floor 2.8 s, aim 2.8–3.8 s, slower still passes; 2.2 s floor only on fast)
     - render_host local
6. Prerequisites (install nothing without a yes).
   - ffmpeg/ffprobe.
   - Python numpy, opencv-python (imported as cv2), mediapipe (pip only with a yes), from the helpers repo's requirements.txt.
   - Download MediaPipe's official face landmarker model from https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task into the helpers repo's `qa/models/face_landmarker.task`, or save face_model_path and set FACE_LANDMARKER_TASK.
   - Until those tools, packages, and the face model are in place, face checks are NOT RUN, never PASS.
   - Local split_stems: check demucs.
   - Never claim lip sync is ready without demucs.
   - Music videos require align_words (or a manual timing sheet).
   - Styled text: Node and Remotion (read Remotion's licence before commercial use) or ffmpeg drawtext.
7. Smoke test only with a yes on the shown cost of the smallest unit. Log in smoke_tests. No yes means skip.
8. Write vendors.yaml (active_profile: `owner` only; that is the profile name the helper example file uses) in the user's chosen save location, record the path in the project notes (vendors_yaml_path), and file a copy. Summarise each capability, caps, plan, billing mode, house look, filing, format, song Create, prerequisites, and defaults. Give a rough cost for a 20 s test clip and, if lip_sync is set, a 15–20 s sample. Ask the user to correct anything wrong.

- Refuse: do not substitute or sign up if vendor is none, on never, or outside allowed_vendors; offer step 3 or a path without that capability.
- Switch later: re-run steps 3–4 for that capability, offer step 7, comment out the old block with today's date.
- Done when:
  - every capability has a vendor or vendor: none
  - paid vendors have plan and billing_mode (or unknown)
  - spend_caps, house_look, filing, default_format, song_create saved
  - vendors_yaml_path filed
  - prerequisites reported (face_model_path if needed; a stem splitter named if lip_sync is set)
  - mcp checked or marked not connected
  - every unit_cost has source and date or unknown
  - no smoke test without a yes
  - no secret written
  - the user saw the summary

## Example mapping

See `references/capability-mapping.md` for an example table that fills each capability (Suno and Runway as examples only, neither required).
