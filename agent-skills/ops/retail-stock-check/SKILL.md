---
name: retail-stock-check
description: "Use when asked to check a product's price or stock at a retailer. Read-only: report the current price and availability with links, and hand any buy or cart action back to the user. Never buy."
license: MIT
metadata:
  suite: ops
  version: "1.0.0"
---

# Retail stock check

> An ops skill in this collection. Never post, send, spend or publish without the user's explicit yes on that exact item. If a named helper or check cannot be run, that check is NOT RUN, never PASS.

Check price and stock for one product at one or more retailers. Read-only. The deliverable is the current price and stock with links, and the next action handed to the user.

## When not to use

- The user wants to buy, add to cart, or check out — hand that to a shopping or purchases skill, or stop and wait for an explicit yes on that item.
- The user asks whether a price is good or whether to wait for a drop — that needs price history, so use a shopping or price-history skill if one is installed, otherwise say so and stop short of a buy recommendation.
- Package tracking, returns, or "where is my order" — use an orders skill if one is installed.

## Required inputs

- Product (name, model or stock keeping unit (SKU), variant: size, color, pack count) — infer harmless defaults and say so.
- Retailer or retailers; if none are named, use the user's preferred retailer from their notes, or ask.
- Optional: target price, postal code for local stock, deadline.

If the product name maps to several SKUs or variants and the difference would change price or stock (size, color, pack count, refreshed model year), stop and ask which one before reading a page. Do not pick a variant silently.

## Sequence

1. **Amazon (example of a store that blocks automated browsers).** Do not open Amazon in an automated browser.
   - Build the product link (use the Amazon Standard Identification Number (ASIN) in `https://www.amazon.com/dp/<ASIN>`) and a search link (`https://www.amazon.com/s?k=<query>`).
   - Use public deal and price coverage (deal sites, price-history trackers, news) to report the latest public price and stock signal, with source and date. Label it "public coverage, not a live read".
   - Hand the live check or action to the user with the links.
2. **Other stores.** If a site-playbook skill for that store is installed, follow its read-only lookup, deep link, and stop rules. If no playbook exists, use the store's own search or product uniform resource locator (URL) and read only.
3. **Read** price, stock or availability (online and, if asked, local store), seller, variant, and delivery date as shown. Never invent a number; if the page did not show it, say so.
4. **If any site blocks the check** (bot wall, captcha, access denied, sign-in wall): stop on that site. Do not retry with workarounds. Give the user the direct product or search link and log that run as blocked (not failed).
5. **Report** — short bullets per retailer: product link, price, in stock / out / limited, seller, delivery date, source (live read / public coverage + date). Flag target-price hits and out-of-stock or late delivery.
6. **Hand off** — any buy, add-to-cart, price-alert signup, or hold goes to the user as one line with the link, waiting for their explicit yes.

## Do not

- Buy, add to cart, start checkout, or sign up for alerts without the user's explicit yes for that item.
- Open Amazon in an automated browser.
- Bypass a block (no captcha solving, no session or cookie tricks, no alternate scrapers).
- Present public coverage as a live price.

## Validate

- Amazon was checked via links and public coverage only.
- Non-Amazon stores used the matching site playbook when one exists.
- Every price or stock line names its source and time.
- Blocked sites are logged as blocked, with the direct link given to the user.
- No cart or purchase action was taken.

## Example of a correct result

- Amazon: product link, price from public deal coverage dated today; the live check is the user's (link).
- Another store: in stock for shipping, price, arrives on a named day (live read).
- A third store: blocked by a bot check — direct link given, logged blocked.
