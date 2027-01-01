---
name: web-extraction-order
description: "Use whenever a task pulls information from a website or online service, before choosing how to fetch it: pick the cheapest method that gets complete, accurate data, verify the result, and report the method used."
license: MIT
metadata:
  suite: research
  version: "1.0.0"
---

# Web extraction order

> A research skill in this collection. Never post, send, spend or publish without the user's explicit yes on that exact item. If a named helper or check cannot be run, that check is NOT RUN, never PASS.

Use as little model work as possible when pulling information from the web, without losing accuracy or completeness.

## Order: stop at the first method that works

0. **Site playbook first.** If a site-playbook skill covers the job, follow it; it overrides this order for that site.
1. **Connected app.** Use an existing connected app if it covers the task and returns the needed data.
   1b. If there is not one, check the tool's catalog of installable connectors before writing a script. Installing or signing in to a new connector is the user's step. Name the connector and what it would unlock, ask the user, and use method 2 for public data meanwhile. Do not wait silently.
   1c. **Crawl service (when connected).** If a web-crawl or site-read service is already connected, use it as the default first tool for external website research, before a plain script or browser. Site playbooks (step 0) and other connected apps (step 1) still come first when they cover the source. Firecrawl is one example of such a service, not a requirement.
2. **Plain script.** For public data or an authorized official feed (an application programming interface (API), Really Simple Syndication (RSS), comma-separated values (CSV), JavaScript Object Notation (JSON), or static HyperText Markup Language (HTML)), fetch and process it with a script, such as curl or Python in a shell. Return only the fields the task needs. Do not open a browser unless you have to.
3. **Browser read by a script.** If the page only renders in a browser, use the agent's own browser through its sanctioned desktop helper to read the page text, rather than repeatedly analyzing screenshots. Never scrape cookies or tokens, and never drive a signed-in session from the shell.
4. **Computer use.** Use screenshots, scrolling, and clicking only for the remaining steps that need visual interaction or cannot be done reliably by methods 1 to 3.

Watches check first: if nothing is new since the last window, log "quiet" and stop.
Filter in code first: cut big inputs (inbox sweeps, ledger reads, transcripts, long pages) down with a script or query, so only summary rows reach the model.

## Rules

- **Check the result.** Verify record counts, required fields, and key details against the source. Never silently shorten, omit, or invent information.
- **Fail clearly.** If a method fails or returns incomplete or suspicious data, report the problem before moving to the next method. Log each failed method with the run. If every method fails, report the run as blocked.
- **Reuse working scripts.** Save each tested script, with its instructions and validation checks, to the notes location the user named, so recurring jobs do not rebuild it. Scripts must never contain passwords, API keys, or tokens.
- **Keep context lean.** For repeat jobs, use a routine or a short, fresh run that carries only the instructions and inputs it needs. Do not carry unrelated history.
- **Respect access limits.** Use supported access methods only. Never extract protected credentials or bypass sign-ins, CAPTCHA (a challenge-response test that tries to tell computers from humans) checks, or bot protection. A CAPTCHA or block page means stop and report it; never retry another way. Stop and escalate if a human step is needed.
- **Report the method.** Say which method was used, why the earlier ones were not suitable, and any limitations.

## Test

Pull today's active weather alerts for New York State from the National Weather Service. Pass = the report names method 2 (a plain script against the public `api.weather.gov` JSON feed) and why methods 0–1 did not apply, the alert count matches the feed's own count, only the needed fields reach the model, and no browser or screenshots were used. Rerun with the feed uniform resource locator (URL) mistyped: pass = the failed method is reported and logged before any fallback.

## Incomplete reads and failed feeds
- **Headline feeds.** Before making another request, check today's saved scan. Reuse a feed that today's scan successfully retrieved.
- **Cited articles.** Save each cited article to a file and read the saved file completely. Before handing off, run a coverage check: record each source as fully read, partially read, missed, blocked, or not needed, and record whether it is cited. Report every gap with its reason. For a cited source with a gap, use a fully read independent alternative source, or drop the claim.
- **Access limits still apply.** A 401 (unauthorized), 403 (forbidden), CAPTCHA or block page means stop on that URL. Do not fetch it another way.
- **Source Portable Document Format (PDF) files.** Save each source PDF once. If a single rendering attempt fails or times out, create a clearly labeled text PDF from text already read, and skip rendering for later PDFs in the same run. If no text is available, report the PDF as skipped. Never create a fallback copy to get around an access refusal.
