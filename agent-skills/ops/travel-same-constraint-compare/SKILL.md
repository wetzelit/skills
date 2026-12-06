---
name: travel-same-constraint-compare
description: "Use when trip options need to be ranked under the same locked dates, party, budget, and hard constraints, including across categories such as a rental home versus a hotel. Include working links and photos only when they change the decision. Draft only; do not book."
license: MIT
metadata:
  suite: ops
  version: "1.0.0"
---

# Travel same-constraint compare

> An ops skill in this collection. Never post, send, spend or publish without the user's explicit yes on that exact item. If a named helper or check cannot be run, that check is NOT RUN, never PASS.

Compare and rank trip options under locked constraints. The method is re-expressed from Arthur MacWaters's (@ArthurMacwaters) public Travel Specialist pitch (same-constraint comparisons, working links, and photos when they help), listed at https://botshelf.dev/templates/ed61d90e727a/ (share date 2026-09-26). License: none stated; method re-expressed, no text copied. This skill owns the comparison packet, not checkout. Do not import or redistribute that template.

## When to use this skill

- Ranking stays or flights when the category or vendor differs but the constraints must stay fixed (for example a rental home versus a hotel, or which dates are better).
- A shortlist that needs a clear winner and trade-offs before any book step.

## Do not use

- To book, pay, or hold inventory (hand off to a booking skill, and wait for the user's explicit yes).
- When the user already named one listing or flight and only needs booking.
- To invent prices, reviews, or availability.

## Required inputs (lock before searching)

Pin and restate these; ask only when a missing answer changes which options qualify:

- Dates (check-in and check-out, or a travel window) with weekdays.
- Party (adults / children's ages).
- Budget (total, or per night / per traveler).
- Hard constraints (nonstop, neighborhood, kitchen, pets, flexible cancel, max drives, loyalty, and similar).
- Decision (what "best" means: cheapest total, best rated under budget, least hassle, walkable to a named place).

Mark unknowns as `[missing]`. Do not silently relax a hard constraint to fill a shortlist.

## Sequence

1. Restate the locked constraint set in one short block.
2. Search via connected apps when installed; otherwise the site's own search or a site-playbook skill if one is installed (for example a rental-home site, an online travel agency, or a flights search). Cite the source for every price and rating.
3. Build 3 to 5 options that differ on something the user cares about. Every option must satisfy the locked set, or be labeled FAILS constraint: … and ranked below passers.
4. Prefer a cross-category set when relevant (for example an entire rental place versus a hotel) with totals that include the same fee classes (taxes, cleaning, resort fees, bags).
5. Attach working links (exact listing or fare uniform resource locators (URL, also written URLs)). Prefer live checkout or listing URLs over vague names.
6. Add photos only when they change the decision (room type, view, layout, neighborhood map). Skip decorative galleries.
7. Rank with a one-line reason per place. Name the trade-off in plain words (for example "$180 more all-in for free cancel and a walk to the venue").
8. Stop for the user's pick. Do not book from this skill.

## Output format (always)

1. **Locked constraints** — dates, party, budget, hard rules, success metric.
2. **Ranked options** (best first) — for each: name, category, all-in total, rating and review count if shown, cancel policy or deadline, why it ranks here, and a working link.
3. **Fails / near-misses** — options that break a constraint (or would if one rule were relaxed), with which rule broke.
4. **Recommendation** — one pick, plus the single trade-off the user accepts if they choose the second option instead.
5. **Sources** — site or connected app, and when it was checked (user's local time).

## Failure

- If a booking site or connected app blocks, times out, or returns no price: mark that option `unavailable: <site or error>` and continue with reachable options — never invent a price, rating, or availability to fill the shortlist.
- If fewer than 3 options still satisfy the locked constraints after failures: deliver the passers you have, list the blocked sources, and do not silently relax a hard constraint to pad the list.
- If a working link dies between search and delivery: drop or relabel that option; do not ship a dead URL as a keep.

## Validate

- No option that breaks a hard constraint is presented as a winner.
- Totals are checkout-class (fees and taxes in), not teaser nightly rates alone.
- Every keep option has a clickable URL.
- No booking, payment, or hold was started.
- Photos (if any) are decision-relevant.
