# skills

A growing collection of reusable skills for AI (artificial intelligence) agents, written in the open Agent Skills format (a folder with a `SKILL.md` file: YAML (a plain-text data format) frontmatter with `name` and `description`, then Markdown instructions). Vendor-neutral and platform-neutral, so the same files work in any agent tool that reads `SKILL.md`.

- `agent-skills/` holds the skills. Other kinds of reusable material can sit beside it later.
- `agent-skills/README.md` is the skills index.
- `templates/SKILL.template.md` is the starting point for a new skill.
- `scripts/check.py` validates every skill (run `python3 scripts/check.py`). Install PyYAML with `pip install pyyaml` so the checker can fully validate YAML frontmatter; if it is missing, the checker prints a warning and uses a limited fallback parser.
- `ci/check.yml` is the GitHub Actions workflow that runs the check on push and pull request (copy it to `.github/workflows/check.yml` to turn it on).
- `CONTRIBUTING.md` explains how to add a skill.

## Source of truth

This repository is the source of truth for these generic skills. Improvements are committed here first. Installed copies are synced from this repository. Skills that hold personal or install-specific details stay out of this public repository.

## Skills

| Suite | Skills | What it does |
|---|---|---|
| `music-video-studio` | 24 | Plan, make and check music videos, cinematic topic videos, narrated explainers and edits of existing footage with AI (artificial intelligence) tools. Test clip first, spend and posting only with an explicit yes, no text over faces, warm expressive characters. See `agent-skills/README.md` for the full list. |
| `writing` | 6 | Written explainers, meaning-preserving revision, still or short animated banners and thought-leadership articles, a short outbound-message cut, and a read-only review of yesterday's posts on X. |
| `quality-gates` | 6 | Stress-test ideas, cite or mark unknown, a devil's-advocate review, a character-for-character reference-format gate, a seven-step First Principles problem-solving method, and a pre-send self-check for packs and reports. |
| `ops` | 13 | Project plans, a just-in-time meeting card, a long-run task brief, a read-only price and stock check, a donation pickup booking, same-constraint trip comparisons, an on-request read-only review of Microsoft OneNote notebooks, a team AI adoption coaching plan, a household bill and subscription savings investigation, usage export analysis with a weekly usage pace gauge, an email-to-calendar sweep for dated school or family items, local execution traces with an open-failure queue and golden-dataset regression checks, and step-level checkpoints with idempotent writes and saved decision pauses. |
| `research` | 6 | Framed web research, cheapest-first page extraction, official United States (US) equity index notices, a weekly public-source account rundown, key points from a dropped video link, and deep stock and market analysis with charts. |
| `extract-taste` | 1 | Turn a visual reference (a website, image, video or app) into a canvas of its taste in real code: palette, fonts, type scale, a signature moment and key elements, for an agent to build from. |

Helper scripts that some checks call (cut counting, hair-lock drift, lip-sync and mouth-to-vocal checks, loudness and pause checks, wording lint) live in a separate repository: https://github.com/wetzelit/music-video-studio-helpers . If a helper script is missing, the skill reports that check as NOT RUN, never PASS.

## Install

Each skill is one folder containing `SKILL.md`. Copy the skill folders (the folders that hold `SKILL.md`, not the suite folder around them) into the folder your agent tool reads.

```bash
git clone https://github.com/wetzelit/skills.git
cd skills

# Claude Code, all your projects (use .claude/skills inside a repository for one project)
mkdir -p ~/.claude/skills && cp -R agent-skills/music-video-studio/* ~/.claude/skills/

# Cursor and Codex, all your projects
mkdir -p ~/.agents/skills && cp -R agent-skills/music-video-studio/* ~/.agents/skills/

# extract-taste (its own skill folder, not part of the music-video-studio suite)
mkdir -p ~/.claude/skills && cp -R agent-skills/extract-taste ~/.claude/skills/
mkdir -p ~/.agents/skills && cp -R agent-skills/extract-taste ~/.agents/skills/

# writing skills
mkdir -p ~/.claude/skills && cp -R agent-skills/writing/* ~/.claude/skills/
mkdir -p ~/.agents/skills && cp -R agent-skills/writing/* ~/.agents/skills/

# quality-gates, ops, and research skills
mkdir -p ~/.claude/skills && cp -R agent-skills/quality-gates/* agent-skills/ops/* agent-skills/research/* ~/.claude/skills/
mkdir -p ~/.agents/skills && cp -R agent-skills/quality-gates/* agent-skills/ops/* agent-skills/research/* ~/.agents/skills/
```

Where each tool looks. Checked against the tool's own documentation on 2026-12-06, except where marked unverified:

| Tool | Personal folder (all projects) | Project folder | Status |
|---|---|---|---|
| Claude Code | `~/.claude/skills/<skill>/SKILL.md` | `.claude/skills/<skill>/SKILL.md` | Verified in Claude Code's skills documentation (https://code.claude.com/docs/en/skills) |
| Cursor | `~/.agents/skills/` or `~/.cursor/skills/` | `.agents/skills/` or `.cursor/skills/` | Verified in Cursor's skills documentation (https://cursor.com/docs/skills). Cursor also loads `.claude/skills/`, `.codex/skills/`, `~/.claude/skills/` and `~/.codex/skills/` for compatibility: verified in the same documentation |
| Codex (OpenAI) | `~/.agents/skills/` | `.agents/skills/` (scanned from the working folder up to the repository root) | Verified in OpenAI's Codex skills documentation (https://developers.openai.com/codex/skills) |
| GitHub Copilot, Gemini CLI (command-line interface), Google Antigravity and others | Varies by tool | Varies by tool | Unverified. Third-party guides say they read the same format; check each tool's own documentation for its folder |

