---
name: "usage-analysis"
description: "Use when someone asks why artificial intelligence (AI) usage, token, or on-demand spend jumped, wants a breakdown of a usage export (a comma-separated values (CSV) file with Date, Cloud Agent ID (identifier), Automation ID, Kind, Model, token columns and Cost) by agent, automation, kind, hour or model, with drivers and proposed cuts; or when a daily pack or check must say whether weekly usage is on track to finish just over 100% of the weekly limit by the reset (Weekly pace gauge section)."
---
# Usage analysis

Not for: "what plan am I on, how much have I used, when does it reset" questions. Answer those with the account's usage read first; use this skill only when there is an export to break down, a jump to explain, or a pace label to compute (Weekly pace gauge below).

Rule: every number comes from the export or a named evidence file. Never estimate silently; if a column, date, or ID can't be resolved, say exactly what is missing.

If a reusable analysis script already exists for this kind of export (options for date, model, time zone, date range and chart output), prefer running it over rewriting it.
A day report (today vs the prior day vs the last 24 hours, with job-log overlap) is useful when the question is about one day. Always write to a dated output folder (for example `out-2026-10-23`); a fixed default output folder is overwritten by the next run. Before changing a script, keep a dated copy of it.

## Steps
1. **Load the export.** Read the CSV with every column as text. Count and report non-numeric cells instead of guessing them: blank token cells, and Cost values such as `Included` or `Free` (count these as $0 billed, reported by status). Check that the token components add up to Total Tokens, and record the first and last timestamp.
2. **Convert time zones.** The Date column is Coordinated Universal Time (UTC). Convert it to the user's zone with a time zone database name (for example America/New_York), not a fixed offset, so daylight saving time (DST) is handled. Bucket by local date and local hour. If the user's "day" could mean the UTC day, report both.
3. **Group.** Aggregate by cloud agent ID, automation ID, Kind (Included or On-Demand), local hour, local day, and model. For each group give rows, input, cache write, cache read, output, total tokens, cache-read share (cache read / total) and cost.
4. **Reconcile.** Match the totals against any dashboard screenshot or figure the user quotes. Explain every gap (date window, scope, model filter) or flag it as unexplained.
5. **Attribute IDs to jobs.** For each cloud agent or automation ID, search transcripts, artifact folders, repos/commits, agent files and the job-run log for that ID and its timestamps. Record what the job was, what it produced, and whether the output was delivered and used.
5a. **Rule out ordinary causes first.** Before explaining a spike or drop, check for: a new, moved or re-timed routine; a cloud agent or big build that day; the weekly reset or a usage cap change; and a one-off big job (job-run log). Name which ones you checked and which you found.
6. **Find the drivers.** Rank by cost, then by tokens: top days, hours, models and IDs. Note when the billing kind switched (Included to On-Demand) and which runs land in the peak hours. Use the job-run log for time overlaps; correlation is not attribution, so label it.
7. **Report gaps.** List the dates, columns, or sources the export doesn't cover (for example a per-agent column, or image/video generation) instead of filling them. When the period includes agent usage that image generation counts toward, still show the image generation line from the Weekly pace gauge section, even if the CSV has no image column.
8. **Propose cuts.** Give 2–4 concrete cuts with the expected effect taken from the measured numbers. Tag each one internal (cadence, wake rules, cache use, model choice for routines, agent caps) or needs owner (spend, budget, plan, pausing or deleting routines).
   - **Model-routing check:** Flag recurring routine prompts or simple extraction/formatting jobs running on expensive frontier models when a lighter model or local script suffices, with measured token/cost savings.
   - Never apply a cut from this skill. Each needs-owner cut goes to the owner as one named action with its measured effect, for example "pause <routine name>: saves $N a week, measured on the <dates> export".
9. **Deliver.** Save the script for reuse, one chart (stacked hourly tokens by source plus cost by source), CSV tables, and a short summary with the paths.
   - Local file paths alone are not delivered. Put the summary and the chart, tables and script where the user keeps durable files, linked from the summary, and run a durability check so nothing lives only on one machine.

## Wording
- Never describe usage covered by the plan's weekly allowance as "free", "included" or "cost nothing". Say "inside the weekly allowance" and give the share used. The CSV's `Included`/`Free` Cost values are status labels only; report them by status, never as free.
- Allowance overruns bill as on-demand. Before a big run, estimate tokens and check the remaining allowance.
- Spend policy: quote the usage target and on-demand cap from the owner's written spend rules, never from memory.
- A "99%" usage line means almost at the limit, not room to spare (the account-menu line holds at 99% until usage reaches the weekly limit). An empty weekly usage panel means on-demand is switched on, not that the week reset.

## Weekly pace gauge
Spend policy: the owner's written spend rules.
A fixed calculation: whether weekly usage will land just over 100% of the limit at the weekly reset. It doesn't decide what to do about it; the calling routine does. Use only these inputs; no export and none of the steps above.

**Inputs (no extra reads beyond these)**
1. **N**: the weekly usage % now, from one usage read. **T_now**: the time of that read.
2. **Reset**: the weekly reset time the read returns. If the read gives none, use the caller's stated reset.
3. **Base**: the usage % recorded about 48 hours earlier, plus the time it was recorded (**T_base**). The caller names where this comes from. For a daily pack, that's the usage line of the pack file from 2 days earlier, and its file time as T_base.

**Calculation**
1. hours_base = T_now − T_base, in hours.
2. rate_per_hour = (N − Base) / hours_base.
3. hours_left = Reset − T_now, in hours.
4. **P (projected at reset)** = N + rate_per_hour × hours_left, rounded to 1 decimal.
5. Label: **on pace** if P is between 95% and 110%, inclusive; **under** if P is below 95%; **over** if P is above 110%.

**Fallback (no 48h base)**: use this when the base is missing, has no %, or a weekly reset falls between T_base and T_now, which makes Base belong to another week.
- elapsed_share = (7 days − time to reset) / 7 days, as a %.
- **on pace** if N is within ±10 points of elapsed_share, **under** if it's lower, and **over** if it's higher.
- Add "(week average; no 48h base)".

**Output (one line)**: `Usage: N% of weekly limit, D days to reset (<reset time>), <on pace|under|over>, projected ~P% at reset (last 48h)`. With the fallback, replace the projection part with `(week average; no 48h base)`.

**Image generation**: images generated by the agent platform can count toward its usage. After the pace line, always print a second line for the same period: `Image generation: <count or share of weekly usage>`. If the usage read does not break image generation out on its own, write `Image generation: not broken out in this usage read` rather than omitting the line. Never fold image usage into the pace line without naming it.

**Rules**
- Never estimate N, Base or the reset. If the usage read fails, print `Usage: not read (<reason>)` and stop.
- Show the times you used, in the user's zone, when you log the calculation.
- The label only feeds the caller's own rules, such as listing approved pull-forward work when under. This section never starts, spends or schedules anything.
- No per-agent or per-routine usage from this section; the account's usage page is the source for that.

**Worked check**: N = 88.1% at Fri 18:00, Base = 62.3% at Wed 06:30, reset Sat 07:40. hours_base = 59.5, rate = 0.434 points per hour (about 10.4 per day), hours_left = 13.67. P = 88.1 + 5.9 = 94.0%, so the label is **under**, just below the 95% bar.

## Regression check
After any script change, rerun it on a saved fixture export into a scratch output folder. Pass = the fixture's known day totals, blank-token row count and mismatch count are unchanged from the fixture's recorded run log.
