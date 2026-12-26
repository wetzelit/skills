---
name: "email-to-calendar-sweep"
description: "Use when a routine sweeps new email for dated school or family items and puts them on a calendar without duplicates or guesses. The routine names a config file holding the mailboxes, calendar, people, excludes, state files, rubric, and delivery targets."
---
# Email-to-calendar sweep

Generic recipe. All specifics (mailboxes, target and dedupe calendars, people, include and exclude lists, state files, rubric, run log, log page, who gets results) live in the config file the calling routine names. Read that file first and follow it. Never keep a private copy of the rules in a routine.

Not for: a one-off "put this on my calendar" ask (use a scheduling skill) or work meetings. Only a routine with a config file runs this.

Calendar writes: create events only on the config's target calendar. Dedupe calendars are read-only. Never create, move, edit or delete an event on a shared or group calendar unless the config records the owner's explicit yes for that calendar.

## Steps
1. **Load config.** Read the config file the routine names. If it's missing, file the run as blocked and tell the delivery owner.
   If the routine also names a saved copy of the config, say so in the blocked note so the owner can rebuild the file from it; don't run from memory.
2. **Window.** Read the last-run timestamp from the config's state file (if missing, look back 24 hours). Subtract about 30 minutes of overlap; the dedupe step handles repeats.
3. **Search.** Search every listed mailbox in parallel for dated items in the include list. Drop anything on the exclude list, anything with no concrete date, work items, home-alarm or door notices the config says to drop, and phishing or suspicious invites (don't add them and don't delete them). Apply any listed exceptions exactly.
   If a mailbox search errors or its connector is signed out, finish the others, mark the run failed with that mailbox named, and see step 10.
4. **Dedupe.** Before each write, check every dedupe calendar for the same item on the same date. If it exists, skip it, or update it only when the email clearly changes the time or details.
   Update only events on the target calendar that this sweep created (their description has the source account, sender and subject from step 5). A match on a dedupe-only calendar, or an event someone else made, is never edited: if the email changes it, ask the question owner as in step 7.
5. **Write.** Put the person's name first in the title (for example "Name – Test date"). Use the real date and time from the email; for a date with no time, make it all-day. The description gives the source account, sender, subject, email date, and key details. Never invent times, places, or details.
   After each write, read the event back from the target calendar and check the title, date, time and time zone (the config's time zone unless the email says otherwise). Only a read-back that matches counts as added.
6. **Parent actions.** For a form, payment, install, reply-by date, or permission slip, add a separate "Name – Action: ..." reminder on or before the due date with the same source details.
7. **Unclear items.** If it's unclear who an item is for, don't write it. Ask the config's question owner once per item and record it in the open-questions file. Never re-ask items already listed there, and treat closed or resolved lines as done.
8. **Self-score.** Score the run against the config's rubric and note any hard fail. On a hard fail, message the config's escalation owner right away.
9. **File every run, including quiet ones.** Add one run-log row (date, routine name, result succeeded, quiet, failed or blocked, a one-line note, the score, and the number of tool calls, including on quiet runs) and a dated entry on the log page. If a write fails, mark the run unlogged and say so; don't retry into duplicates.
10. **Update state.** Write the new last-run timestamp.
    If any mailbox failed in step 3, don't move the timestamp forward, so the next run searches that window again (dedupe stops repeats).
11. **Deliver.** If items were added or a new question was raised, send the delivery owner one short bullet list (title, date and time, event link, any special notes). If nothing changed, send nothing.

## Error recovery
| Failure | Fix |
|---|---|
| Config file missing | File the run as blocked and tell the delivery owner. Do not run from memory. |
| A mailbox search fails or the mailbox is signed out | Finish the other mailboxes, mark the run failed with that mailbox named, and leave the last-run timestamp unchanged so the next run searches that window again. |
| Event read-back does not match | Do not count it as added. Correct it only if this sweep created it on the target calendar, then read it back again. |
| Run-log write fails | Mark the run unlogged and say so. Do not retry in a way that creates a duplicate row. |
