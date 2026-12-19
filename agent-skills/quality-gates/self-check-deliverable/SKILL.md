---
name: "self-check-deliverable"
description: "Use immediately before sending a user-facing pack or report. Verify goal/problem fit, original instructions, multi-topic bullets, broken-link disclosure, explain-every-item and unexplained acronyms, numbered asks, Need you / Ship-ready escalate labels on Job packs, and the figure realism gate sheet on visuals with people."
---
# Self-check deliverable

Use this immediately before sending a user-facing pack, report, table, or calendar result.

A pack is a conjecture. Criticism can kill it. Evidence does not generate it. If a source will not open, say the gap. Do not invent a fact to pass the check. Do not mix rival specialist explanations into one blended claim.

When not to use: internal scratch that is not about to go to the owner — skip the full gate. Do not treat this skill as a substitute for the closed-items gate or the figure realism gate; those still run as named checks inside this one. If the message already went out, note the miss for the next run — do not invent a retroactive pass.

## Required inputs
- The draft pack / message / report about to go to the owner (exact text)
- The original ask or Job brief (so goal/problem and named requirements can be restated)
- Every visual file that shows people, if any (for the figure realism sheet)
- If the draft or the original ask is missing: stop — do not "check" a remembered paraphrase

## Check
1. **Goal and problem:** In your own words, restate (a) the owner's goal for this job and (b) the problem the owner is trying to solve. Confirm the deliverable advances that goal and does not solve a different, more convenient problem. Fail the check if you cannot name both, or if the output drifts from them.
2. Restate the original ask in one line (what they asked, not what was convenient).
3. Confirm every named requirement is in the output (job header, columns, cites, dates, do-not-invent rules).
4. Confirm nothing extra that they forbade (publish, spend, invented amounts, a calendar they excluded, buy language).
4a. **Visual deliverables with people:** attach the figure realism gate sheet (figure count, per-row scale table, foot-contact crops, hand and footwear crops beside a real reference), with each item marked PASS or FAIL. Fail the check if any image ships without the sheet or with a FAIL on it.
5. Confirm sources exist for every fact. If a fact is missing, say so.
5a. **"The bot can't do X" claims:** before any claim that the agent or product can't do something, check the product's live public changelog and cite the latest version checked, for example "not in the v0.75.2 notes". A web fetch may serve a stale cached copy, so fetch it with curl using a browser user agent and confirm the top version's date. Fail the check if an uncited "can't" claim remains.
5b. **Broken-link disclosure:** check every cited link. A claim must never quietly lose its source. A link that returns 404 or not found must be either (a) replaced with a working source that supports the same claim, (b) kept with an inline note that the link is dead and the claim is unverified, or (c) cut, with the claim and its dead link listed under a `Dropped:` line at the end. A 403, block page, or timeout is not a dead link: keep that link as is. When option (c) is used on a templated pack, put each cut claim and its dead link in the template's optional `dropped` list so they render under **Dropped:** after Filed. Fail the check if any claim lost its link without one of (a), (b) or (c).
6. If two specialists disagree, keep both claims named and sourced. Do not average them.
7. **Job packs:** confirm the job-pack shape — `Job:` header, lead of up to two short sentences each on its own line, Leverage (1 line), Must/Should/Could ≤7 total, Next ≤3, bullets only (Budget tables and short article drafts may stay as allowed exceptions), and a closing **What needs my attention?** section. Fail the check if the pack is a paragraph dump or a full OKR (objectives and key results) roster dump, or if attention items are also listed in a mid-pack Escalate block.
8. **Escalate labels:** if the owner must act, the pack uses **Need you** (decision/blocker) and/or **Ship-ready** (approve/send) inside **What needs my attention?**, not vague "Needs the owner." If nothing needs the owner, that section's only line is `Nothing requires your attention.` Fail if escalate items are buried only inside Must/Should without those labels, or if the same items are repeated earlier and at the close. The one allowed repeat is the closing section's short plain `Your decisions` list (number first, one line each). Also fail if that list is missing while numbered decisions exist, or if any block is titled "Card".
8b. **Decision cards ready:** for a pack with numbered decisions, the draft question-card text exists before the pack is sent: one question per decision, up to 8 per card, the item number inside each question's text, wording that matches the pack's Need you line (account, sender or service, amount, date, what the action does; unknown stays `unknown`). Numbers are continuous and reserved with a shared card-number counter. Fail if a numbered decision has no draft question, a number is reused or unreserved, or a question drops its number. The main turn sends the cards right after the pack; a subagent never does.
9. **Lead plus bullets:** everyday messages open with a one-line summary, then short bullets (one fact or topic each, sub-bullets for detail). Reports, summaries and briefings may lead with up to two short sentences, each on its own line, then short bullets; longer reports may use short headings. Fail the check if any multi-sentence paragraph appears, if an everyday message has no one-line summary, or if a report/summary/briefing has no lead.
10. **Explain every item:** every item in a pack, card, or question to the owner says in plain words what it is, where it came from, and what's needed from the owner. A bare name or label (a person, tool, deal ID (identifier), notice) fails the check. **Specific enough to decide:** each tappable question card carries the same plain-words detail as the pack's line for it.
10a. **Acronyms:** before sending, scan the message for acronyms and short labels. Each must be spelled out or explained in plain words where it first appears in that message, even if an earlier message explained it. Fail the check if any is unexplained.
10b. **Plain-words gate for asks:** any message asking the owner to score, click or choose must, in that same message, (a) name the exact action the owner takes (what to score, which button or file to click, which option to pick, and where), (b) define every term that isn't plain English (jargon, scales, ratings, labels like "same" vs "close", or "above" that points elsewhere), and (c) if it asks the owner to answer by number (for example "1 yes, 2 no") or on a tappable question card, number every question or item itself in one continuous sequence across the whole message (on a card, the number is in each question's text), never bullets or restarting numbers. Fail the check if the action is missing, any such term is undefined, or a numbered answer is requested from unnumbered or restarted items.
11. **Closed items:** before any pack, plan or list goes to the owner, run the closed-items gate against the shared closed-items list; fail if a line matches an in-scope closed item without a new fact.
12. **Reports, summaries and briefings.** Skip this item for a casual message that is not a report, summary or briefing, and skip it when the owner asked for a different format. Otherwise fail the check if any of these are missing:
    1. The most important finding or outcome is in the first two sentences.
    2. Sentences are short and direct, with one main idea each; no unnecessary words; complicated points broken into smaller parts.
    3. One name is used for each thing (no three names for the same thing).
    4. Facts, assumptions and recommendations are visibly separate.
    5. Exceptions, risks and decisions that need the owner are highlighted, and they appear in **What needs my attention?** (and not also listed mid-pack); the closing section's short `Your decisions` list is the only allowed repeat.
    6. Every recommended action states what needs to happen, who should own it and when, if known.
    7. Instructions use numbered steps; a longer report uses short headings.
    8. Information is not repeated unless needed for understanding.
    9. The pack ends with a section titled **What needs my attention?** If nothing needs the owner, that section says `Nothing requires your attention.`
    10. All important facts, numbers, caveats and source references are kept; accuracy was not cut for brevity.
