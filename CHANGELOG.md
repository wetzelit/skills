# Changelog

All notable changes to this repository. Dates are Coordinated Universal Time (UTC), written as year-month-day.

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
