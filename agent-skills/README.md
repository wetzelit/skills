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

Six writing skills (`x-banner` uses `video-edit-check` for video finishing).

| Skill | What it does |
|---|---|
| [`explainer`](writing/explainer/SKILL.md) | Mechanism-first written explainer at a chosen reader level (sixth grade, ninth grade, adult non-specialist, or expert), plus an optional quiz mode ("quiz me", "teach me", "drill me", "test me", "tutor me") that teaches by asking questions. Not for a narrated explainer video. |
| [`meaning-preserving-revision`](writing/meaning-preserving-revision/SKILL.md) | Revises a draft the user wrote for structure and clarity, keeping meaning, facts and voice, and returns a fact-lock check. Never sends. |
| [`x-banner`](writing/x-banner/SKILL.md) | Still and short animated banners for posts and articles, in 16:9 and 9:16, with exact requested text as a code overlay. Never posts. |
| [`xarticle-pro`](writing/xarticle-pro/SKILL.md) | Thought-leadership article with a topic-overlap check before drafting, sourced claims, and a 16:9 banner from `x-banner`. Never publishes. |
| [`brutal-message-editor`](writing/brutal-message-editor/SKILL.md) | Cuts an outbound draft to the shortest wording that still earns a clear yes: ask first, deadline second, draft only. Never sends. |
| [`x-post-morning-review`](writing/x-post-morning-review/SKILL.md) | Read-only review of how the user's posts on X from the previous calendar day performed, plus what worked and optional draft ideas. Never posts. |

## quality-gates

Six quality-gate skills.

| Skill | What it does |
|---|---|
| [`idea-kill-test`](quality-gates/idea-kill-test/SKILL.md) | Stress-tests a list of ideas before work starts: what has to be true, evidence for and against, the killer assumption, the cheapest test, and a keep, test-first, or drop verdict. |
| [`cite-or-unknown`](quality-gates/cite-or-unknown/SKILL.md) | Checks each claim against the primary source first, cites the source and its date, and marks anything unsupported as unknown or stale. Never guesses. |
| [`grill-me-pass`](quality-gates/grill-me-pass/SKILL.md) | Devil's-advocate review of a plan, report, decision, or draft by a fresh challenger with no shared context. Does not create a new agent just for this review. |
| [`reference-diff-gate`](quality-gates/reference-diff-gate/SKILL.md) | Diffs a draft against a locked reference format (field order, exact strings, settings, banned values, word-repeat limits) and returns PASS or FAIL per check. |
| [`zero-to-one`](quality-gates/zero-to-one/SKILL.md) | Applies First Principles Thinking in seven steps (objective, constraints, facts, unknowns, solution, assumptions, challenge) before recommending, with a when-not-to-use boundary, quick and deep depth modes, a five-question assumption-finding checklist on Step 3 beliefs, a subtract or do-nothing check, and a done check. Adapted from @Michael_Fenech_'s `start-from-zero` skill, credited in the file. The checklist questions are credited to @Av1dlive in the file. |
| [`self-check-deliverable`](quality-gates/self-check-deliverable/SKILL.md) | Pre-send checklist for user-facing packs and reports: goal and problem fit, the original ask, sources, broken-link disclosure, plain words and acronyms, lead plus bullets, escalate labels, numbered decisions, closed items, and the figure realism sheet on visuals with people. A self-score, never a replacement for a named checker. |

## ops

Thirteen operations skills.

