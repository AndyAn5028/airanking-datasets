#!/usr/bin/env python3
"""Example: call airanking.cc read-only API, fall back to the repo snapshot offline.

Run:
    python examples/api_fetch.py
"""
import json
import os
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SNAPSHOT = os.path.join(HERE, "..", "api", "v1", "models.json")
URL = "https://airanking.cc/api/v1/models.json"


def fetch(url, timeout=15):
    """Try the live endpoint; return None on failure."""
    try:
        with urllib.request.urlopen(url, timeout=timeout) as r:
            return json.load(r)
    except Exception as e:
        print(f"[live fetch failed] {e}")
        return None


def main():
    d = fetch(URL)
    if d:
        source = "live API"
    else:
        with open(SNAPSHOT, encoding="utf-8") as f:
            d = json.load(f)
        source = "repo snapshot api/v1/models.json"

    a = d["as_of"]
    m = d["methodology"]
    print(f"Source: {source}")
    print(f"Data day: {a['data_day']}  |  Collected: {a.get('collected_at_local')}")
    print(f"Methodology: {m['version']}  |  spec: {m['spec_hash']}")
    print()
    print("== Global model board, Top 5 ==")
    for it in d["items"][:5]:
        val = it.get("usage_value_usd")
        amt = f"${val / 1e6:,.1f}M/week" if isinstance(val, (int, float)) else "—"
        print(f"{it['rank']:>2}. {it['name']:<26} {amt}")
    print()
    print("Licence:", d.get("license", {}).get("derivative", {}).get("license", "see API.md / DATA_LICENSE.md"))
    print("\nNote: figures are estimates converted at list prices, not actual vendor revenue; "
          "not investment advice.")


if __name__ == "__main__":
    main()