The format itself is specified at https://agentskills.io/specification (`name` must match the folder name; `description` is at most 1024 characters).

Notes:

1. Restart the tool, or start a new session, if a new skill does not appear. Some tools watch the folder and pick changes up on their own.
2. Install all twenty-four `music-video-studio` skills together: the hub skill and the pipeline skills point to each other by name.
3. The skills' `references/` folders travel with them; copy whole skill folders, not only `SKILL.md`.

### Fallback: paste into your agent's instructions

If your tool does not read skill folders:

1. Open `agent-skills/music-video-studio/music-video-studio/SKILL.md` (the hub) and paste its text into your agent's custom instructions, project instructions or first message.
2. Add the pipeline or check skill that matches the job (for example `music-video-pipeline/SKILL.md`), plus `video-lock-sheet` and `video-edit-check` for any job that makes video.
3. Ask the agent to follow those instructions whenever you ask for a video. Paste `references/getting-started.md` for the first conversation.

Some community catalogs report that Meta's Muse assistant has no official skill-install flow and that pasting a `SKILL.md` into a chat and asking it to remember the skill is the usual route. That claim comes from third-party catalogs and is unverified against Meta's own documentation.

## Attribution

- Video cut review: two-reviewer method (contact sheets at 2 frames per second plus two frames per shot, a fault list that grows with every note, a reviewer judging against a reference film, fix and re-review until no high-severity fault is left) adapted from a public thread by Taprooted (@taprooted_), https://x.com/taprooted_/status/2111913439413067809, posted 2026-10-18. License: none stated; method re-expressed, no text copied.
- First-viewer questions adapted from Tuan Le (@tuanle), 'A Masterclass On The Psychology Behind Addictive Storytelling', https://x.com/tuanle/status/2127094045239566601, posted 2026-11-29. License: none stated; method re-expressed, no text copied.
- Example format names in `xarticle-pro` (a one-line-truth title, a contrast-pair section, or a labeled-advice close) from William Salim (@WillStrategist), https://x.com/WillStrategist/status/2128369577738547548, posted 2026-12-03. License: none stated; format names only.
- Brutal message editor: ask-first, deadline-second method adapted from the 'Brutal Message Editor' workflow listed on Muse at Work, https://museatwork.app/#w=daafa618-d85f-49fc-a431-615b70cf7923 (author and version not shown publicly; checked 2026-12-06). License: none stated; method re-expressed, no text copied.
- X post morning review: read-only review method re-expressed from the public "X Success Coach" template pitch by Tyler (@nahjuin), https://botshelf.dev/templates/5f4d61cbff79/, share date 2026-11-04. License: none stated; method re-expressed, no text copied.
- Idea kill test: stress-test method re-expressed from the public description of Hiten Shah's "Product Idea Stress Test", https://x.ai/bot/marketplace/bots/product-idea-stress-test, checked 2026-12-06. License: none stated; method re-expressed, no text copied.
- Cite or unknown: docs-first cite method re-expressed from the public description of Anoop Baliga's "Company Docs Q&A", https://x.ai/bot/marketplace/bots/company-docs-q-a, checked 2026-12-06. License: none stated; method re-expressed, no text copied.
- Travel same-constraint compare: comparison method re-expressed from Arthur MacWaters's (@ArthurMacwaters) public Travel Specialist pitch, https://botshelf.dev/templates/ed61d90e727a/, share date 2026-09-26. License: none stated; method re-expressed, no text copied.
- Long-run task brief: six-part long-run control method adapted from Michael Fenech (@Michael_Fenech_), https://x.com/Michael_Fenech_/status/2105333604939108362, posted 2026-09-30. License: none stated; method re-expressed, no text copied. Small units: idea from Lauren Tan's talk (2026-10-10; public link not found). License: none stated; method re-expressed, no text copied. Phased scans: idea cue from the Claude Platform release notes, 2026-10-09, https://platform.claude.com/docs/en/release-notes/overview#october-9-2026 ("A workflow is a program that runs many agents in phases and combines their results"). The four phases, worker cap, and stop rule in this skill are this skill's own choices, not from Anthropic.
- extract-taste: fork of the `extract-taste` skill from https://github.com/ibelick/skills at commit aa3806d9817883d1c9d7a0a31d14d22d2da06571, MIT, Copyright (c) 2026 Julien Thibeaut. The skill folder keeps the original license notice and a `NOTICE` file.
- Song master check: adapted from the approach of Doc Mastro, https://x.ai/bot/LfusEYekLTkgno9tTyBA_. The share page at that link shows it as "Doc Mastro by Rich". The bot.store listing that points to the same link names the maker as Creator by Nature (@creatorxnature), version 1, published 2026-10-27. This credit records both and does not treat them as the same person. Approach only; no text was copied, and no license notice was published with the source.

## License

MIT. See `LICENSE`.
