<p align="center">
  <a href="https://zaserbinomk.github.io/fundamental-analysis/">
    <img src="docs/assets/banner.svg" alt="Fundamental Analysis" width="840">
  </a>
</p>

<a href="https://zaserbinomk.github.io/fundamental-analysis/">⬆️ Open the Fundamental Analysis website</a>

# Fundamental Analysis — Automated Stock Ratio Analysis and Scoring

> **Fundamental analysis** on autopilot: margin, return and growth ratios from a single CSV, rolled into a transparent 0–100 score and a ticker ranking.

## What it does
- Computes gross margin, operating margin, FCF margin, ROE and revenue growth per ticker.
- Scores each company: 25% gross margin · 15% operating margin · 25% FCF margin · 20% ROE · 15% growth.
- `rank` prints the whole universe sorted; `analyze` dumps one ticker's metrics as JSON.
- A bundled `data/financials.csv` ships with 8 large-cap examples — swap in your own.

## Quick start
```bash
python -m fundamental_analysis analyze AAPL
python -m fundamental_analysis rank --top 10
```

## FAQ
**What is fundamental analysis?** — Evaluating a company's financial statements — margins, returns, growth — to estimate its value.
**What do the scores mean?** — A relative ranking of the bundled data, not a buy/sell signal.
**Is this investment advice?** — No.

## Disclaimer
Educational and informational use only. Not investment advice.
