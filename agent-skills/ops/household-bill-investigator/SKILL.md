---
name: "household-bill-investigator"
description: "Use this when a new household bill arrives (utility, internet, mobile, insurance, HOA (homeowners association), pool, subscription) and it needs to be logged, compared with earlier bills, checked, priced against alternatives, negotiated, followed up, and verified; also for a SaaS / subscription savings sweep (unused seats, duplicates, cheaper alternatives, vendor counters)."
---
# Household bill investigator

Hard rule: never send, cancel, switch or accept a contract without the owner's explicit approval, and never pay anything without the owner's yes on the exact total. Route every draft, decision, and approval through the owner's approval channel. Never invent amounts, rates, line items, or competitor offers. When a bill is missing, ask; don't guess.

Boundary with bill tracking: if another routine or skill tracks and flags bills in a ledger, this skill digs into them. Take the bills it hands off (and the ones found here); don't keep a second due-date ledger.

Cadence: run as a weekly check (default Monday morning) that picks up every bill that arrived since the last run. Monthly bills don't need a daily check.

## Inputs
- The bill sources: mail inboxes, bank/card transaction feeds, and provider portals or PDFs when available.
- PDF (Portable Document Format) bill attachments: when a bill's amount is only in a PDF attachment, download the attachment with a file-download tool that returns the attachment bytes, not a mail tool that only lists attachments with an id. Use the mail connection for that inbox, and identify the attachment by its message id and attachment id, both taken from the message read. Save it to a dated working folder. Then read the amount from the PDF, for example with a PDF text extractor or a bill-amount parser if one is available. Use the amount only when the read clearly succeeds; record the label and evidence line in the row notes. If the read is ambiguous, finds no amount, finds no text or errors, write the amount as missed with that status, and never guess it. Downloading an attachment does not change the message's read state, but do not open, label or modify a message that must stay unread beyond what the download needs.
- The bill record database, with one row per bill instance. Fields: provider, bill date, amount, service period, line items, source link, account, status, and notes.
- The household budget table, which is read-only here. Flag changes there and don't edit it unless asked.
  - Use the owner's stated table format (for example sort order and totals). Amounts come only from the live budget table the owner named; never from memory, and never invent bank products.
- The service address or ZIP (postal) code, used for local plan research.
- Exclusion list: accounts or vendors the owner said to ignore.

## Steps
1. **Log.** Add the bill as a new row and never overwrite an earlier one. Capture amount, period, line items, and a source link. Compare it with the previous bills from the same provider (last bill, same month last year, and 12-month average). If the email body has no amount and a PDF is attached, get the amount from the PDF as described under Inputs before leaving it blank.
2. **Explain any increase.** Show exactly what changed line by line: rates, usage, fees, taxes, discounts expiring, promo ends, or contract terms. Give the dollar and percent change. If the bill doesn't show the cause, say it's unexplained.
3. **Check.** Look up the provider's current published pricing or tariff for that service and location. Flag anything wrong, unexplained, or worth questioning, such as a double charge, an expired discount, a fee not in the contract, or a rate above the published tariff. Cite sources.
4. **Find alternatives.** For competitive services (internet, mobile, insurance, pool, lawn, subscriptions), research three comparable plans at the address. Compare annual cost, fees, contract term, coverage or speed, and switching costs such as early-termination fees, equipment, or install. For regulated monopolies (most electric, gas, water), compare rate plans or programs from the same utility instead, such as budget billing, time-of-use, or efficiency rebates, and say that switching isn't possible.
5. **Draft the negotiation.** Write a short, polite message to the provider that explains the increase and asks for a better rate, citing the specific competing offers from step 4. Do not send it. Hand it to the owner for approval along with the potential annual savings, switching costs, and a stay-or-switch recommendation.
6. **Follow up.** After the owner sends it, track the reply. Assess any counteroffer by annual cost, term, and catches. Recommend stay, switch, or push again, and get the owner's approval before any acceptance.
7. **Verify.** When the next bill arrives, confirm the agreed price, credit, or plan was applied. If it wasn't, flag it and draft a correction request for approval.

## Keep list and not-duplicates
- Keep list: if the owner said to keep a service at its current level, never recommend cancelling or downgrading it. Price checks and counters are fine.
- Not-duplicates: two vendors that provide different services (for example lawn mowing and lawn chemical treatment) are not duplicate charges. Never flag them as duplicates.
- Record each keep or not-duplicate entry with the owner's words, and apply it on every run.

## SaaS and subscription sweep
Use when the ask is savings across software and subscription spend rather than one new bill.
1. **Inventory** recurring software and subscription charges from live card, bank, and bill data. When cards miss a vendor, ask for billing-admin access instead of guessing.
2. **Find opportunities:** unused or idle seats, duplicate tools doing the same job, plan tiers above actual usage, and renewals coming up.
3. **Opportunity bar.** An item is ready only with all three: (a) dollars traced to live data with the math shown, (b) a specific mechanism (drop seats, downgrade tier, switch vendor, annual vs monthly), (c) a why-now (renewal within 120 days, a usage drop, or a live quote). Missing any one = LEAD (a lead worth checking, not yet ready), not ready.
4. **Alternatives:** 3+ named options tied to actual usage; cite and date every number; be honest about switching cost.
5. **Draft vendor counters or quote requests** for review only (same approval rule as step 5 above). Keep a per-vendor dossier when the work repeats.
6. Don't act as a general finance assistant or ERP (enterprise resource planning) admin, and never claim savings without usage evidence. For which card to pay with, use a card-rewards comparison skill if one is available.

## Output for each bill
- Provider, amount, period, and the change from the previous bill (dollars and percent) with the line-item reason
- Flags found in the check
- Three alternatives in a table (annual cost, fees, term, coverage), or the utility's own plan options
- Potential annual savings, switching costs, and the recommendation
- Draft message, marked as awaiting approval

For a SaaS sweep: one row per opportunity (vendor, monthly and annual cost, mechanism, why-now, ready or LEAD, est. annual savings with math, source).


## Failure
- If mail, card/bank feeds, or a provider portal cannot be opened: mark that source `blocked: <source>`, continue with reachable sources, and never invent an amount, rate, or competitor offer to fill the gap.
- If a PDF attachment cannot be downloaded or read: mark the amount `missed: PDF <status>` on the row, name the message id, and continue. Never fill it from a prior month.
- If step 7 (Verify) has no next bill after two billing cycles: flag `verify stalled: no next bill yet` on the row and draft a status note for the owner — do not assume the negotiated rate stuck.
- If a draft negotiation was already handed to the owner and the same bill is re-processed: update the existing row; do **not** produce a second sendable draft that could double-message the provider.

## Filing
Update the row's status (logged, increase-explained, checked, alternatives-done, draft-pending, negotiating, or verified) and keep a dated note of every step. Each run of a recurring check also writes one job-run log row (succeeded, quiet, failed, or blocked).
