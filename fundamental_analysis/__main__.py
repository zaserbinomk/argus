import argparse, json
from .core import load, metrics, score

def main(argv=None):
    p = argparse.ArgumentParser(prog="fundamental-analysis")
    sub = p.add_subparsers(dest="cmd")
    a = sub.add_parser("analyze", help="analyze one ticker")
    a.add_argument("ticker")
    b = sub.add_parser("rank", help="rank all tickers by composite score")
    b.add_argument("--top", type=int, default=10)
    args = p.parse_args(argv)
    rows = load()
    if args.cmd == "analyze":
        r = next((x for x in rows if x["ticker"].upper() == args.ticker.upper()), None)
        if not r:
            print("unknown ticker"); return 1
        print(json.dumps({"ticker": r["ticker"], "name": r["name"], "metrics": metrics(r), "score": score(r)}, indent=2))
    elif args.cmd == "rank":
        ranked = sorted(rows, key=lambda x: -score(x))[: args.top]
        print("| # | Ticker | Name | Score |")
        print("|---|---|---|---|")
        for i, r in enumerate(ranked, 1):
            print("| %d | %s | %s | %s |" % (i, r["ticker"], r["name"], score(r)))
    else:
        p.print_help()
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
