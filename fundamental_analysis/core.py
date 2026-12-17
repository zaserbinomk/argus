import csv
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data" / "financials.csv"

def load(path=None):
    p = Path(path) if path else DATA
    with p.open(newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    for r in rows:
        for k in r:
            if k not in ("ticker", "name"):
                r[k] = float(r[k])
    return rows

def metrics(r):
    return {
        "gross_margin": r["gross_margin_pct"],
        "operating_margin": r["operating_margin_pct"],
        "fcf_margin": r["fcf_margin_pct"],
        "roe": r["roe_pct"],
        "rev_growth": r["rev_growth_pct"],
    }

def score(r):
    m = metrics(r)
    s = (0.25 * m["gross_margin"] + 0.15 * m["operating_margin"] + 0.25 * m["fcf_margin"]
         + 0.2 * min(m["roe"], 60) + 0.15 * min(m["rev_growth"], 40))
    return round(s, 1)
