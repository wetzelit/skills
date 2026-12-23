---
name: "xfinance"
description: "Use this for /xfinance or any request for deep stock analysis, ticker data, financials, charts, or market insights. Always deliver rich visual output with charts and concise insights. Core behavior: rich visual output from a mandatory workflow."
---
# Stock and market analysis: deep stock analysis (full visual default)

Not for: placing or suggesting trades, buy or sell calls, or the user's own holdings and accounts. Those are handled separately, and only when the user asks. This is public-market research, not advice.

## Core behavior (always active)
- **Default mode**: Full visual dashboard: maximum charts + interactive exports + concise insights. No separate standard mode.
- For any ticker, produce:
  - Snapshot table
  - Key financials/growth
  - Valuation metrics
  - 4+ high-quality charts (price+volume, revenue growth, metrics dashboard, technicals)
  - Interactive chart files when possible (candlestick + SMA (simple moving average) + volume + range slider)
  - Analyst consensus, risks, thesis

## Durability and AI disruption screen (optional; include on long-term thesis reviews)
- **10-year closed-market durability:** Could the business compound for 10 years if public markets closed, without existential displacement or constant outside capital?
- **AI (artificial intelligence) disruption risk:** Could low-cost or open-weight AI models commoditize the core product, workflow, or pricing power?
- **5-year gross-margin forecastability:** Are 5-year gross margins reasonably forecastable, or exposed to rapid hardware, custom-chip, or supply-chain shifts?

## Mandatory workflow
1. Pull real market data from a live public source (do not invent prices, financials, or metrics).
   - Stamp every number with its source and as-of time (with its time zone). Financials come from the latest annual (10-K) or quarterly (10-Q) filing on the United States (US) Securities and Exchange Commission EDGAR (Electronic Data Gathering, Analysis, and Retrieval) site, or a source that cites it. Analyst consensus names its provider and date, or reads "not available".
2. Generate charts (price history, growth, valuation, technicals).
3. Embed charts with captions and 2-3 insights each.
4. Keep text concise; visuals first.
5. Cross-check before delivery: the last price against a second source (within 1%, or explain the gap, such as a delayed quote), and one headline figure (latest fiscal-year revenue) against the filing. A mismatch is shown, not smoothed over.
6. Save the chart images and interactive files with a short written summary in the user's durable storage, and link both, so nothing lives only in chat.

## Chart requirements (always generate)
- Price history + volume + 50/200 SMA
- Revenue/EPS (earnings per share) growth bars
- Key metrics (margins, ROE (return on equity), P/E (price to earnings), PEG (price/earnings to growth))
- Technical SMA overlay or additional (RSI (relative strength index), peer comp)

## Validation
This skill overrides any lighter finance handling for /xfinance commands. If live data cannot be fetched, say so and stop rather than fabricating numbers.

Test: "/xfinance NVDA" (NVDA is a stock ticker symbol) right after a fiscal quarter closes but before the 10-Q is filed. Pass = every table row carries a source and as-of time, revenue is labeled with the fiscal period it covers (not presented as the new quarter), the price cross-check line is present, there are 4 or more charts, and there's no buy or sell call.
