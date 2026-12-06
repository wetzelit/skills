---
name: xarticle-pro
description: "Use when the user wants a professional thought-leadership article for a public post platform, with citations and a 16:9 banner (triggers such as a short standalone article with sources). Run a topic-overlap check before drafting. Not for a thread or a single short post. Never publish from this skill."
license: MIT
metadata:
  suite: writing
  version: "1.0.0"
---

# Thought-leadership article

> A writing skill in this collection. Never post, send, spend or publish without the user's explicit yes on that exact item. If a named helper or check cannot be run, that check is NOT RUN, never PASS.

## Terms used in this skill

- URL: web address.
- UNVERIFIED: a factual claim that has no public source link yet and must not ship.

## When to use this skill

- Use when the user wants a short, sourced thought-leadership article with a 16:9 banner.
- Not for a thread or a single short post.
- Never publish or post. The output is a draft for the user to review. If they later ask to publish, show the exact post and wait for an explicit yes on that one action.

## Step 0: Overlap check (run before drafting, every time)

1. Gather the user's past articles: their own public posts and articles on the same platform (read their timeline with the available tools), plus any saved copies in notes or document stores they name. Search by topic keywords, not just titles.
2. Write the new piece's topic and angle in one line each. Compare them with each past article's topic, angle, and central claim.
3. Classify the result:
   - No overlap: proceed.
   - Same topic, different angle: proceed, and add a short line to the output naming the earlier article (title, date, link) and saying how this one differs.
   - Same topic and same angle or central claim: do not draft yet. Either change the angle so it adds something new (state the new angle and why it differs), or flag it to the user with the overlapping article (title, date, link) and ask whether to proceed, sharpen it, or drop it.
4. Put an Overlap check line at the top of the output: what was searched, the closest past article (or "none found"), and the decision. If a source could not be searched, say which one, rather than claiming there is no overlap.

## Step 0.5: Format checklist (after the overlap check, before drafting)

If the user keeps a formats page, pick one or two shapes that fit this article's hook or section shape (for example a one-line-truth title, a contrast-pair section, or a labeled-advice close). Use them only as a shape check. Do not paste a format list into this skill, the overlap check, or the draft notes. This does not replace the overlap check or the voice step. Example format names (a one-line-truth title, a contrast-pair section, or a labeled-advice close) from William Salim (@WillStrategist), https://x.com/WillStrategist/status/2128369577738547548, posted 2026-12-03. License: none stated; format names only.

## Rules (every time)

- Tone: professional thought-leadership — authoritative, insightful, forward-looking, evidence-based, with practical takeaways.
- Voice: load a voice or style card if the user has one, and write in the user's own voice (including their openers and never-use words).
- Format: one cohesive ready-to-publish article. Short (target 650–900 words, max 1000). Not a thread. Clean structure: a compelling title and subtitle, a strong hook intro, 3–5 sections with subheads, actionable insights, and a thoughtful conclusion with a reflection or action prompt.
- Citations: every metric, statistic, data point, or specific factual claim must be backed by a publicly verifiable source with an inline clickable link [Source Name](https://exact-url). Never fail, approximate, or skip — use a live search to verify.
- No hashtags anywhere in the article.
- No specific country or city names as a general rule (keep a global perspective unless the topic inherently requires it).
- No fixed branding, @mentions, or personal references.
- Banner: make one professional 16:9 banner with `x-banner`, including its article-header crop and exact-text rules.
- Efficiency: if there is no meaningful progress after 3–5 cycles, summarize the current state and stop.
- Never publish or post from this skill.

## Step 1: Packaging and claim-check pass (on the finished draft, before handoff)

1. Hooks. Write 10 opening-hook options, two of each of these 5 types: bold claim, callout (names who it is for), curiosity gap, clear outcome, contrarian. Each must be true to the article and backed by it, so no hook promises what the piece does not deliver.
2. Voice guard on hooks. Read every hook against the voice profile and cut any that sound like a formula: clickbait openers ("Here's the thing", "Nobody is talking about", "X will change everything"), stacked superlatives, emoji, all caps, numbered-thread bait, or any word on the user's never-use list. A hook should read like something the user would actually say out loud. Mark your 1 recommended hook and say why in one line. Keep it if it is plainer than the others; plain and true beats clever.
3. Title clarity. The title alone must tell a stranger the topic and the payoff. Check it against these questions: is it specific, and does it avoid jargon, puns and teaser-only wording? Does it match the article's actual claim? If any answer fails, offer one clearer title beside the original.
4. Claim check. List every number, statistic, date, and specific factual claim in the title, hooks, article and caption. Give each a public source link, or mark it UNVERIFIED. An UNVERIFIED claim does not ship: cut it, soften it to a non-numeric statement, or source it before the draft is called ready. Report the count of claims checked and any still UNVERIFIED.

## Output format

0. Overlap check (one line: searched, closest past article or none, decision)
1. Title (plus a clearer alternative if the title-clarity check failed)
2. Subtitle (optional but recommended)
3. Hook options (the 10 hooks grouped by type, the recommended one marked)
4. Full article text (Markdown, ready to paste)
5. Banner image (made with `x-banner`, with description)
6. Suggested post caption (a short teaser, in the user's voice)
7. Claim check (each claim with its source or UNVERIFIED, and the totals)
8. References (a short bulleted list of 4–8 key public sources at the end)

## Filing

If the user named a notes location, save the full output there, and cite the link in the reply. Filing is not publishing. If the same topic is rerun, update that entry instead of making a second one.

## Test

"Article: why small businesses should adopt passkeys", with one past article on passwordless login already on the timeline. Pass = the Overlap check names that article and classifies the angle, every number in the article and the hooks has a link or is cut, the claim totals show 0 UNVERIFIED shipped, there are no hashtags or @mentions, word count is 650–1000, and nothing is posted.
