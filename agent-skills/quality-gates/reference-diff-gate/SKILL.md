---
name: reference-diff-gate
description: "Use before posting any deliverable that must match a locked reference format (copy/paste packages, song lyrics, templates, settings blocks, shot lists). Diff the draft against the reference (field order, exact strings, required values, banned values, word-repeat limits) and return PASS or FAIL per check, so format rules are enforced by a check, not memory."
license: MIT
metadata:
  suite: quality-gates
  version: "1.0.0"
---

# Reference diff gate

> A quality-gates skill in this collection. Never post, send, spend or publish without the user's explicit yes on that exact item. If a named helper or check cannot be run, that check is NOT RUN, never PASS.

Turns a manual "check it against the reference" rule into a repeatable diff.

## Inputs

- The draft deliverable (text or Markdown).
- A reference spec: either a reference deliverable to copy from, or a short list of rules: required fields in order, fields that must match the reference character for character, required key=value settings, banned values, and words with a repeat limit.

## Steps

1. Load the spec. Prefer the user's own reference (their saved notes or the reference item). Never invent a rule; each rule names its source.
2. Parse the draft into fields (headings or labelled code blocks) in the order they appear.
3. Run checks:
   - Order: required fields present and in the reference order; no extra inline copies.
   - Exact: each locked field equals the reference after trimming whitespace; on mismatch show the first differing word.
   - Settings: each required key=value is present with that value.
   - Banned: no banned value appears in the field it is banned from.
   - Repeats: count each watched word (and its stem) in the body; FAIL above the limit, listing counts and the lines they sit on. For song lyrics, only verse and bridge lines count unless the user set another rule; chorus repeats, outro chants, and repeated list words (list motifs) do not count toward the limit (see Song lyric default).
4. Output a table: check | PASS/FAIL | detail. Overall PASS only if every check passes.
5. On FAIL, fix the draft and re-run, or hold the send and name the failing check. Keep the script and spec with the skill's filed copy so the next run reuses them.

## Song lyric default (repeat limit)

Unless the user has set a different number, song lyrics use this repeat rule (the user can change the number):

- The title word or hook phrase may appear only in the hook and its chorus repeats, plus an outro chant (see Exemptions). Any other use (verses, bridge, intro, or outro lines that are not a chant) is a FAIL.
- Any other key content word (nouns, verbs, adjectives; skip articles, pronouns, prepositions, and filler) is capped at 3 uses across the verses and the bridge, counted with its stem. A 4th use there is a FAIL.
- Exemptions: the 3-use cap applies only to verses and the bridge, so words repeated in the chorus and its repeats do not count; outro chants and repeated list words (a list motif such as "Step one… Step nine") do not count toward the 3-use cap, and an outro chant may repeat the title phrase. Anywhere else outside the hook and its repeats, the title phrase still FAILs.
- Only when reading published or reference lyrics, a section header with no lines under it (for example [Final Chorus]) repeats the chorus listed earlier; count those repeats as chorus uses, and never ask the user for those lines.
- Any repeat FAIL blocks the package: rewrite with varied wording around the hook, then re-run.

## Failure

- If the reference spec cannot be opened: overall FAIL closed — do not invent rules, and do not treat a missing spec as PASS.
- If a locked field cannot be parsed from the draft: FAIL that Exact or Order check with "unparseable field: <name>", then hold the send.

## Never

- Never auto-fix a locked field by paraphrasing; copy the reference exactly.
- Never post or send because the gate passed; sending keeps its own approval rules.

## Done when

The gate output shows PASS on every check, or the failing checks are reported and the draft is held.
