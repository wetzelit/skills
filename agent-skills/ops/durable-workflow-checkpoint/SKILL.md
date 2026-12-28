---
name: durable-workflow-checkpoint
description: "Use for multi-step routines, batch jobs, or workflows that pause for a user decision and write to notes, files, calendars or a code host. Adds a step-level state.json checkpoint, idempotent read-before-write keys, and saved pause-and-resume records for decisions that wait on the user, so a retry or resume never repeats finished work or creates duplicates."
license: MIT
metadata:
  suite: ops
  version: "1.0.0"
---

# Durable workflow checkpoint

> An ops skill in this collection. It works with plain files and needs no workflow engine. Never post, send, spend, publish or delete without the user's explicit yes on that exact item.

Use this skill so a multi-step job can stop, fail partway, or wait for the user's decision, and then continue from where it was without redoing finished steps or writing the same record twice.

## Terms used in this skill

- JSON: JavaScript Object Notation, a plain-text data format.
- ID: identifier.
- HITL: human in the loop, a pause where the user decides before the job continues.
- Idempotent: doing the same write twice has the same result as doing it once.

## When to use

- A recurring routine with 3 or more steps.
- A workflow that pauses for the user's decision and resumes later, after the answer arrives.
- A batch loop over items such as emails, bookmarks, pages or pull requests, where a failed connection partway through would otherwise force a full restart.
- A job that may run longer than 10 tool calls or 5 minutes.

## Core contract

### 1. Step-level state file

Create one checkpoint file per run, for example at `<job-slug>/runs/<YYYY-MM-DD>-<run-id>/state.json`, where YYYY (four-digit year), MM (two-digit month) and DD (two-digit day) give the run date:

```json
{
  "run_id": "bookmark-batch-2026-12-27-0800",
  "started_at": "2026-12-27T08:00:00-05:00",
  "steps": {
    "fetch_sources": { "status": "done", "artifact": "sources.json", "completed_at": "2026-12-27T08:01:10-05:00" },
    "filter_and_dedupe": { "status": "done", "artifact": "filtered.json", "completed_at": "2026-12-27T08:02:40-05:00" },
    "draft_reviews": { "status": "in_progress", "completed_items": ["id_1", "id_2"] },
    "file_results": { "status": "pending" }
  },
  "side_effects": {},
  "interrupts": {}
}
```

- A step status is `pending`, `in_progress`, `done` or `failed`.
- On start, retry or resume, read `state.json` first. Skip every step marked `done` whose artifact file still exists, and continue from the first step that is not done.
- For a batch step, keep `completed_items` so a retry handles only the items not yet done.
- Update `state.json` right after each step finishes, and write it atomically: write `state.json.tmp`, then rename it over `state.json`, so an interruption never leaves a half-written file.

**Optional step contracts.** Keep a small contracts file that lists, for each step, the output keys it must produce, their types, and what to do when the check fails: `retry`, `partial` or `halt`. Check the step's output before marking it done. A failed check leaves the step not done and records a failure with `source`, `node`, `expected`, `actual` and `impact`, so the failure is reported instead of passed along.

### 2. Idempotent keys for outside writes

Before any write outside the run folder, such as a notes page, a stored file, a calendar event or a pull request:

1. Build a deterministic `idempotency_key`, for example `<job-slug>:<date>:<item-id>`.
2. Look for the key in `side_effects` in `state.json`. If it is there, the write already happened; reuse the recorded target ID or URL (uniform resource locator).
3. If it is not there, search the target system by title, date or key before creating anything. If the record exists, record it instead of creating a second one.
4. After the write, save the key and the returned target ID or URL under `side_effects[key]`, then read the record back to confirm it.

A retry must never create a duplicate page, file, event or pull request.

### 3. Pause and resume for a user decision (HITL)

When the workflow needs the user's decision before it can continue:

1. Save a staged record under `interrupts[<item_number>]` in `state.json`:
   - `item_number`, `question`, and the labels the user needs to decide, such as `account`, `sender_or_service`, `amount` and `date`.
   - `proposed_action`: the exact tool, target ID and parameters, never vague prose.
   - `status`: `awaiting_user`, `approved`, `declined` or `executed`.
2. Mark the waiting step `in_progress` and stop. Do not carry out the staged action while it is `awaiting_user`.
3. When the user answers, load `interrupts[<item_number>]` and set `approved` or `declined`. Carry out an approved action exactly as staged, without re-reading the original sources. A staged action that posts, sends, spends, publishes or deletes still needs the user's explicit yes on that exact item.
4. After the action, mark it `executed` and record the evidence URL or ID and the time. Apply the idempotent-key rule from section 2, so a repeated answer does not run the action twice.
5. If the user declines, mark `declined` and do not run the action.

## Cleanup

Keep run folders for 14 days so a run can be audited or resumed, then remove older run folders during routine cleanup. Removing anything outside the job's own old run folders needs the user's explicit yes.

## Checks

- A restarted run reads `state.json` first and does not redo a `done` step whose artifact exists.
- Every outside write has an idempotency key recorded in `side_effects`.
- Every paused decision has a staged record with an exact proposed action and a status.
- No staged action ran while it was `awaiting_user`.
- If the state file cannot be read, stop and report it. Do not start over silently.

## Source credit

- Clean-room implementation inspired by the durable execution and interrupt concepts in the LangGraph documentation (LangChain, Inc., MIT-licensed reference docs). No code or text copied.
