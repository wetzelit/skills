---
name: official-index-watch
description: "Use when asked to check official United States (US) equity index additions and deletions from the official index providers named in the skill, or an optional top-10 US companies screen by year-over-year revenue growth at a market cap of at least $2 billion. Official notices only; no trading advice."
license: MIT
metadata:
  suite: research
  version: "1.0.0"
---

# Official index watch

> A research skill in this collection. Never post, send, spend or publish without the user's explicit yes on that exact item. If a named helper or check cannot be run, that check is NOT RUN, never PASS.

## Terms used in this skill

- S&P DJI: S&P Dow Jones Indices, the index provider of that name.
- DJI: Dow Jones Indices, used here in S&P DJI.
- FTSE: the FTSE Russell index family (published by the index provider of that name).
- MSCI: the index provider of that name.
- REIT: real estate investment trust.
- SEC: Securities and Exchange Commission.
- US: United States.

On-demand or scheduled check of official United States (US) equity index additions and deletions, plus an optional top-10 US revenue-growth screen. Informational only.

## Sources (official notices only)

- **S&P Dow Jones Indices (S&P DJI):** official press releases for the S&P 500, S&P MidCap 400, and S&P SmallCap 600.
- **Nasdaq:** official press releases or index notices for the Nasdaq-100.
- **FTSE Russell:** official Russell US index add and delete or corporate-action notices (note when a removal is conditional on deal close or delisting).
- **MSCI:** all five official lists — Standard, Small Cap, Micro Cap, US Equity, and real estate investment trust (REIT).

## Steps

1. Check the log the user named (or create one if they asked for a recurring watch) to see what has already been logged. Decide newness strictly against the log, never from the notice date alone.
2. Pull official notices from each provider above since the last run. Never reuse old results or rely on rumor, social media, or media speculation.
3. Record every new addition and deletion with exact company name, ticker, index, effective date (note open or close), any deal or delisting condition, and a direct link to the official notice.
   - Pass every deletion; if a notice took effect before the report reaches the user, mark it clearly as **late** and state when the notice was published.
   - Note explicitly whether any change touches tickers the user asked to track.
4. Optional growth screen: list the top 10 fastest year-over-year revenue-growth US companies with market cap at least $2 billion, using latest-quarter filings with the Securities and Exchange Commission (SEC); note when tiny prior-year revenue bases inflate percentages.
5. File the dated entry to the log the user named, then run a fresh independent check against the rubric below before delivering. If a named check cannot be run, that check is NOT RUN, never PASS.

## Locks

- Never reuse old results or rely on rumor or media speculation.
- No trading advice; never trade. Informational only.
- Quiet rule: if nothing is missing from the log, file a quiet row with each provider's checked link and send nothing.

## Rubric (pass 6/8)

1. **Official, in-window notices (0–2):** only official announcements since the last run, dated in the window.
2. **Accuracy and links (0–2):** each add or delete matches its official notice and effective date, linked.
3. **Deduplication (0–2):** repeats dropped by checking the log, not the notice alone.
4. **Outcome (0–2):** every index signal matches its notice and reaches the user before the effective date.
