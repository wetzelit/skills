# Changelog

All notable changes to this repository. Dates are Coordinated Universal Time (UTC), written as year-month-day.

## [1.15.0] - 2027-01-01

### Changed
- `web-extraction-order` adds handling for incomplete reads and failed feeds: reuse today's successful headline feed scans, save cited articles and check full reading coverage before handoff, respect access limits, and save source documents as Portable Document Format (PDF) files with a labeled text fallback.

## [1.14.0] - 2026-12-28

### Added
- `agent-eval-trace` under `agent-skills/ops/`: logs one local JSONL (JSON Lines) line per major step, has every run write an output envelope (`status`, `sources_checked`, `sources_ok`, `failures`), and adds each envelope, clean runs included, to an open-failure queue. A failure stays open until a regression test and a verified clean run are both recorded, or a won't-fix reason is given. A weekly-style review checks drift, prints a short brief, and stops early when nothing is open. A golden dataset of sanitized past misses, with at least 20% held back for validation, is checked before a routine or skill change ships.
- `durable-workflow-checkpoint` under `agent-skills/ops/`: keeps one `state.json` per run with each step's status and artifact, written atomically, so a retry or resume skips finished steps. Outside writes use a deterministic idempotency key and a read-before-write lookup, so retries do not create duplicates. A decision that waits on the user is saved as a staged record with the exact proposed action and a status (`awaiting_user`, `approved`, `declined`, `executed`), and runs only after the user's explicit yes.
- The ops suite count in the top-level README and in `agent-skills/README.md` goes from 11 to 13.

## [1.13.0] - 2026-12-27

### Changed
- `long-run-task-brief` adds a step-level checkpoint and resume contract (for jobs over 10 tool calls or 5 minutes, keep a state file of named phases, artifact paths and idempotent side-effect keys, and resume from the first phase not done) and bounded subagent handoff rules (subagents save bulky raw outputs to an artifacts folder and return a compact summary of at most 15 bullets, artifact paths and a pass/fail check).

## [1.12.0] - 2026-12-26

### Added
- `email-to-calendar-sweep` under `agent-skills/ops/`: a generic routine recipe that sweeps new email for dated school or family items and puts them on one target calendar. Specifics live in a config file the calling routine names. It dedupes before each write, reads each event back, never invents times or details, asks once about unclear items, and files quiet runs too. Shared or group calendars are written only when the config records the owner's explicit yes.
- The ops suite count in the top-level README and in `agent-skills/README.md` goes from 10 to 11.

## [1.11.0] - 2026-12-23

### Changed
- `zero-to-one` gains an assumption-finding checklist after Step 3 (The Facts). Each Step 3 belief is run through five questions: what am I sure is true, what is this made of, who set this requirement, what happens if I delete this, and what would I build if nobody had built it before. Deep mode works through all five; Quick mode applies the ones most likely to matter. The five questions come from Slide 7, Section 14 of Avid (`@Av1dlive`), "Elon Musk on how to solve any problem": https://x.com/Av1dlive/status/2134010858946900297/photo/7. The credit is kept in the file.

## [1.10.0] - 2026-12-21

### Added
- `usage-analysis` under `agent-skills/ops/`: breaks down an AI (artificial intelligence) usage export (comma-separated values, CSV) by agent, automation, kind, hour and model, reconciles totals, attributes IDs (identifiers) to jobs, rules out ordinary causes, finds the drivers, reports gaps, and proposes 2 to 4 cuts tagged internal or needs owner, never applied without the owner. A weekly pace gauge section labels weekly usage on pace, under or over. Every number comes from the export or a named evidence file.
- `xfinance` under `agent-skills/research/`: deep stock and market analysis for a ticker, with a snapshot table, key financials, valuation metrics, 4 or more charts, analyst consensus, risks and thesis, plus an optional durability and AI disruption screen. Every number carries its source and as-of time, and the price and one headline figure are cross-checked. Public-market research, not advice; no buy or sell calls.
- The ops suite count in the top-level README and in `agent-skills/README.md` goes from 9 to 10, and the research suite count goes from 5 to 6.

## [1.9.0] - 2026-12-20

