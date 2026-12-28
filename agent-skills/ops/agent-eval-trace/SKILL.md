---
name: agent-eval-trace
description: "Use to log lightweight local JSONL (JSON Lines) execution traces for agent runs (steps, tool call counts, latency, errors, output sizes), to keep an open-failure queue so every logged failure stays visible until it is fixed and regression-tested, and to run golden-dataset regression checks against past misses before shipping a routine or skill change."
license: MIT
metadata:
  suite: ops
  version: "1.0.0"
---

# Agent eval and trace

> An ops skill in this collection. It runs on local files only: no server, no database and no network. If a named helper script is missing, that check is NOT RUN, never PASS.

Use this skill to see what a recurring agent job actually did, to make sure no failure goes unreported, and to make sure no logged failure stays unfixed. It covers a local trace log, an output envelope for each run, an open-failure queue fed by those envelopes, and a small golden dataset of past misses.

## Terms used in this skill

- JSON: JavaScript Object Notation, a plain-text data format.
- JSONL: JSON Lines, a text file with one JSON object per line.
- ID: identifier.
- Output envelope: the small JSON summary a run writes about itself (see Part 2).
- Golden dataset: a fixed set of saved test cases built from real past misses.

## When to use

- Adding tracing to a recurring routine, so steps with a high tool-call count, drift, or a growing draft can be spotted.
- Recording every run's result, clean runs included, into an open-failure queue, and sweeping that queue on a regular review.
- Checking a new or changed skill or routine against past misses before relying on it.
- Finding out why a run missed its quality bar or used more tool calls than usual.

## Part 1: Local trace log

Append one JSON line per major step to `traces/<YYYY-MM>.jsonl`, where YYYY (four-digit year) and MM (two-digit month) name the month:

```json
{
  "trace_id": "weekly-spend-2026-12-27",
  "routine": "weekly-spend-analysis",
  "step": "fetch_transactions",
  "started_at": "2026-12-27T07:10:00-05:00",
  "duration_ms": 4200,
  "tool_calls": 6,
  "input_chars": 1240,
  "output_chars": 3800,
  "items_emitted": 42,
  "status": "ok",
  "skill_version": "sha256:...",
  "error": null
}
```

- `status` is `ok`, `failed` or `skipped`. `items_emitted` is optional and counts what the step produced.
- At the end of the run, write the total tool calls, the total output characters and the slowest step into the run's log entry.
- Flag any routine whose tool-call count is more than 1.5 times its median over the prior 4 weeks, or whose draft is longer than the job's length limit.

## Part 2: Output envelope

Every run writes `output_envelope.json` beside its output, including clean runs:

```json
{
  "run_id": "daily-brief-2026-12-28",
  "routine": "daily-brief",
  "status": "partial",
  "sources_checked": 5,
  "sources_ok": 4,
  "failures": [
    {
      "source": "inbox",
      "node": "fetch_sources",
      "expected": "messages since yesterday",
      "actual": "timed out after 1 retry",
      "impact": "inbox not covered"
    }
  ]
}
```

- `status` is `ok`, `partial` or `failed`.
- `ok` means there are no failures and every checked source was read.
- `partial` or `failed` needs at least one entry in `failures`.
- Each failure names `source`, `node` (the step), `expected`, `actual` and `impact`.
- If `status` is not `ok`, or `sources_ok` is less than `sources_checked`, and `failures` is empty, the run hid a failure. Queue it as a silent-failure entry.

A report built from the run can carry one plain coverage line, such as `Sources: 4/5 - inbox timed out after 1 retry`. Its counts must match `sources_ok/sources_checked`.

## Part 3: Open-failure queue

Keep every logged failure visible until two proofs exist: a regression test that catches it, and a later run that finished clean. Store the queue in `traces/open_failures.json`.

**Every run, clean runs included:** add the run's envelope to the queue. A helper can do this, for example:

```bash
python3 scripts/trace_log.py ingest-failures --envelope <run>/output_envelope.json
```

Queue rules, whether a helper or the agent keeps the queue:

- Give repeat failures one stable ID, `F-` plus a short hash of the job, step, source and normalized error text. Lowercase the text and mask numbers, so "timed out after 1 retry" and "Timed out after 2 retries" are one entry.
- Never drop a record that is missing a field. Fill the gap with `unknown` and list the missing fields on the entry.
- Adding the same run again does not count its failures twice.
- Track `occurrences`, `consecutive_runs`, `first_seen`, `last_seen` and the last few run IDs. A clean envelope resets that job's consecutive count, which is why clean runs are added too.
- Mark an entry to escalate when it happened twice, failed in 2 runs in a row, says the run halted or lost data, or was reopened.
- If a closed entry fails again in a later run, reopen it and mark it as a regression. An entry closed as won't-fix is not reopened.

**Regular review (for example once a week):** check for drift first, then print the short brief.

```bash
python3 scripts/trace_log.py check-drift --record-failures
python3 scripts/trace_log.py remediation-brief
```

- Drift means either the latest run of a job produced nothing when its earlier median was above zero, or the same source failed in the latest run and the one before it. Record drift in the queue too.
- If the brief prints `NO_OPEN_FAILURES`, there is nothing to fix. Skip reading the raw trace files and stop, which saves time and usage.
- Otherwise the brief lists open items, most urgent first. For each one: add or extend a regression test, fix the cause, and confirm a later clean run.

**Close only with proof.** Close an entry only when both the regression test and the verified clean run are recorded:

```bash
python3 scripts/trace_log.py close-failure --id <F-...> --regression-test <test ref> --verified-run-id <clean run id>
python3 scripts/trace_log.py close-failure --id <F-...> --wontfix --reason "..."
```

Refuse to close an entry that has neither both proofs nor a won't-fix reason.

## Part 4: Golden-dataset regression checks

Keep a small set of real cases for each critical workflow in `evals/<workflow>.jsonl`. Each case holds:

- `case_id`: a stable name for the case.
- `input_snapshot`: a sanitized real input from a past miss or an edge case.
- `expected_invariants`: checks a script can decide, for example that a closed item stays out, a date is in the right time zone, or a required source is present.
- `rubric_questions`: yes or no questions for a fresh reviewer.

Hold back at least 20% of the cases as a validation split, so a change does not overfit to one past miss.

Before shipping a routine or skill change, run the deterministic checks first. They are quick and cost nothing. Run the rubric questions only on cases that passed them. A change that fails a case built from a past miss does not ship until the case passes.

## Part 5: Optional hosted view

Start with the local trace files, the failure queue and the run log. Add a self-hosted observability server only if those stop being enough to compare prompts across runs. Any hosted tool is an example only, not required. Do not turn on paid or separately licensed parts of a tool without the user's explicit yes.

## Checks

- Every run wrote an envelope, and the envelope was added to the queue.
- No failure entry was dropped for missing fields.
- Every closed entry has both a regression test and a verified clean run, or a won't-fix reason.
- If a helper or check cannot run, report it as NOT RUN, never PASS.

## Source credit

- Clean-room implementation inspired by observability, tracing, dataset and evaluation concepts from Langfuse (ClickHouse, Inc.; MIT-licensed core, separately licensed extensions), from LangChain evaluation patterns (LangChain, Inc., MIT), and from a held-back past-misses evaluation pattern noted from the public `jasonblurie/grok-bot-evals` repository. No code or text copied.
