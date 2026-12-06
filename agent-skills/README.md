# Skills index

Every skill here is a folder with a `SKILL.md` file in the open Agent Skills format. See the top-level `README.md` for install notes and `CONTRIBUTING.md` to add one.

## music-video-studio

Twelve skills that work together. Start with the hub, `music-video-studio`: it holds the house rules, the spend rule and the posting rule that every other skill in the suite points to. Helper scripts: https://github.com/wetzelit/music-video-studio-helpers .

| Skill | What it does |
|---|---|
| [`music-video-studio`](music-video-studio/music-video-studio/SKILL.md) | Hub for planning and making music videos, cinematic topic videos, narrated explainers, and edits of existing footage with AI (artificial intelligence) tools. |
| [`video-vendor-setup`](music-video-studio/video-vendor-setup/SKILL.md) | First-run and change setup for the vendor-neutral tool layer of the Music Video Studio skills: records which vendor, model and method fills each capability (stills, image-to-video, lip sync, song, stems, alignment, voice), spend caps, allowed and never lists, filing location, and prerequisites in a vendors.yaml file. |
| [`channel-slate`](music-video-studio/channel-slate/SKILL.md) | Plans a content channel slate for video work: up to six ranked ideas with effort and a kill test, a series bible for formats that repeat, a four-week draft calendar, and a learn step comparing past picks with results. |
| [`pick-model-before-full-run`](music-video-studio/pick-model-before-full-run/SKILL.md) | Method for choosing which video generation model to use before a full run: shortlist two or three models from a public leaderboard, run the hardest shot on each with matched settings, score blind clips against a written checklist, and let the user pick before any batch spend. |
| [`music-video-pipeline`](music-video-studio/music-video-pipeline/SKILL.md) | Step-by-step pipeline for a song-driven music video from concept brief to hand-over: runtime and budget, lyrics and scansion, song generation, beat map and word timing, shot plan, character and world lock, first frames, motion prompts, generation, quality assurance (QA), assembly, scoring, plus rules for clones and dance. |
| [`cinematic-video-pipeline`](music-video-studio/cinematic-video-pipeline/SKILL.md) | Pipeline for a vertical 9:16 cinematic topic video with no song: concept bible, style and character bible, shot list, model pick, generation pack with keyframes first, assembly and optimisation inside the retry cap. |
| [`explainer-video-pipeline`](music-video-studio/explainer-video-pipeline/SKILL.md) | Pipeline for a narrated, researched explainer video and for motion-graphics videos: brief and spend cap, sourced claims, locked script before voice, voice pilot, visual ladder, assembly from word times, captions, quality assurance (QA), deliverables and run log. |
| [`lyric-scansion`](music-video-studio/lyric-scansion/SKILL.md) | Checks and packages a song lyric so it sings cleanly before it goes to a song-generation vendor: section tags, syllable targets, hit words, pause rules, known-miss respelling, and flagged-line-only edits. |
| [`text-overlay-styles`](music-video-studio/text-overlay-styles/SKILL.md) | Rules for on-screen text in a video: kinetic lyrics, explainer graphics, and heads-up-display layers, including timing to word onsets, no text over faces or hands, and legibility limits. |
| [`video-lock-sheet`](music-video-studio/video-lock-sheet/SKILL.md) | Defines and maintains the video lock sheet, the required input to every video skill: character, asymmetry, look, fonts, overlay styles, performance lines, spend cap and more, plus the look probe, faceless lead rules, performance direction, identity gate, hair lock and figure realism checks. |
| [`video-edit-check`](music-video-studio/video-edit-check/SKILL.md) | Edits, exports and quality-checks video: modes for edit and export, stills and clips at a named range, and highlights from long recordings; finishing specs, quality control (QC) with ffmpeg checks, cut-pace gate, picture edit, light continuity, sound design, lo-fi finish, vertical cutdowns, and the storyboard audit that blocks paid generation. |
| [`audio-check`](music-video-studio/audio-check/SKILL.md) | Audio checks for song-driven video: Part 0 before song generation, Part A stutter, stems, word alignment, pause and balance checks before picture, Part B lip-sync quality and mouth-to-vocal checks after sung clips, and the song master check with a release checklist. |

The vendor-neutral tool layer is in `video-vendor-setup` (with `references/capability-mapping.md`, an example mapping that uses Suno and Runway as examples only). The first conversation is in `music-video-studio/music-video-studio/references/getting-started.md`.

## extract-taste

One skill, forked from https://github.com/ibelick/skills at commit aa3806d9817883d1c9d7a0a31d14d22d2da06571, MIT, Copyright (c) 2026 Julien Thibeaut. See the skill folder's `README.md`, `LICENSE` and `NOTICE`.

| Skill | What it does |
|---|---|
| [`extract-taste`](extract-taste/SKILL.md) | Turn a visual reference (a website, image, video or app) into a canvas of its taste in real code: palette, fonts, type scale, a signature moment and key elements, for an agent to build from. |

## Adding a suite

Make a new folder under `agent-skills/`, add skills inside it, and add a section and table here. See `CONTRIBUTING.md`.