### Changed
- `extract-taste` adds two optional steps after "Building with a taste", for when a taste guides a web page or web user interface (UI) build. An optional DESIGN.md visual-token spec is written next to the canvas: palette tokens by semantic role, typography, layout and rhythm, motion and states, and 3 to 5 Do and Avoid guardrails, kept original with no third-party prose, brand assets or proprietary fonts. An optional 6-point pre-ship UI critique checklist runs on the rendered view before delivery: hierarchy, contrast and legibility, spacing and alignment, token discipline, interactive states and width fit, and zero clutter or filler. The description names both additions.

## [1.8.0] - 2026-12-19

### Added
- `ai-team-maturity-coach` under `agent-skills/ops/`: places each team member on 5 AI (artificial intelligence) adoption levels (Assisting, Tasking, Directing, Delegating, Orchestrating) from manager-supplied examples, scores readiness and capability separately, names the blocker, and picks one next-level practice task with a check. Coaching only, never a rating; never contacts team members.
- `household-bill-investigator` under `agent-skills/ops/`: logs each new household bill, explains any increase line by line, checks it against published pricing, compares alternatives, and drafts a negotiation for the owner's approval, then follows up and verifies the next bill. Also covers a SaaS (software as a service) and subscription savings sweep. Never sends, cancels, switches or pays without the owner's yes.
- `self-check-deliverable` under `agent-skills/quality-gates/`: a pre-send checklist for user-facing packs and reports: goal and problem fit, the original ask, named requirements, sources, broken-link disclosure, plain-words and acronym checks, lead plus bullets, escalate labels, numbered decisions, closed items, the report format rules, and the figure realism sheet on visuals with people. It is a self-score and never replaces a named checker's review.
- The ops suite count in the top-level README and in `agent-skills/README.md` goes from 7 to 9, and the quality-gates suite count goes from 5 to 6.
- `zero-to-one` under `agent-skills/quality-gates/`: a seven-step First Principles Thinking method (objective, constraints, facts, unknowns, solution, assumptions, challenge) for problems, recommendations and designs where the conventional answer might overlook a better solution. It adds a when-not-to-use boundary for routine lookups and straightforward execution, quick and deep depth modes, concrete numbers for constraints, a stop-or-proceed rule for unknowns, a subtract or do-nothing check before building a fix, and a done check. Adapted from Michael Fenech's (`@Michael_Fenech_`) `start-from-zero` skill, with the source credit kept in the file. The quality-gates suite count in the top-level README and in `agent-skills/README.md` goes from 4 to 5.

### Changed
- `general-online-research` adds an optional secondary check of https://www.agentschoose.com/ when comparing developer-tool or infrastructure stacks, alongside official documentation and primary benchmarks.

## [1.7.0] - 2026-12-18

### Added
- `sunday-onenote-notebook-review` under `agent-skills/ops/`: an on-request, read-only review of the user's Microsoft OneNote notebooks through a OneNote connector. It confirms the user asked before reading, maps notebooks in one call to stay inside the Microsoft Graph request limit, skips notebooks the user does not own, notes embedded images and attachments as not read, cites every fact as notebook / section / page, marks sensitive pages without copying them, and gives write-safety rules for any later write the user approves. The ops suite count in the top-level README and in `agent-skills/README.md` goes from 6 to 7.

## [1.6.0] - 2026-12-17

### Changed
- `music-video-studio` hub gains a reference-match check, version 1.1.0, placed after the reference-match sample gate. After a prop, set piece or shot is generated or rebuilt from a reference, its frame is put side by side with the source reference frame and scored 0 to 3 on shape and proportions, layout and placement, color and light, and details. It passes only when every line is 2 or higher and the total is 10 or more of 12. Misses are regenerated and checked again, at most 3 rounds, and regeneration spend stays inside the approved batch estimate. Idea only: @echtzeittokyo's X post, https://x.com/echtzeittokyo/status/2132880266549174458; nothing from it is installed.

## [1.5.0] - 2026-12-16

### Added
- `explainer` gains an optional quiz mode, version 1.1.0. It starts only when the user asks to be quizzed, taught, drilled or tested on a topic. It splits the topic into parts, runs a short diagnostic, keeps a progress map with levels 0 to 5, asks one question at a time and gives hints before the answer, re-checks earlier parts without warning, ends with a mixed final assessment, and can print a progress block to resume in a later session. Plain explanation requests follow the existing steps unchanged. The description names the triggers 'quiz me', 'teach me', 'drill me', 'test me' and 'tutor me'. A saved block with a part level outside 0 to 5, such as 7/5, is rejected on resume, and 'resume' with no block asks for the block.

