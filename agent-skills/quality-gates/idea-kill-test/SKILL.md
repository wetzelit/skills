---
name: idea-kill-test
description: "Use before an idea, pick, or proposal goes on a ranked list or to a decision-maker. For each item, name what has to be true, the evidence for and against, the one assumption most likely to kill it, and the cheapest test to run first, then drop items that fail."
license: MIT
metadata:
  suite: quality-gates
  version: "1.0.0"
---

# Idea kill test

> A quality-gates skill in this collection. Never post, send, spend or publish without the user's explicit yes on that exact item. If a named helper or check cannot be run, that check is NOT RUN, never PASS.

Stress-test a list of ideas before work starts. The method is re-expressed from the public description of Hiten Shah's "Product Idea Stress Test" (https://x.ai/bot/marketplace/bots/product-idea-stress-test, checked 2026-12-06). License: none stated; method re-expressed, no text copied. Method only; do not import or run that marketplace bot.

## When to use this skill

- Before an idea, pick, or proposal is ranked or sent to a decision-maker.
- Not after an idea is already assigned or closed, and not to run a test that writes, sends, buys, or posts — propose that test instead.

## Inputs

- The draft list of ideas or proposals, each with its stated output and, if known, who would own it.
- Any open-work or closed-items lists the user named, so the list does not duplicate work already assigned or closed. If none were named, skip the duplicate check and say so.

## Steps

1. Has to be true. Write 1 to 3 conditions that must hold for the idea to pay off. Plain words, each one checkable.
2. Evidence. For each condition, give one line for and one line against, each with a source (a log, a page, or a link) and its date. If there is no source, write "no evidence".
3. Killer assumption. Name the single condition most likely to be false. This replaces a vague "weakest point".
4. Cheapest test. Name the smallest read-only check that would prove or kill that assumption before anyone spends the full block of work (a log lookup, a count, or a one-run pilot).
5. New-work gate. Drop the idea if it is already assigned, already closed, or only finishes someone else's open task. Note it as an FYI (for your information) instead.
6. Verdict per idea: Keep (the test passes or is not needed), Test first (run step 4 and come back), or Drop. Rank Keep before Test first.
7. Record how many ideas were dropped and why, one line each, with the deliverable.

## Failure

- If an open-work or closed-items list was required and cannot be opened: stop the new-work gate, label every idea `unverified: open or closed lists unreachable`, and do not Keep an idea that might duplicate assigned work.
- If a condition's source page is unreachable: write "no evidence" for that side — never fill from memory.

## Never

- Never invent evidence or dates. "No evidence" is a valid answer.
- Never run the test if it writes, sends, buys, or posts. Propose it instead.

## Done when

Every item on the list has a killer assumption, a cheapest test, and a verdict, and no Keep item duplicates assigned or closed work that could be checked.
