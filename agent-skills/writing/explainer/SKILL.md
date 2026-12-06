---
name: explainer
description: "Use when explaining how something works from first principles (technology, space, science, markets, a post, or a document) at a chosen reader level: sixth grade, ninth grade, adult non-specialist, or expert. The reader wants the mechanism, not a recap. Not for a narrated explainer video (use explainer-video-pipeline)."
license: MIT
metadata:
  suite: writing
  version: "1.0.0"
---

# Explainer

> A writing skill in this collection. Never post, send, spend or publish without the user's explicit yes on that exact item. If a named helper or check cannot be run, that check is NOT RUN, never PASS.

## Terms used in this skill

- AI: artificial intelligence.

## When to use this skill

- Use when the user wants a written explanation of how one thing works, at a stated reader level.
- Not for a narrated, researched explainer video built end to end (use `explainer-video-pipeline`).
- Do not invent numbers, quotes, or physics.

## Core steps (every level)

1. Pick the level (see Level picker). If none is given, use adult non-specialist.
2. Name the thing and the question in one sentence.
3. Open with one starting fact, in one sentence, that the reader at that level already has (see the table). Build only the steps needed to reach the answer.
4. State the literal mechanism first. Any analogy comes after it, and the next sentence says where the analogy breaks.
5. Check every number, date, and causal claim against a source before you state it. If you cannot check it, say so. Mark anything beyond your main source as general background. Simplifying is allowed; saying something false to make it simpler is not.
6. Put scale next to any number (what it is large or small compared to).
7. Use a diagram only when the shape of the mechanism is the point. Otherwise prose.
8. End with the answer in one or two sentences. No recap of the path.
9. Add the level's check questions with answers, then the go-deeper paragraph.
10. Run the level gate (below) before you deliver. Fix and re-run until it passes. After three rewrites that still fail, deliver the best version with the failing score named in the scores line; do not loop.
11. After delivering, if the user named a notes location, save the explanation there. Ask only if where it goes is unclear. Saving a copy is not publishing.

## Level picker

| Level | Sentences | Terms | Starting fact | Analogies | Checks |
| --- | --- | --- | --- | --- | --- |
| 6th grade | Average 12 words or fewer; none over 18 | 3 or fewer, each defined where it first appears | Something seen or done in daily life | 1 or fewer | Exactly 2, both mechanism questions |
| 9th grade | Average 16 or fewer; none over 25 | 6 or fewer, each defined where it first appears | A formula or result taught in a basic science or math class | 1 or fewer | Exactly 3, at least 2 mechanism questions |
| Adult non-specialist | Average 20 or fewer; none over 30 | 4 or fewer, each defined where it first appears | A fact most adults know from news or daily life | 1 or fewer | 1–2 mechanism questions, optional |
| Expert | Average 20 or fewer; no hedges | Field vocabulary, no definitions needed | The governing law, equation, or result | 0, unless the field itself uses one | Optional: one edge-case or known-limit question |

Definitions:

- A term is any word not on the Dale–Chall familiar-word list. Names and dates do not count. List the defined terms at the top of the explanation.
- A mechanism question applies the idea to a case the text does not describe, and its answer needs the mechanism step. If the answer can be copied from a sentence in the text, it is a recall question: rewrite it. Give the answer under each question.
- Go deeper is an inline paragraph of 60–120 words that adds exactly one idea from the next level up. Never just point to another section.

## Level gate

Before delivering, score each level's body text (not the questions) with a readability tool such as the Python package textstat (example only, not required). `textstat.flesch_kincaid_grade(text)` gives the grade, and `textstat.difficult_words_list(text)` gives term candidates. That list skips one-syllable words and still includes names, so check it by hand against the term definition above. If the tool cannot be run, the grade check is NOT RUN, never PASS; still apply the sentence-length and term-count rules by hand.

- The Flesch–Kincaid grade must be at or below the target grade. Use 12 or below for adult non-specialist; experts have no grade gate.
- The sentence average and the longest sentence must be within the table limits.
- The term count must be within the cap.

Record the scores in one line with the deliverable.

Rules that apply at every level:

- An analogy never replaces the mechanism.
- The level changes the words and the starting point, never the truth of the claims.
- Write for the requested level, not for a named person.