### Changed
- `scripts/check.py`: the privacy scrub allows one exact line, the upstream Jane Street copyright line `Copyright (c) 2026 Jane Street Group, LLC <...>` (address as published upstream), and only when it is in a `NOTICE` or `LICENSE` file under `agent-skills/`. The same line anywhere else, or that line with anything added to it (an email, path or date), is still flagged. Checked with 12 bypass attempts in a scratch copy under /tmp: all behaved as intended. The top-level LICENSE keeps its existing allowance for copyright lines.

### Notes
- The `explainer` quiz mode is adapted, credited work: the teaching method of the socratic-tutor skill by Jane Street Group, LLC, https://github.com/janestreet/agent_skills/tree/master/socratic-tutor, commit 7c6715c29548a3b39d4a9545c698ee4fd17a7213. License: MIT. Method re-expressed, no text copied. Credit and the original license notice are in `agent-skills/writing/explainer/NOTICE`.

## [1.4.1] - 2026-12-07

### Changed
- `music-video-studio` hub description now opens with the trigger phrase "Use when / Read first on any video job" so routers can match it.
- `video-bot` (the install-name router) now opens with the same trigger phrase.

## [1.4.0] - 2026-12-06

### Added
- Two writing skills under `agent-skills/writing/`: `brutal-message-editor` and `x-post-morning-review`. The writing suite count in the top-level README and in `agent-skills/README.md` goes from 4 to 6.
- A quality-gates suite under `agent-skills/quality-gates/`: `idea-kill-test`, `cite-or-unknown`, `grill-me-pass`, and `reference-diff-gate`.
- An ops suite under `agent-skills/ops/`: `project-mission-planning`, `meeting-prep-card`, `long-run-task-brief`, `retail-stock-check`, `donation-pickup`, and `travel-same-constraint-compare`.
- A research suite under `agent-skills/research/`: `general-online-research`, `web-extraction-order`, `official-index-watch`, `account-media-rundown`, and `dropped-video-link`.
- README install commands for `agent-skills/quality-gates/`, `agent-skills/ops/`, and `agent-skills/research/` were added beside the existing Music Video Studio, writing, and extract-taste copy commands.

### Notes
- `x-post-morning-review` is adapted, credited work: read-only review method from the public "X Success Coach" template pitch by Tyler (@nahjuin), https://botshelf.dev/templates/5f4d61cbff79/, share date 2026-11-04. License: none stated; method re-expressed, no text copied.
- `idea-kill-test` is adapted, credited work: from the public description of Hiten Shah's "Product Idea Stress Test", https://x.ai/bot/marketplace/bots/product-idea-stress-test, checked 2026-12-06. License: none stated; method re-expressed, no text copied.
- `cite-or-unknown` is adapted, credited work: from the public description of Anoop Baliga's "Company Docs Q&A", https://x.ai/bot/marketplace/bots/company-docs-q-a, checked 2026-12-06. License: none stated; method re-expressed, no text copied.
- `travel-same-constraint-compare` is adapted, credited work: from Arthur MacWaters's (@ArthurMacwaters) public Travel Specialist pitch, https://botshelf.dev/templates/ed61d90e727a/, share date 2026-09-26. License: none stated; method re-expressed, no text copied.
- `brutal-message-editor` is adapted, credited work: ask-first, deadline-second method from the 'Brutal Message Editor' workflow listed on Muse at Work, https://museatwork.app/#w=daafa618-d85f-49fc-a431-615b70cf7923 (author and version not shown publicly; checked 2026-12-06). License: none stated; method re-expressed, no text copied.
- `long-run-task-brief` is adapted, credited work: six-part long-run control method from Michael Fenech (@Michael_Fenech_), https://x.com/Michael_Fenech_/status/2105333604939108362, posted 2026-09-30. License: none stated; method re-expressed, no text copied. Small units: idea from Lauren Tan's talk (2026-10-10; public link not found). License: none stated; method re-expressed, no text copied. Phased scans: idea cue from the Claude Platform release notes, 2026-10-09, https://platform.claude.com/docs/en/release-notes/overview#october-9-2026 ("A workflow is a program that runs many agents in phases and combines their results"). The four phases, worker cap, and stop rule in this skill are this skill's own choices, not from Anthropic.

## [1.3.0] - 2026-12-06

