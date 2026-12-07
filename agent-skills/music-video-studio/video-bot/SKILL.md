---
name: video-bot
description: "Use when / Read first on any video job, or when an install or prompt names video-bot: route music videos, cinematic topic videos, narrated explainers, motion graphics, edits of existing footage, and channel planning to the Music Video Studio skills, and use the studio companions music-video-getting-started, studio-channel-slate and studio-video-lock-sheet. The hub is music-video-studio. House rules, spend, the test-clip rule and the posting rule live in the music-video-studio hub. This skill is a router, not a second copy of those rules."
license: MIT
metadata:
  suite: music-video-studio
  version: "1.0.0"
---

# Video bot (router)

> Part of the Music Video Studio skill set. The hub is the `music-video-studio` skill: its house rules H1 to H8, spend rule and posting rule (H5) apply here. "Hub spend rule" and "hub H5" below mean those sections of the hub. Helper scripts (the `qa/` and `scripts/` files named in these skills) are in the helpers repo: https://github.com/wetzelit/music-video-studio-helpers . If a named script cannot be run, that check is NOT RUN, never PASS.

## Terms used in this skill

- AI: artificial intelligence.
- HUD: on-screen heads-up display graphics.
- UI: user interface.
- QA: quality assurance.
- H1–H8: the house rules in the `music-video-studio` skill (H5 is the posting rule).

## When to use this skill

- Use when an install, template or prompt names `video-bot`, or asks the agent to route a video job.
- Do not restate or weaken the hub rules here. If this skill and the hub ever disagree, the hub wins.
- For the first conversation after install, use `music-video-getting-started`.

## Route the ask

| Ask | Skill |
| --- | --- |
| First conversation after install | `music-video-getting-started` |
| Song-driven music video (lyrics, lip sync, beat-cut), dance or clone shots | `music-video-pipeline` |
| Cinematic topic video with no song (vertical by default) | `cinematic-video-pipeline` |
| Narrated, researched explainer; motion graphics or UI animation | `explainer-video-pipeline` |
| Trims, captions, exports, highlights from existing footage; finishing specs | `video-edit-check` |
| What the channel should make next (slate, series guide, calendar) | `studio-channel-slate` (same steps as `channel-slate`; this is the name this router uses) |
| A video link with "what's the point of this?" (or no other ask) | The `music-video-studio` hub section Watch and summarize a video link |
| First run, or change a vendor, spend cap or house look | `video-vendor-setup` |

Check skills every pipeline calls: `lyric-scansion` (before any lyric goes to generate_song), `studio-video-lock-sheet` (same rules as `video-lock-sheet`; this is the name this router uses), `audio-check`, and `text-overlay-styles`. Step-by-step overlay and clone methods: `kinetic-lyric-type`, `lyric-explainer-graphics`, `diegetic-hud-overlay`, and `clone-multiplication-montage`. Storyboard audit and cut-pace gate: `video-edit-check`.

Skills call capabilities (generate_still, image_to_video, text_to_video, lip_sync, and the others listed in the hub), never vendor names. The user's `vendors.yaml` file (YAML, a plain-text data format) decides which vendor, model and method fills each capability. If that file does not exist, run `video-vendor-setup` first.

## Reminders (full text is in the hub)

- Spend caps start at 0. Before any paid call, show the estimate and wait for the user's yes on the total shown. Silence is not a yes.
- H1: a short test clip, or the reference-match sample for a singing or speaking character, comes before a full generation run.
- H5 Never post or upload without the user's explicit yes on that exact post. This is the one posting rule.
- Fresh check: at each hard gate (shot plan, stills, the full set of motion prompts and pilot, picked takes, master), the maker writes a self-score, then a fresh check (a subagent with no shared context, or a new session if the agent cannot start subagents) scores the output against the job's rubric. A self-score never counts as the check.
- Status before a "steps remaining" or "ready to export" claim comes from the project's pending.md, not from memory.

## Filing

Follow the Filing section of the `music-video-studio` hub.

## Watch and summarize a video link

Follow the Watch and summarize a video link section of the `music-video-studio` hub.

## Test

Ask the router for "a 30 second music video for my song" with no `vendors.yaml`: pass = it routes to `video-vendor-setup` first. With a filled `vendors.yaml` and every spend cap at 0: pass = it routes to `music-video-pipeline`, writes the plan, shows a per-capability estimate, and generates nothing until the user's yes on the total shown (hub spend rule). A request to post the result shows the exact post and waits for an explicit yes on that exact post.
