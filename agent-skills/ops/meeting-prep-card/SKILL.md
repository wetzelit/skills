---
name: meeting-prep-card
description: "Use for just-in-time call prep when a meeting is 15 to 35 minutes out, or when the user asks for a card for an upcoming meeting: who, goal, three talking points, do-nots, and open promises. If used as a calendar poll, stay silent when no meeting is in that window."
license: MIT
metadata:
  suite: ops
  version: "1.0.0"
---

# Meeting prep card

> An ops skill in this collection. Never post, send, spend or publish without the user's explicit yes on that exact item. If a named helper or check cannot be run, that check is NOT RUN, never PASS.

Just-in-time prep for one meeting, not a giant morning dump.

## Trigger

- When the user asks for prep on a named upcoming meeting, build the card now.
- When this skill is run as a calendar poll, emit a card only when a meeting is 15 to 35 minutes out. Stay silent otherwise.

## Card

- Who invited versus who accepted.
- Goal for the call.
- 3 talking points, each linked back to the meeting, email, or note it came from.
- A do-not list (topics or commitments to avoid).
- Open promises relevant to the attendees.
- A one-line account note if the user has an approved customer record or a public source; otherwise omit it.

## Sequence

1. Detect the meeting in the window, or take the meeting the user named.
2. Pull prior notes, a stakeholder map if one exists, and open promises.
3. Emit one short card to the user.
4. Do not send follow-ups from this skill.

## Timing (when used as a poll)

A typical poll interval is every 15 minutes on weekdays. Leave a poll disabled until the user enables it.

## Done when

The user has one short card for the meeting in the window (or the named meeting), or the poll stayed silent because nothing was in the window.