### Added
- Four Music Video Studio skills under `agent-skills/music-video-studio/`: `ai-dance-choreography`, `figure-realism-gate` (the same figure-realism checks as in `video-lock-sheet`, as their own skill), `storyboard-audit`, and `video-cut-review` (adapted, credited independent-review method, with `scripts/contact_sheets.py`).
- A writing suite under `agent-skills/writing/`: `explainer`, `meaning-preserving-revision`, `x-banner`, and `xarticle-pro`.
- README skill counts updated from 20 to 24 for the Music Video Studio set (top-level skills table, the install note, and the suite intro in `agent-skills/README.md`), and a writing row added to the top-level table. Install commands for `agent-skills/writing/` were added beside the existing Music Video Studio and extract-taste copy commands.

### Notes
- `video-cut-review` is adapted, credited work: two-reviewer method from Taprooted (@taprooted_), https://x.com/taprooted_/status/2111913439413067809, posted 2026-10-18; first-viewer questions from Tuan Le (@tuanle), 'A Masterclass On The Psychology Behind Addictive Storytelling', https://x.com/tuanle/status/2127094045239566601, posted 2026-11-29. License: none stated; methods re-expressed, no text copied.
- Example format names in `xarticle-pro` from William Salim (@WillStrategist), https://x.com/WillStrategist/status/2128369577738547548, posted 2026-12-03. License: none stated; format names only.

## [1.2.0] - 2026-12-06

### Added
- Eight Music Video Studio companions under `agent-skills/music-video-studio/`: `video-bot` (router for installs that use that name; house rules stay in the hub), `music-video-getting-started` (first-run walkthrough; follows `references/getting-started.md`), `studio-channel-slate` and `studio-video-lock-sheet` (compatibility names for `channel-slate` and `video-lock-sheet`), `diegetic-hud-overlay`, `kinetic-lyric-type`, `lyric-explainer-graphics`, and `clone-multiplication-montage`.
- README skill counts updated from 12 to 20: the top-level skills table, the install note ("Install all twenty `music-video-studio` skills together"), and the suite intro in `agent-skills/README.md`. The 1.0.0 changelog entry still describes the original twelve-skill release. The 1.1.0 entry (extract-taste) is unchanged.

## [1.1.0] - 2026-12-06

### Added
- `agent-skills/extract-taste/`: a fork of the `extract-taste` skill from https://github.com/ibelick/skills at commit aa3806d9817883d1c9d7a0a31d14d22d2da06571, MIT, Copyright (c) 2026 Julien Thibeaut. Turns a visual reference into a canvas of its taste in real code.

## [1.0.0] - 2026-12-06

### Added
- `agent-skills/music-video-studio/`: the first skill set, twelve skills in the open Agent Skills format. `music-video-studio` (hub), `video-vendor-setup`, `channel-slate`, `pick-model-before-full-run`, `music-video-pipeline`, `cinematic-video-pipeline`, `explainer-video-pipeline`, `lyric-scansion`, `text-overlay-styles`, `video-lock-sheet`, `video-edit-check`, `audio-check`.
- `references/getting-started.md` (hub) and `references/capability-mapping.md` (vendor setup, with Suno and Runway as examples only).
- `scripts/check.py`: frontmatter validation, a privacy scrub (email addresses, home-directory paths, and month-year dates), and the "per year" rule. It warns on unexplained all-capital terms of two or more letters in every skill, in `references/` files, in frontmatter descriptions, and in the top-level `README.md` and `CONTRIBUTING.md`. Install PyYAML (`pip install pyyaml`) for full YAML (a plain-text data format) validation.
- `ci/check.yml`: a GitHub Actions workflow that runs the check on every push and pull request. Copy it to `.github/workflows/check.yml` to turn it on (pushing a workflow file needs a token with the `workflow` permission).
- `templates/SKILL.template.md`, `CONTRIBUTING.md`, `README.md`, `agent-skills/README.md`, `LICENSE` (MIT).
- Source of truth notes in `README.md` and `CONTRIBUTING.md`: this repository is the source of truth for these generic skills, and installed copies are synced from it.
- A "Credit for forked or adapted work" section in `CONTRIBUTING.md`: name the original author, link the source, record the exact version or commit, and keep the original license notice.

### Notes
- The skills are vendor-neutral and platform-neutral. Every rule is kept; app-specific steps became generic "ask the user for an explicit yes" and "project notes" wording.
- Helper scripts stay in https://github.com/wetzelit/music-video-studio-helpers .
