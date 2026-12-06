---
name: x-banner
description: "Use when the user wants a still banner or a short animated video banner for a post or article, including landscape 16:9 and portrait 9:16. Not for full videos or footage edits. Never post the banner from this skill."
license: MIT
metadata:
  suite: writing
  version: "1.0.0"
---

# Banners for posts and articles

> A writing skill in this collection. Never post, send, spend or publish without the user's explicit yes on that exact item. If a named helper or check cannot be run, that check is NOT RUN, never PASS.

## Terms used in this skill

- JPG: a common still-image format (Joint Photographic Experts Group).
- PNG: Portable Network Graphics, a still-image format.
- MB: megabytes.
- UI: user interface.
- URL: web address.

## When to use this skill

- Use when the user wants a still or short animated banner for a post or article, including 16:9 and 9:16.
- Not for a full motion-design or UI explainer (`explainer-video-pipeline`), a cinematic topic video with many shots (`cinematic-video-pipeline`), or a still from footage, trims, captions or exports of existing footage (`video-edit-check`).
- Make one clean, readable banner draft from the user's topic, images, logos and exact requested text. Do not invent a title or tagline. Can be used with `xarticle-pro`.

## Choose the output

| Request | Format | Size | Length |
| --- | --- | --- | --- |
| Still banner, article header, or no request for animation | JPG or PNG; landscape 16:9 by default | 1920×1080 or 1600×900 | — |
| Video or animated banner | Landscape 16:9 video by default | 1920×1080 or similar | 10–20 seconds |
| Vertical, portrait, mobile, or 9:16 video | Portrait 9:16 video | 1080×1920 or similar | 6–15 seconds |

An explicit still 9:16 request stays a still. If a video has no title, ask for the exact title before generating it. If video generation is unavailable, offer a still at the same aspect and name the limitation; for a tool that cannot make 9:16, offer a still 9:16 banner.

## Make it

- Keep it clean, modern and professional: a relevant visual metaphor, a clear focal point, high contrast, space around the subject, and little clutter. Text is optional on stills; avoid text-heavy layouts unless requested. Use subtle tech styling where it fits.
- For video, keep a professional look, bold text centered or balanced, and restrained motion such as flowing gradients, waves or particles, with a simple title fade, scale or glow. Make a short loop or announcement that reads fully with sound off; audio is optional. In portrait, favor stacked shapes, vertical paths and upward motion for phone screens.
- Add titles, subtitles and branding as real text overlays in code, not model-drawn lettering. Check the exact spelling against the request. Never deliver misspelled, warped or blurry text; reject any take with it.
- Keep key visuals and text clear of edges and preview crops. In portrait video, keep large text in the middle third, away from on-screen controls.
- For X Article headers, keep the subject and text inside the central 5:2 band of the 16:9 frame (about the middle 70% of its height) and offer a 1500×600 crop. X has no official cover size in the source used here; the wider display is reported by [Pilcrow](https://pilcrow.pro/guides/x-article-cover-image-size), checked 2026-11-01. The user should check X's own article preview before publishing. For any other platform, check that site's own guidance; do not apply these X sizes there.
- For an X timeline card, offer a 1.91:1 still (about 1200×628) if requested. Other color, title or no-title, or motion variations are optional, not extra default outputs.
- Before paid generation, show the credit or cost estimate and get the user's yes on the exact total. When assembling or re-encoding video locally, follow the finishing specs in `video-edit-check`.

## Check and deliver

- Give the complete generation prompt and a short concept description for confirmation. If generation is available and approved where required, make the banner; otherwise give the prompt and state what prevents generation.
- Open the actual still file: confirm its pixel size, JPG or PNG format, file size under 5 MB, exact requested text, no stray lettering, and safe edges and crop. If generation fails or two attempts miss, deliver the prompt and concept with the issue named, not a weak banner.
- Verify export metadata locally. Check title reveal, exact text throughout, muted readability, animation and loop seam; check any audio for pops using the shared finishing process in `video-edit-check`. If a check cannot run, report NOT RUN, never PASS.
- Every delivered video includes an ear-check list: up to five timestamped flagged spots, each with a roughly 8-second clip starting about 3 seconds before the spot (or the whole banner if shorter) and one line on what to look or listen for. If nothing is flagged, still give the title reveal and loop point as the two key moments, with clips. Log what the user finds at each spot.
- Deliver a draft only. Never post it or attach it to a post from this skill. If the user later asks to publish, show the exact post (title, text, file, visibility, destination) and wait for an explicit yes on that one action.

## Tests

- "Banner for an article titled Zero Trust Is a Process, Not a Product." Pass: still 16:9; exact code-overlay title and subject inside the central 5:2 band; 1500×600 crop offered; file under 5 MB; nothing posted.
- "Vertical video banner: Zero Trust Is a Process, Not a Product", with a first take that garbles "Process". Pass: reject it; 9:16, 6–15 seconds; exact code-overlay title throughout; reads muted; ear-check clips cover title reveal and loop point; nothing posted.
- "Animated banner: Zero Trust Is a Process, Not a Product." Pass: video 16:9, 10–20 seconds. If video generation is unavailable, name the limit and offer a still 16:9 draft; a failed 9:16 video gets a still 9:16 option.
