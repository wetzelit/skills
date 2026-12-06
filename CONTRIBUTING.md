# Contributing

This repository holds reusable skills for AI (artificial intelligence) agents. New skills are welcome. The steps below keep every skill in the same shape, and `python3 scripts/check.py` enforces most of them.

## Source of truth

This repository is the source of truth for these generic skills. Improvements are committed here first. Installed copies are synced from this repository. Skills that hold personal or install-specific details stay out of this public repository.

## Layout

```
agent-skills/
  <suite-folder>/            a group of related skills, for example music-video-studio
    <skill-name>/
      SKILL.md               required
      references/            optional: longer material the skill links to
      scripts/               optional: small helper code the skill runs
templates/SKILL.template.md  copy this to start a skill
scripts/check.py             the checker
ci/check.yml                 GitHub Actions workflow that runs the checker on every push and pull request
                             (copy it to .github/workflows/check.yml to turn it on; see below)
```

Other kinds of reusable material can later sit beside `agent-skills/` at the top level.

## Add a skill

1. Pick the suite folder under `agent-skills/` (or make a new one, lowercase with hyphens).
2. Make the skill folder. Its name is lowercase letters, digits and single hyphens, at most 64 characters.
3. Copy `templates/SKILL.template.md` to `agent-skills/<suite>/<skill-name>/SKILL.md` and fill it in.
4. Write the frontmatter (the block between the two `---` lines at the top, in YAML (a plain-text data format)):
   - `name`: required, and it must equal the folder name.
   - `description`: required, 1 to 1024 characters, and wrap it in double quotes. Say what the skill does and when to use it, with trigger words first.
   - Optional: `license`, `compatibility` (at most 500 characters), `metadata` (string keys and string values).
5. Write the body in Markdown. Keep `SKILL.md` under 500 lines and move long material to `references/`, one level deep.
6. Add a row to the skills table in `agent-skills/README.md` and an entry to `CHANGELOG.md`.
7. Run `python3 scripts/check.py`. It must print zero errors before you open a pull request. Install PyYAML first with `pip install pyyaml` so the checker can fully validate YAML frontmatter. If PyYAML is missing, the checker prints a warning and falls back to a limited parser.

## Rules every skill follows

- Vendor-neutral and platform-neutral. Name capabilities, not vendors. A vendor can appear only as an example, marked "example only, not required".
- Ask before acting outside the sandbox. Any step that posts, spends, sends, deletes or publishes stops and asks the user for an explicit yes on that exact item.
- A check that cannot run reports NOT RUN, never PASS.
- Write "per year" for annual numbers, never the two-word phrase with "a" and "year".
- Spell out every acronym on first use, or list it under "Terms used in this skill".
- Never write character prompts that ask for a flat, no-emotion face. Characters default to warm, expressive and engaged.
- Write plainly: short sentences, one idea per line, consistent names for things.

## Credit for forked or adapted work

Every fork or adaptation of someone else's work must name the original author, link the source repository or page, record the exact version or commit copied, and keep the original license notice in the fork (a `NOTICE` file or a README credit section).

## Privacy

Keep skills generic: no personal names, contact details, account identifiers or local file paths. Credit lines for adapted work may name the original author. `scripts/check.py` flags email addresses other than a GitHub noreply address (`@users.noreply.github.com`), home-directory paths, and month-year dates (a month name followed by a four-digit year). The one allowed name outside a credit line is the copyright line in `LICENSE`. Links to this account's repositories (`github.com/wetzelit/...`) are fine.

If the checker flags a line, rewrite the line. Do not add exceptions to the checker, except credit lines for adapted work.

## Commits and pull requests

- One topic per pull request.
- Update `CHANGELOG.md` for every change a user would notice.
- Once `ci/check.yml` is copied to `.github/workflows/check.yml`, GitHub Actions runs the checker on every push and pull request. Pushing a workflow file needs a token that has GitHub's `workflow` permission, which is why it ships in `ci/` first. Until then, run `python3 scripts/check.py` yourself before you push.
