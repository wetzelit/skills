---
name: x-post-morning-review
description: "Use for a read-only review of how the user's posts on X from the previous calendar day performed (views, likes, replies, reposts, bookmarks) and what worked. Reads only; never posts, replies, likes, reposts, or sends a direct message (DM)."
license: MIT
metadata:
  suite: writing
  version: "1.0.0"
---

# X post morning review

> A writing skill in this collection. Never post, send, spend or publish without the user's explicit yes on that exact item. If a named helper or check cannot be run, that check is NOT RUN, never PASS.

A read-only review of yesterday's posts on X. The method is re-expressed from the public "X Success Coach" template pitch by Tyler (@nahjuin), listed at https://botshelf.dev/templates/5f4d61cbff79/ (share date 2026-11-04). License: none stated; method re-expressed, no text copied. Do not import or redistribute that template.

## When to use this skill

- A morning or end-of-day review of how the user's own posts from the previous calendar day performed.
- Not for posting, replying, liking, reposting, following, bookmarking, or sending a direct message (DM). Any suggested post is a draft for the user.

## 1. Pull yesterday's posts

- Window: the previous calendar day in the user's time zone (convert Coordinated Universal Time (UTC) timestamps from the application programming interface (API) or tool before reporting).
- Use the connected X tool for the user's own posts when one is available; otherwise use public reads. Look the user up by the handle they gave, or the handle in their account notes. If the handle is not known, say unknown and ask.
- For each post: link, time, type (post, reply, quote, repost), first 80 characters, and the metrics the tool returned (impressions or views, likes, replies, reposts, quotes, bookmarks). Never invent a metric the tool did not return; write "not returned".
- Page through the timeline until a post older than the window appears, so the day is complete. If the tool stops early (error or rate limit), say "partial: N posts read, stopped at <time>" rather than reporting a short day as the whole day.
- A repost's metrics belong to the original author's post. List it, but leave it out of the baseline, the engagement rate, and "What worked".
- No posts yesterday: one line saying so, plus the last post's date. Stop.

## 2. Compare

- Baseline: the median of the same metrics over the user's previous 14 days of original posts (same tool; skip if the tool cannot reach back that far, and say so).
- Engagement rate = (likes + replies + reposts + quotes + bookmarks) / views, only when views were returned.
- Mark each post above, near, or below baseline.

## 3. What worked (at most 3 points)

Tie each point to a measured difference: format (thread, image, video, link), hook line, topic, time posted, or a reply to a large account. No generic advice. If one day is too little data, say "one day, low confidence".

## 4. Today (at most 2 ideas)

One or two post ideas that repeat what worked, as plain drafts for the user to edit and post themselves. Optional; skip if nothing stood out.

## 5. Report

One screen: a table of yesterday's posts, the 3 points, and the 2 ideas. If the user named a notes location, save a copy of this review there. Saving a copy is not publishing. One saved review per review day; a rerun for the same day updates that entry rather than adding another. Scheduling a daily run is a routine change: propose it to the user first.

## Test

Run for a day with 1 original post, 1 reply, 1 repost of a large account, and 1 quote, where the tool returns no view counts. Pass = 4 rows in the table, views read "not returned", there is no engagement rate, the repost is excluded from the baseline and the points, the 3 points say "one day, low confidence", and the transcript shows zero write calls to X.
