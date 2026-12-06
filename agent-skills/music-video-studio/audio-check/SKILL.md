---
name: audio-check
description: "Audio checks for song-driven video: Part 0 before song generation, Part A stutter, stems, word alignment, pause and balance checks before picture, Part B lip-sync quality and mouth-to-vocal checks after sung clips, and the song master check with a release checklist. Use after a song exists, before shot timing, and again on the muxed master."
license: MIT
metadata:
  suite: music-video-studio
  version: "1.0.0"
---

# Audio checks

> Part of the Music Video Studio skill set. The hub is the `music-video-studio` skill: its house rules H1 to H8, spend rule and posting rule (H5) apply here. "Hub spend rule" and "hub H5" below mean those sections of the hub. Helper scripts (the `qa/` and `scripts/` files named below) are in the helpers repo: https://github.com/wetzelit/music-video-studio-helpers . If a named script cannot be run, that check is NOT RUN, never PASS.

## Terms used in this skill

- LUFS / LU: loudness (Loudness Units relative to Full Scale).
- LRA: loudness range.
- dBTP / TP: true-peak level, in decibels true peak.
- BPM: beats per minute.
- MAR: mouth aspect ratio; mouth opening divided by mouth width, from face landmarks.
- WAV / MP3 / MP4: audio and video file formats.
- mcp: a connected app tool (Model Context Protocol).
- ffprobe / ffmpeg: free local tools for reading and editing media.
- ms: milliseconds.

Part 0, before generate_song:

- A lyric-scansion package must exist (a regenerate counts against song_create_retries). Known-miss check as in lyric-scansion (no direction words in parentheses, no "X: y. Z: w." lines, no hard-consonant-into-vowel across a pause). If the package is missing or fails, say so instead of handing over raw lyrics.
- The agent never pastes, presses Create, or changes settings unless generate_song.method is mcp and the user said yes for this song. Publishing a song is posting (H5). Never delete a song project without an explicit yes.
- Retry a missed take by fixing the lyric first (default one retry; never a third Create without a new yes) (retry cap). Run Part A on every take.
- Never give click-by-click steps unless they match the user's live screen. Use section replace only after the user confirms it once.

Part A, before picture:
- Stutter/glitch scan on the WAV.
- split_stems (paid splits need a yes; see hub spend rule).
- align_words on the isolated vocal stem; diff against the lyric sheet; every merged, dropped, or substituted word is an ear-check spot and a watchlist entry (the watchlist is words that were misheard before, kept in the project folder).
- The user does the ear-check; the agent prepares up to 5 timestamped spots plus the hook and the final line, and never signs off by ear alone.
- Gate: no shot timing, beat-snapped cut, or lyric typography until Part A passes or the user accepts the named spots.
- If tools fail, mark Part A NOT RUN (blocked: <tool>), never PASS.

Pause check (Part A and again on the muxed master):
- Flag a gap longer than one beat at the song's BPM (or 400 ms, whichever is larger) with no clear fill or planned rest.
- After an audio edit, fail a rest where the music bed shifts more than 0.05 s.
- With no accepted-take stems, any rest longer than one beat makes the result EAR-CHECK (rests over 2 beats inside a section are listed as listen spots); never pass them on the numbers.
- Also flag a line clipped into the next downbeat, or music that jumps as if a bar was cut.
- Run qa/gates.py pause_check from the helpers repo; EAR-CHECK is never a pass.

Balance check (Part A and again on the muxed master):
- Flag a section where the vocal is more than 7 LU under the instrumental or more than 4 LU over it, and any hook the vocal does not clearly lead.
- Chant or crowd sections are ear-check only.
- Also flag a sound-design hit within 200 ms of a sung word without ducking.
- Fixes: a Part 0 regenerate (song_create_retries) or an ffmpeg level change from already-downloaded stems (never pay for a stem split without a yes; see hub spend rule).
- No new mixing vendor.
- Run qa/gates.py balance_check.

Part B, after sung clips:
- Measure lag and in-sync span.
- Cut at divergence.
- Never stretch a drifting take.
- Lip-sync quality: spot-check at least 5 word onsets including the hook.
- Mouth opening or open on a voiced word, closed or closing on a stop or rest.
- If usable in-sync time is under 80% of the sung window, cut at the divergence.
- Zero soundtrack lag is not a pass by itself.
- Pilot one window.
- Yes before any batch.
- Never add or switch a lip-sync vendor on your own.
- Run qa/gates.py lipsync_quality (fewer than 5 onsets: mark it NOT RUN, never PASS).

Mouth-to-vocal: isolated vocal stem only.

- A silent span is 200 ms or longer with no aligned word and stem amplitude below the noise floor.
- MAR is mouth opening divided by mouth width, from face landmarks (run `qa/face_track.py`, then `qa/gates.py mouth_to_vocal`, from the helpers repo).
- Check every frame: three or more consecutive frames with the mouth open (MAR > 0.10), or any visible articulation on a silent span, is a FAIL. Cover with a still, a hold, or a non-sung cutaway; never leave the lip-sync take running through the gap.
- If a word or short phrase repeats inside 2 s, lip-sync only the first pass; later repeats are a glitch, flash, or hold. Also FAIL a span of 0.6 s or longer with no aligned word but 3 or more voiced bursts and 2 or more fresh mouth peaks.
- Fix FAILs before delivery. After changing a threshold, re-run your labelled regression clips with run_regression.py from the helpers repo.
- Without a landmark tool or if those scripts cannot be run, the check is NOT RUN, never PASS. A frame-by-frame eye check of each silent span may be logged as notes; it does not change a NOT RUN script result into a PASS.

Song master check (read-only: it never edits, spends, or runs a regeneration).

Adapted from the approach of Doc Mastro, https://x.ai/bot/LfusEYekLTkgno9tTyBA_. The share page at that link shows it as "Doc Mastro by Rich". The bot.store listing that points to the same link names the maker as Creator by Nature (@creatorxnature), version 1, published 2026-10-27. This credit records both and does not treat them as the same person. Approach only; no text was copied, and no license notice was published with the source.

- Use the WAV; if only an MP3 exists, say so.
- If the file is missing, stop; do not invent numbers.
- Never spend money or paid usage to download a song.
- If a measuring command fails, mark that measurement NOT RUN (not measured), never PASS.
- Measure integrated LUFS, LRA, true peak, clipping, head/tail silence.
- Judge integrated loudness: −16 to −9 LUFS (flag louder than −8 or quieter than −18).
- True peak ≤ −1.0 dBTP.
- Clipped samples 0.
- LRA 4–12 LU (flag under 3 or over 15).
- Head silence under 0.5 s; tail a clean ending or fade.
- Max 5 mix notes, only from what was measured or heard by the user.
- Release checklist: Part A passed or spots accepted; pause check re-run on the muxed master or gaps accepted; loudness/peak/clipping pass or accepted in writing; title matches the project and the Title block (the song's title, artist, and version fields); lyrics filed and match the sung take; approved art and video only; WAV and MP3 saved under the song name with the take date.
- Sharing the track: see hub H5.
