# Skills index

Every skill here is a folder with a `SKILL.md` file in the open Agent Skills format. See the top-level `README.md` for install notes and `CONTRIBUTING.md` to add one.

## music-video-studio

Twenty-four skills that work together. Start with the hub, `music-video-studio`: it holds the house rules, the spend rule and the posting rule that every other skill in the suite points to. Helper scripts: https://github.com/wetzelit/music-video-studio-helpers .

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
| [`video-bot`](music-video-studio/video-bot/SKILL.md) | Router for installs or prompts that name video-bot: routes music, cinematic and explainer videos, motion graphics, edits of existing footage, and channel planning to the Music Video Studio skills, and uses the studio companions. House rules stay in the `music-video-studio` hub. |
| [`music-video-getting-started`](music-video-studio/music-video-getting-started/SKILL.md) | First-run walkthrough after the skills are installed: what to connect, the setup questions, and what the skill set will never do without the user's yes. Follows the hub reference `music-video-studio/references/getting-started.md`. |
| [`studio-channel-slate`](music-video-studio/studio-channel-slate/SKILL.md) | Compatibility name for `channel-slate`. Use when a prompt or the `video-bot` router asks what a channel should make next under this name. Follow `channel-slate` for the steps. |
| [`studio-video-lock-sheet`](music-video-studio/studio-video-lock-sheet/SKILL.md) | Compatibility name for `video-lock-sheet`. Use when a prompt or the `video-bot` router asks for the per-video lock sheet under this name. Follow `video-lock-sheet` for the fields and checks. |
| [`diegetic-hud-overlay`](music-video-studio/diegetic-hud-overlay/SKILL.md) | Step-by-step method for a persistent on-screen heads-up display (HUD) layer built on clean plates, never by the video model. Complements the short HUD rules in `text-overlay-styles`. |
| [`kinetic-lyric-type`](music-video-studio/kinetic-lyric-type/SKILL.md) | Step-by-step method for word-timed kinetic lyric typography from a lock sheet and forced-aligned word times. Complements the short kinetic-lyric rules in `text-overlay-styles`. |
| [`lyric-explainer-graphics`](music-video-studio/lyric-explainer-graphics/SKILL.md) | Step-by-step method for sparse, beat-timed explainer graphics tied to sung lines, with sourced facts or an illustrative label. Complements the short explainer-graphics rules in `text-overlay-styles`. |
| [`clone-multiplication-montage`](music-video-studio/clone-multiplication-montage/SKILL.md) | Free compositing method for one character appearing as many copies, with identical-clone rules and a screen-wall wardrobe exception. Face-locked leads need a yes or no on the lock sheet before any tiles are built. |
| [`ai-dance-choreography`](music-video-studio/ai-dance-choreography/SKILL.md) | Plans dancing in an artificial-intelligence (AI) generated video: beat-maps the track into 8-counts, writes the count sheet, sets the energy arc, and plans clone unison, mirrored pairs and freezes before any dance clip is generated. |
| [`figure-realism-gate`](music-video-studio/figure-realism-gate/SKILL.md) | Four pass-or-fail checks (count, per-row scale, ground contact, hands and footwear) with evidence, before any still or clip with people goes to the user. Same checks as the figure-realism section in `video-lock-sheet`. |
| [`storyboard-audit`](music-video-studio/storyboard-audit/SKILL.md) | Pass-or-fail gates on a shot board after every edit and before paid generation, including the look-probe gate, plus a one-card-per-shot review sheet. A fail blocks spend. If this skill and `video-edit-check` disagree, `video-edit-check` wins. |
| [`video-cut-review`](music-video-studio/video-cut-review/SKILL.md) | Independent technical and story review of a test clip, excerpt, preview or final cut, with timestamped stills, a picture-versus-sound pass, and a first-viewer check. The maker never reviews its own cut. |

The vendor-neutral tool layer is in `video-vendor-setup` (with `references/capability-mapping.md`, an example mapping that uses Suno and Runway as examples only). The first conversation is in `music-video-studio/music-video-studio/references/getting-started.md`.

## extract-taste

One skill, forked from https://github.com/ibelick/skills at commit aa3806d9817883d1c9d7a0a31d14d22d2da06571, MIT, Copyright (c) 2026 Julien Thibeaut. See the skill folder's `README.md`, `LICENSE` and `NOTICE`.

| Skill | What it does |
|---|---|
| [`extract-taste`](extract-taste/SKILL.md) | Turn a visual reference (a website, image, video or app) into a canvas of its taste in real code: palette, fonts, type scale, a signature moment and key elements, for an agent to build from. |

## writing

Four writing skills (`x-banner` uses `video-edit-check` for video finishing).

| Skill | What it does |
|---|---|
| [`explainer`](writing/explainer/SKILL.md) | Mechanism-first written explainer at a chosen reader level (sixth grade, ninth grade, adult non-specialist, or expert). Not for a narrated explainer video. |
| [`meaning-preserving-revision`](writing/meaning-preserving-revision/SKILL.md) | Revises a draft the user wrote for structure and clarity, keeping meaning, facts and voice, and returns a fact-lock check. Never sends. |
| [`x-banner`](writing/x-banner/SKILL.md) | Still and short animated banners for posts and articles, in 16:9 and 9:16, with exact requested text as a code overlay. Never posts. |
| [`xarticle-pro`](writing/xarticle-pro/SKILL.md) | Thought-leadership article with a topic-overlap check before drafting, sourced claims, and a 16:9 banner from `x-banner`. Never publishes. |

## Adding a suite

Make a new folder under `agent-skills/`, add skills inside it, and add a section and table here. See `CONTRIBUTING.md`.