| Skill | What it does |
|---|---|
| [`project-mission-planning`](ops/project-mission-planning/SKILL.md) | Prepares or reviews a project plan, with assumptions labelled, without authorizing execution. |
| [`meeting-prep-card`](ops/meeting-prep-card/SKILL.md) | Just-in-time meeting card (who, goal, three talking points, do-nots, open promises) when a meeting is 15 to 35 minutes out, or when the user asks for one. |
| [`long-run-task-brief`](ops/long-run-task-brief/SKILL.md) | Locks six rules (checkpoints, parkable questions, safe defaults, stop, escalate, and no-reply behavior) before a job that may run for hours, and splits large scans into checkpointed phases. |
| [`retail-stock-check`](ops/retail-stock-check/SKILL.md) | Read-only price and stock check at one or more retailers, with links. Never buys. |
| [`donation-pickup`](ops/donation-pickup/SKILL.md) | Guest booking for a free home donation pickup, with no invented personal data. The Salvation Army site is the worked example, not a hard requirement. |
| [`travel-same-constraint-compare`](ops/travel-same-constraint-compare/SKILL.md) | Ranks trip options under locked dates, party, budget, and hard constraints, with working links. Draft only; never books. |
| [`sunday-onenote-notebook-review`](ops/sunday-onenote-notebook-review/SKILL.md) | Read-only review of the user's Microsoft OneNote notebooks through a OneNote connector, only when the user asks, with every fact cited as notebook / section / page. |
| [`ai-team-maturity-coach`](ops/ai-team-maturity-coach/SKILL.md) | Places each team member on 5 AI adoption levels from manager-supplied examples, scores readiness and capability, names the blocker, and picks one next-level practice task with a check. Coaching, not rating. |
| [`household-bill-investigator`](ops/household-bill-investigator/SKILL.md) | Logs each new household bill, explains increases line by line, checks published pricing, compares alternatives, and drafts a negotiation for the owner's approval, then follows up and verifies. Also a subscription savings sweep. Never sends, cancels, switches or pays without the owner's yes. |
| [`usage-analysis`](ops/usage-analysis/SKILL.md) | Breaks down an AI usage export (CSV, comma-separated values) by agent, automation, kind, hour and model, finds the drivers of a jump, proposes cuts tagged internal or needs owner, and computes a weekly usage pace label. Every number comes from the export or a named evidence file. |
| [`email-to-calendar-sweep`](ops/email-to-calendar-sweep/SKILL.md) | Sweeps new email for dated school or family items and adds them to one target calendar, with dedupe, read-back, and no invented times or details. |
| [`agent-eval-trace`](ops/agent-eval-trace/SKILL.md) | Logs local JSONL (JSON Lines) traces for agent runs, keeps an open-failure queue until each failure has a regression test and a clean run, and checks changes against a golden dataset of past misses. |
| [`durable-workflow-checkpoint`](ops/durable-workflow-checkpoint/SKILL.md) | Keeps a step-level `state.json` checkpoint, idempotent keys for outside writes, and saved pause-and-resume records for user decisions, so retries and resumes never repeat work or create duplicates. |

## research

Six research skills.

| Skill | What it does |
|---|---|
| [`general-online-research`](research/general-online-research/SKILL.md) | Frames, searches, and cites an exact research question, nothing wider, with fixed likelihood words and a stop rule. |
| [`web-extraction-order`](research/web-extraction-order/SKILL.md) | Cheapest-first order for pulling complete, accurate data from a website, then verifies the result and reports the method used. |
| [`official-index-watch`](research/official-index-watch/SKILL.md) | Official United States (US) equity index addition and deletion notices only, plus an optional revenue-growth screen. Informational; no trading advice. |
| [`account-media-rundown`](research/account-media-rundown/SKILL.md) | Weekly new-only public-source rundown on one named account, with takeaways and a buying-signal flag. Public sources only. |
| [`dropped-video-link`](research/dropped-video-link/SKILL.md) | Key points from a video link, sourced only from the video itself, with timestamps. |
| [`xfinance`](research/xfinance/SKILL.md) | Deep stock and market analysis for a ticker: snapshot, financials, valuation, charts and analyst consensus, with every number sourced and cross-checked. Public-market research, not advice; no buy or sell calls. |

## Adding a suite

Make a new folder under `agent-skills/`, add skills inside it, and add a section and table here. See `CONTRIBUTING.md`.
