---
name: cite-or-unknown
description: "Use before answering a factual question about the user's notes, files, logs, or past reports, and before restating a claim from an earlier report. Check each claim against the primary source first, cite the source and its date, and mark anything unsupported as unknown or stale instead of guessing."
license: MIT
metadata:
  suite: quality-gates
  version: "1.0.0"
---

# Cite or unknown

> A quality-gates skill in this collection. Never post, send, spend or publish without the user's explicit yes on that exact item. If a named helper or check cannot be run, that check is NOT RUN, never PASS.

Check each claim against the primary source, or mark it unknown. The method is re-expressed from the public description of Anoop Baliga's "Company Docs Q&A" (https://x.ai/bot/marketplace/bots/company-docs-q-a, checked 2026-12-06): read live documents first, then other connected sources, and always cite. License: none stated; method re-expressed, no text copied. Method only; do not import or run that marketplace bot.

## When to use this skill

- Before answering a factual question about the user's notes, files, logs, or past reports, or before restating a claim from an earlier report.
- Not for open-web trivia outside those notes and files — use `general-online-research` for that.

## Terms used in this skill

- CITED: the live source confirms the claim.
- STALE: it was true in an earlier report, but the live source has changed.
- CONTRADICTED: the live source says otherwise.
- UNKNOWN: no reachable source for the claim.

## Inputs

- The question, or the claims to be restated (one per line).
- The primary sources in priority order: the live file or page the claim is about, then the system of record (a database or a ledger), then earlier reports.

## Steps

1. Split. Turn the answer or report into single claims.
2. Primary first. For each claim, read the live source it is about before any summary or earlier report. Prefer a script, query, or connected-app read over memory.
3. Label each claim:
   - CITED: the source confirms it. Give the source path or link and its date or timestamp.
   - STALE: it was true in an earlier report but the live source has changed. Give both dates.
   - CONTRADICTED: the source says otherwise. Give what it says.
   - UNKNOWN: no reachable source. Say which source would settle it.
4. Answer only from CITED claims. Mention STALE and CONTRADICTED claims as corrections. List UNKNOWN claims as open, without guessing.
5. For notebooks and pages, name the notebook or parent, the section, and the page.

## Never

- Never fill a gap from memory or a model's training data.
- Never cite an earlier report as proof of a fact that a live source can check.

## Done when

Every claim in the answer has a label and a source, or names the source that would settle it.