13. **Format from template:** pack format came from the script or template; the model wrote judgment only. The template is deterministic (same inputs, same layout). Fail if format was invented or regenerated by the model when a versioned script or template exists, or if a used template is not a versioned file rendered by code. Re-render check: where a template exists, re-render the filed `input.json` with the template renderer and diff it against the pack; fail if they differ, if `input.json` was not filed, if the run log Note lacks `template: <type> v<version>`, or if the pack was edited by hand after rendering. If no script or template exists for this report type, put `format: no template yet` in the self-check result and run log Note (not the owner-facing pack); this is N/A, not a fail. Skip this item for a casual message that is not a report, summary or briefing.
13a. **Manager's three questions:** before delivery, answer yes/no: (1) Did it finish without a nudge (no "want me to…?" left open)? (2) Did proof come with it (a source link or file for each claim)? (3) Would the owner forward it as is? Any no → fix before sending.
13b. **Stale source recheck:** for a decision-grade number or status, reopen the live source if it was read more than a day ago. If it cannot be reopened, say so and mark the value unverified; never carry it forward silently.
13c. **Decisions pre-check (optional):** if a yes/no decision model is available, run its pre-check on the draft with one yes/no line each for items 4, 7, 8, 9, 10, 10a, 10b and 12.1-12.10, and 13a. Fix confident fails first. Items 1-3, 5, 5a, 5b, 11, 13 and 13b stay with you and the scripts; a decision-model answer never counts for them. Keep the pre-check result with the pack for the checker.
14. If the output fails, fix it or hold the send and name the gap.

If a required sub-gate (closed-items, figure realism, changelog check) cannot run because its source is unreachable, fail closed and hold the send — name which gate and which URL (web address) or file. Do not skip it and mark the pack PASS.

## Done
This self-check is the owner's own pass and never counts as the quality check. For any pack with a named checker, record it as a self-score and then run the checker packet gate, which holds the pack until a fresh check subagent scores it. Only send after the check passes; a failing pack is fixed or held, never sent with a caveat.
