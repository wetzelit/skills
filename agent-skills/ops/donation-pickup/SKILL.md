---
name: donation-pickup
description: "Use when scheduling a free home donation pickup for furniture or household goods. Do not invent personal data. The worked example is The Salvation Army's pickup site; the same guest-booking rules apply to a similar pickup service the user names."
license: MIT
metadata:
  suite: ops
  version: "1.0.0"
---

# Donation pickup

> An ops skill in this collection. Never post, send, spend or publish without the user's explicit yes on that exact item. If a named helper or check cannot be run, that check is NOT RUN, never PASS.

Schedule a free home donation pickup for furniture or household goods. Do not invent address, phone, email, items, or a date.

The worked example below is The Salvation Army furniture pickup at https://satruck.org (The Salvation Army is a well-known charity; it is an example, not a hard requirement). If the user names another similar pickup service, follow that service's own site and item list, and keep the same guest-booking and no-invented-data rules.

## When not to use

- A drop-off trip, paid junk removal, or a different kind of booking. Say which of those fits and stop. If the user named a different charity, use that charity's pickup flow as the example instead of The Salvation Army.

## Rules

- Collect missing facts as key-value pairs. Do not book until the date is confirmed.
- Guest booking only. Do not create an account or password unless the site blocks submit without one and the user says yes to creating that account.
- Do not check marketing, offers, reminders, or text-message boxes.
- Do not save the address in the browser. If the browser shows a "Save address?" prompt, decline it. If that control hangs, close the tab instead of saving.
- Do not use a paid or priority pickup add-on unless the user asks.
- Acceptance is often at the driver's discretion. Do not promise they will take every piece.

## Key-value set

Fill only what the user stated:

- Address:
- Postal code:
- Items:
- Date: (or "earliest available")
- Name:
- Phone:
- Email:

## Steps (worked example: The Salvation Army)

1. Confirm the locked keys with the user. Ask only for blanks. Then check existing pickups on https://dss.satruck.org/MyPickups with last name and phone. If a pickup is already booked for this address, report it (date, items) and do not book another unless the user asks for a second one.
2. On https://satruck.org, enter the postal code and use Schedule a Pickup (not drop-off).
3. If pickup is not offered or is suspended, stop and report that. Offer drop-off locations only if shown.
4. Map items to the charity's item list without adding extras. If a label is missing (example: "twin bed" maps to a bed frame, not a mattress unless the user said mattress), say how it was mapped.
5. If Date is "earliest available", read the calendar and report the earliest date plus nearby open dates. Do not submit.
6. Read back the whole booking: date, address, items as mapped in step 4, name, phone, email. Ask: "Book this pickup for <date> at <address>? yes/no". Book only after a yes to that exact set; if anything changes after the yes, ask again.
7. Fill name, phone, email, and street. Home, not a business. Leave driver instructions blank unless required.
8. Submit. Capture confirmation date, items, and any ticket or tracking note. The Salvation Army often shows no numeric ticket; tracking is last name and phone at https://dss.satruck.org/MyPickups. Then look the pickup up to confirm it shows. If submit errors, hangs, or shows no confirmation, check that tracking page before doing anything else; never submit a second time unless it is not there, and say what happened.
9. Decline any "Save address?" prompt. If that control hangs, close the tab. Do not click Save.
10. Offer an all-day hold on the pickup date on the user's own calendar (the service usually gives no arrival window), and add it only after they say yes and name the calendar. Never write to a shared or family calendar without the user's yes for that calendar. Do not invent a clock time.

## Done

Report the locked keys, the booked date, and how to track or change the pickup.
