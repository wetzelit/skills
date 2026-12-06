---
name: account-media-rundown
description: "Use for a weekly new-only public-source rundown on one named account: takeaways, competitor mentions, and a buying-signal flag. Public sources only. Do not email the account or write customer-record rows."
license: MIT
metadata:
  suite: research
  version: "1.0.0"
---

# Account media rundown

> A research skill in this collection. Never post, send, spend or publish without the user's explicit yes on that exact item. If a named helper or check cannot be run, that check is NOT RUN, never PASS.

Weekly new-only public-source intel on one named account.

## When to use / when not

- Use for a weekly new-only public-source rundown on one named account (takeaways, competitor mentions, buying-signal flag).
- Do not use for classified, controlled, or employer-internal-restricted material, or to email the account or write customer-record rows.

## Public sources only

Use press, X, webinars, public filings, and public talks only. Never ingest classified, controlled, or employer-internal-restricted material. Say "public-only" on every run.

## First run (ask once, save, reuse)

- Industry or category
- Signal topics
- Roles that matter
- Off-limits

If any of these are missing on a first run, ask once before scanning. On later runs, reuse the saved answers unless the user changes them.

## Each item

1. Consume the content (transcript, show notes, or article). For long webinars, keynotes, or earnings calls, search the timestamped transcript for the signal topics first and read only the matching stretches; quote with timestamps.
2. 3 to 6 takeaways.
3. Competitor or category mentions.
4. Why it matters for the account.
5. Buying-signal flag (yes or no, plus one line).
6. **Validate:** every takeaway quotes or paraphrases a reachable public uniform resource locator (URL) (or a timestamped transcript span). If the page or transcript will not open (403, 404, or a login wall), mark that item `blocked` or `unavailable` — do not invent takeaways from memory.

## Output

Per new item: source URL and date, 3 to 6 takeaways, competitor or category mentions, why it matters, buying-signal yes or no plus one line. End the run with "public-only". If nothing is new, one line.

## State

Keep a covered-URL state file in the notes location the user named. If nothing is new, one line. Do not email the account or create customer-record rows silently.

## Failure

- State file unreadable: say so, continue with an empty covered set for this run, and do not pretend prior URLs were checked.
- Source blocked or missing transcript: skip with `blocked` or `unavailable`; never fill from training data.
