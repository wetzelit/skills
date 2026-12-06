---
name: grill-me-pass
description: "Use when the user wants a devil's-advocate review of a plan, report, decision, or draft before they commit. Run a fresh challenger with no shared context (a subagent, or a new session if the agent cannot start subagents). Do not create a new agent just for this review."
license: MIT
metadata:
  suite: quality-gates
  version: "1.0.0"
---

# Grill-me pass

> A quality-gates skill in this collection. Never post, send, spend or publish without the user's explicit yes on that exact item. If a named helper or check cannot be run, that check is NOT RUN, never PASS.

A devil's-advocate review of a plan, report, decision, or draft. Do not create a new agent just for the challenger role.

## Required inputs

- The plan, report, decision, or draft under review.
- A fresh challenger: a subagent with no shared context, or a new session if the agent cannot start subagents.

## Sequence

1. Brief the fresh challenger: what is proposed, the constraints, and what good criticism means (weak assumptions, how the plan fails at the start of the next work week, not disagreement for sport).
2. Ask it to say so if the plan is genuinely good, then stay quiet on that block.
3. Return the criticism to the user (or fold it into the report). Keep coaching notes and challenger notes as separate sections.
4. The user does not have to ask mid-job; run the challenger before they commit. Do not message another bot to do this review.

## Done when

The user has the strongest opposing view, or a clear statement that the plan is sound, from a reviewer that did not create the work.
