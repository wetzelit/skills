---
name: dropped-video-link
description: "Use when the user drops a video link and wants the point of it, or when a video link arrives with no other ask. Source key points only from the video itself, with timestamps. To cut clips, stills, or captions from the video, use video-edit-check instead."
license: MIT
metadata:
  suite: research
  version: "1.0.0"
---

# Dropped video link

> A research skill in this collection. Never post, send, spend or publish without the user's explicit yes on that exact item. If a named helper or check cannot be run, that check is NOT RUN, never PASS.

Use when someone sends a video link and the ask is to understand it. A bare link counts.

1. Watch or read the video. Do not invent points from the title or a third-party blurb. For a long video (over about 15 minutes), read the timestamped transcript first, find the moments that answer the ask, and look closer only there; grab still frames with ffmpeg (a command-line media tool) only around those timestamps. Cite each point with its timestamp.
   If the video cannot be reached (private, removed, age-gated, region-locked, or a post that will not load) or has no transcript and cannot be downloaded, say exactly that and stop. A summary from the title, description, or comments is not a fallback.
2. Reply as a bulleted list of key points. No prose recap.
3. If the video states a critical success factor (CSF, a qualitative success factor) or a key performance indicator (KPI, a quantitative measure), give each one its own bullet and label it CSF or KPI.
4. Keep the list to what the video actually said. Drop a point you cannot source.
5. After the reply, if the user named a notes location, save the link and the same key points there, then stop. If the same link is already saved, update that entry instead of adding a second one. If it is unclear where the note should go, ask before writing. A video that could not be watched is not saved. Saving a copy is not publishing.

If the user wants clips, highlights, stills, trims, or captions cut from the video, use `video-edit-check` instead.
