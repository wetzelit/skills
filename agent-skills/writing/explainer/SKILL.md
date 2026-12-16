---
name: explainer
description: "Use when explaining how something works from first principles (technology, space, science, markets, a post, or a document) at a chosen reader level: sixth grade, ninth grade, adult non-specialist, or expert. The reader wants the mechanism, not a recap. Also use for 'quiz me', 'teach me', 'drill me' or 'test me' on a topic, or 'tutor me': an optional quiz mode in this explainer skill that teaches by asking questions, tracks progress per part, and can save and resume. Use it for 'test me', 'test me on a topic' and 'test my knowledge'. Not for a narrated explainer video (use explainer-video-pipeline)."
license: MIT
metadata:
  suite: writing
  version: "1.1.0"
---

# Explainer

> A writing skill in this collection. Never post, send, spend or publish without the user's explicit yes on that exact item. If a named helper or check cannot be run, that check is NOT RUN, never PASS.

## Terms used in this skill

- AI: artificial intelligence.

## When to use this skill

- Use when the user wants a written explanation of how one thing works, at a stated reader level.
- Use the optional quiz mode (below) only when the user asks to be quizzed, taught, drilled or tested on a topic.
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

## Optional quiz mode

Quiz mode is off unless the user asks for it. Start it only when the user asks to be quizzed, taught, drilled or tested on a topic ('quiz me', 'teach me', 'drill me', 'test me', "tutor me", "help me master"). Any other request, including "explain X", "what is X" and "how does X work", follows the core steps above exactly as written and never starts a quiz. If the request could mean either, ask one short question first ("Do you want a quick explanation, or should I quiz you on it?") and wait for the answer.

The method is adapted from Jane Street's socratic-tutor skill: teaching by asking questions, with a diagnostic, a progress map, spaced re-checks and a final assessment. Credit: quiz mode is adapted from the socratic-tutor skill by Jane Street Group, LLC, https://github.com/janestreet/agent_skills/tree/master/socratic-tutor, commit 7c6715c, MIT License. The full license notice is in the `NOTICE` file next to this SKILL.md.

### Inputs
- The topic, and any source material the user gives (a page, a document, a link).
- The reader level, if given. If none is given, use adult non-specialist.
- For a resume: the saved progress block from an earlier session.

### Start: parts and diagnostic
1. Split the topic into 4 to 10 parts, each a concrete thing the learner should be able to do. Use fewer parts for a narrow topic. For a broad topic, group the parts and work through one group at a time.
2. Tell the learner you will begin with a few questions, one at a time, to see what they already know.
3. Ask 3 to 5 diagnostic questions, one per message, ranging from easy to hard, spread across the parts. Do not teach during the diagnostic.
4. Set each part's starting level from the diagnostic. Show the progress map and suggest where to start. The learner can choose a different part.

### Progress map (levels 0 to 5)
| Level | Meaning |
| --- | --- |
| 0 | Has not met it |
| 1 | Has heard of it |
| 2 | Can follow an explanation |
| 3 | Can do it with help |
| 4 | Can do it alone |
| 5 | Can teach it and handle edge cases |

Show the map as a short text table after any level change and whenever the learner asks for progress:

```
Topic: <topic>                     target: 4/5
Part                          Level
1. <part>                     3/5   <- current
2. <part>                     1/5
3. <part>                     4/5
```

Keep the map in the conversation. Nothing is written to a file or notes unless the learner asks.

### Question loop (repeat for each part)
- Ask one question, then end the message. Do not add a hint, a sample answer or teaching text after the question.
- Favor questions that ask the learner to predict an outcome, explain why, find the mistake in a believable but wrong claim, apply the idea to a new case, or connect two ideas.
- If the answer is wrong or only partly right, do not give the answer. Reply with a hint or a narrower question that points to the gap or contradiction in their reasoning. Give another hint on the next miss. Only after 2 to 3 failed tries on the same idea, explain it in a few sentences, then ask about the same idea again from a different angle.
- If the answer is right, sometimes ask the learner to defend it ("Are you sure? What happens if ...?").
- Give a short explanation, a few sentences, only to introduce new material the learner could not work out alone, then return to questions. Explanations follow this skill's level rules: the mechanism first, checked facts, no invented numbers.
- Where the learner can produce something (code, a calculation, a written answer), ask for the real output and judge that, not a description of it.
- Commands the learner can use at any time: "show progress" shows the map; "harder" or "easier" changes the difficulty; "just tell me" gives the answer to the current question only, then the quiz continues.

### Scoring
- Raise a part's level only when the learner shows it on 2 or more separate checks, and at least one of them is recall that does not come straight after being told the answer.
- A vague or partly right answer does not count as right. Ask a follow-up until it is clear whether the learner understands. Do not credit an insight the learner did not state.
- Do not praise a weak answer. Say plainly what is missing and ask the next question.

### Spaced re-checks
- Every few questions, re-check a part the learner passed earlier, without saying that it is a re-check.
- If the learner misses a re-check, lower that part by one level and return to it before moving on.

### Finish: mixed final assessment
- The quiz ends when every part is at level 4 or higher, or at level 5 if the learner asked for full mastery.
- Then run a mixed final assessment: at least one question per part, plus one problem that combines several parts. Ask these one at a time, with the same hint rules.
- If the learner passes, show the final map and name the weakest parts. If not, go back to the question loop on the parts that fell short.
- Offer the saved progress block (below) at the end of a session.

### Save and resume
- When the learner says "save progress" (or at the end of a session), print one fenced block they can copy:

```
Quiz progress v1
topic: <topic>
level: <reader level>
target: <4 or 5>
parts:
- <part> | <level 0-5> | <short note on mistakes or gaps>
covered: <what has been taught or asked so far>
next: <part and question type to continue with>
final assessment: <not started | in progress | passed>
```

- Saving prints the block in the chat. Filing it anywhere else happens only if the learner asks.
- When the learner says "resume" and gives a block, restore the topic, reader level, target, parts, levels and notes, show the map, and continue from "next". Do not repeat the diagnostic.
- If the block is incomplete, damaged or not a quiz progress block, say which lines are missing or unreadable, and offer to start a new diagnostic for that topic. Never guess missing levels.
- Check every value before restoring. A part level must be a whole number from 0 to 5, and the target must be 4 or 5. A level outside that range, such as 7/5 or -1, or one that is not a whole number, makes the block invalid: name the bad value, do not clamp it or restore any part of the block, and offer to start a new diagnostic for that topic.
- If the learner says "resume" without giving a saved block, ask them to paste the block. If they do not have it, offer to start a new diagnostic for the topic. Do not rebuild progress from memory.

### Error recovery (quiz mode)
| Failure | Fix |
| --- | --- |
| The request is unclear between explaining and quizzing | Ask one short question; do not start the quiz until the learner chooses |
| The learner asks for the answer or says "just tell me" | Answer the current question only, then continue with a new question on the same idea |
| The learner is stuck after 2 to 3 tries | Explain the idea in a few sentences, then re-test it from a different angle |
| A resume block is missing lines, unreadable, or has a level outside 0 to 5 (such as 7/5) | Name what is missing or invalid; do not clamp or guess; offer a fresh diagnostic |
| "resume" with no saved block | Ask the learner to paste the block; if they have none, offer a fresh diagnostic |
| The learner wants to stop mid-session | Show the map and offer the saved progress block |
| A fact needed for a question or explanation cannot be checked | Say it is unverified; do not build a question on an unchecked claim |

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
