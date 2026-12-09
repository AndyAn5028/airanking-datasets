#!/usr/bin/env python3
"""Minimal example: no dependencies, reads site_data.json only.

Run:
    python examples/quickstart.py
"""
import json
import os

# Works whether run from the repo root or from examples/
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data", "site_data.json")


def usd(x):
    """Format a USD amount as e.g. $17.1M."""
    if not isinstance(x, (int, float)):
        return "—"
    return f"${x / 1e6:,.1f}M" if x >= 1e6 else f"${x / 1e3:,.1f}K"


def main():
    with open(DATA, encoding="utf-8") as f:
        d = json.load(f)

    meta = d["meta"]
    print(f"Data day: {meta.get('anchor_date')}  |  Collected: {meta.get('updated')}")
    if meta.get("or_cite"):
        print(f"Attribution: {meta['or_cite']}")
    print()

    print("== Global model board, Top 10 (sorted by composite lower bound) ==")
    for m in d["views"]["global"][:10]:
        print(f"{m['rank']:>2}. {m['name']:<26} {usd(m['val']):>9}/week  "
              f"{m['req'] / 1e6:>6.1f}M req  err +/-{m.get('score_rate') or 0:.1f}%")
    print()

    print("== Weekly app board, Top 10 ==")
    for a in d["apps"]["week"][:10]:
        print(f"{a['rank']:>2}. {a['title']:<26} {usd(a['val']):>9}/week  "
              f"{a['req'] / 1e6:>6.1f}M req")
    print()

    s = d["strip"]
    print(f"Board total: {usd(s['total_val'])}/week, {s['total_req'] / 1e8:.2f}B requests, "
          f"China share {s['cn_share']}%")
    print("\nNote: figures are estimates converted at list prices, not actual vendor revenue; "
          "not investment advice.")


if __name__ == "__main__":
    main()
