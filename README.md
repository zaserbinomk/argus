<p align="center">
  <a href="https://zaserbinomk.github.io/fundamental-analysis/">
    <img src="docs/assets/banner.svg" alt="Fundamental Analysis" width="840">
  </a>
</p>

<a href="https://zaserbinomk.github.io/fundamental-analysis/">⬆️ Open the Fundamental Analysis website</a>
<p align="center">
<img src="https://img.shields.io/badge/python-3.10%2B-3776ab?logo=python&logoColor=white" alt="Python">
<img src="https://img.shields.io/badge/license-MIT-3da639" alt="License">
<img src="https://img.shields.io/badge/deps-stdlib%20only-0f766e" alt="Deps">
</p>

<h1 align="center">Fundamental Analysis</h1>

<p align="center"><em>Fundamental analysis — ratios, scoring and peer comparison from one CSV.</em></p>

---

## What it does

- Gross / operating / FCF margin, ROE and revenue growth
- Composite score with fixed weights — no hidden model
- `analyze` one ticker or `rank` the whole universe

## Quick start

```bash
git clone https://github.com/zaserbinomk/fundamental-analysis
cd fundamental-analysis
python -m fundamental_analysis analyze AAPL
```

Sample output:

```text
→ score 35.7 | gross 46.2 | fcf 27.1 | roe 157
```

## Commands

| Command | What it does |
|---|---|
| `analyze TICKER` | dump one ticker's metrics + score (JSON) |
| `rank --top N` | rank all tickers by composite score |

## FAQ

**What is fundamental analysis?** — Evaluating a company's financial statements to estimate its value.

**What do the scores mean?** — A relative ranking of the bundled data, not a buy/sell signal.

**Is this investment advice?** — No — educational use only.

## Disclaimer

Educational and informational use only. Not investment advice.

## Citation

```bibtex
@software{fundamental-analysis,
  title = {Fundamental Analysis},
  author = {zaserbinomk},
  year = {2026},
  url = {https://github.com/zaserbinomk/fundamental-analysis}
}
```

Architecture: `core.py` (pure stdlib) → `__main__.py` (CLI) → `data/` (bundled CSV) → `docs/` (GitHub Pages landing).

Code: https://github.com/zaserbinomk/fundamental-analysis

## Markets & indices

Analyze any company with financial statements — S&P 500, Nasdaq and Dow Jones members, or ADRs such as constituents of the Hang Seng Index and Nikkei 225.

<!-- Last updated: 2026-12-18 -->
