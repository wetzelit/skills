---
name: long-run-task-brief
description: "Use when a job may run for hours without the user: lock update checkpoints, parkable questions, safe defaults, stop conditions, escalation, and no-reply behavior before starting. Also use to split a large scan into checkpointed phases."
license: MIT
metadata:
  suite: ops
  version: "1.0.0"
---

# Long-run task brief

> An ops skill in this collection. Never post, send, spend or publish without the user's explicit yes on that exact item. If a named helper or check cannot be run, that check is NOT RUN, never PASS.

Use when handing an agent a job that may run for hours while the user is away, or when a worker keeps blocking on low-stakes questions. This does not replace the rule that send, spend, publish, and delete still need the user's yes.

## Required inputs

- The task goal and done criteria.
- Whether the user will be offline or slow to reply.
- Risk class: reversible versus irreversible, spend, or send.

## Sequence — lock these six before starting

1. **Update checkpoints** — When to ping progress (milestones only; not every micro-step). Prefer silent work between checkpoints.
2. **Parkable questions** — What uncertainty can wait until the next checkpoint instead of stopping the job.
3. **Safe defaults** — Low-risk assumptions to use when information is missing so work can continue (state them explicitly).
4. **Stop conditions** — What must halt the job (risky, irreversible, outside the brief, or a repeated same error).
5. **Escalate** — Situations that pause progress and return the decision to the user (include send, spend, publish, and delete by default).
6. **If the user does not reply** — Wait, continue on safe defaults, switch to another scoped slice, or stop completely. Pick one primary path.

## Starter prompt (paste or adapt)

Before starting, write down when you will report progress, which questions can wait, which low-risk assumptions you may use if information is missing, what must halt the work, when you must bring a decision back to me, and what to do if I do not reply.

## Validate

- All six are answered in writing before long unattended work starts.
- Stop and escalate cover spend, send, delete, and out-of-brief work.
- Checkpoints are sparse enough not to flood the chat.
- No new agent is created just for this pattern.

## Return

- The six answers (short).
- Then run the task under those rules.
- At each checkpoint: status only if progress or a stop or escalate trigger fired.

## Small units

Break long jobs into small units that each finish, log, and can be undone on their own. File progress after each unit, never only at the end, so a bad unit can be found and reverted without redoing the job.

## Phased scans

Use when one job must cover many sites, accounts, sources, or files. Split it into four phases. Each phase ends with a checkpoint, so a failed run picks up from the last checkpoint instead of starting over.

1. **Inventory** — List every item to scan and nothing else. Fix the list and give each item an id.
2. **Parallel workers** — Cut the list into fixed slices before starting (by count or by source). One worker per slice. A worker only touches its own slice and writes its results as rows tied to item ids.
3. **Merge and dedupe** — Combine the slices, drop duplicates, and mark each item done, missed, or blocked. A missed item stays missed. Never fill it from an older run.
4. **Quality check** — Run the job's checker or rubric on the merged result before anything is delivered.

**Checkpoint after each phase:** write a short note to the job's log. Include the phase, item counts, slice status, and where the results live. On restart, read the last checkpoint and rerun only what is not done. If a phase 2 slice failed, rerun that slice only.

**Worker cap:** at most 4 workers at once, unless the user sets another cap. At most 1 browser or desktop worker per task when logins and machine state are shared. Every other worker must use connected apps, an application programming interface (API), or the shell. Raise the cap only after a clean run at the current cap. Workers are subagents inside the current run, not extra agents started only for this pattern.

**Stop rule:** stop and report at the current checkpoint if (a) the same error hits 2 slices or the same slice fails twice, (b) more than a quarter of items come back blocked or missed, (c) the inventory turns out much bigger than briefed (more than double), or (d) any step needs a send, spend, publish, or delete.

## Example of a correct result

Inbox month-one triage: checkpoints after each label batch; park "is this spam?" into a review list; default keep unknown personal mail; stop on send or delete; escalate on legal or finance questions; if no reply, finish the scripted sorts and stop. Not: pinging the user on every ambiguous newsletter.

## Step-level checkpoint and resume contract

- Before starting any job expected to take more than 10 tool calls or more than 5 minutes, create a state file in the job's working folder, for example `<task>/state.json`. Record the named phases with a status of `pending`, `in_progress`, or `done`, the output artifact paths, and idempotent keys for side effects (the links or ids of notes, files, or pull requests already written).
- On retry or resumption after an interruption, read the state file first and resume strictly from the first phase that is not `done`. Never re-run completed fetch or write phases.

## Bounded subagent handoff schemas

- Every delegated subagent must write bulky raw outputs (HTML, mail dumps, API payloads) to an artifacts folder in the job's working folder, for example `<task>/artifacts/`, and return only a compact structured summary: at most 15 bullets, plus the artifact file paths and a pass/fail check.
- Never pass raw multi-kilobyte tool dumps back up to the parent context window.

## Source credit

- Six-part long-run control method adapted from Michael Fenech (@Michael_Fenech_), https://x.com/Michael_Fenech_/status/2105333604939108362, posted 2026-09-30. License: none stated; method re-expressed, no text copied.
- Small units: idea from Lauren Tan's talk (2026-10-10; public link not found). License: none stated; method re-expressed, no text copied.
- Phased scans: idea cue from the Claude Platform release notes, 2026-10-09, https://platform.claude.com/docs/en/release-notes/overview#october-9-2026 ("A workflow is a program that runs many agents in phases and combines their results"). The four phases, worker cap, and stop rule in this skill are this skill's own choices, not from Anthropic.
- Step-level checkpointing and bounded subagent handoffs: clean-room patterns adapted from LangGraph durable execution and subgraphs, and from LangChain Deep Agents context isolation (LangChain, Inc., MIT). No code or text copied.
