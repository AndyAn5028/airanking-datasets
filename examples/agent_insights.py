#!/usr/bin/env python3
"""Reproduce the three agent insights in INSIGHTS.md from the local snapshot.

No dependencies. Run from the repo root:
    python examples/agent_insights.py
"""
import json
import os
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = json.load(open(os.path.join(ROOT, "data", "site_data.json"), encoding="utf-8"))

AGENT_CATS = {
    "cli-agent", "personal-agent", "coding-agent", "creative-agent",
    "enterprise-agent", "agent-platform", "rpa",
}


def is_agent(app):
    return any(c in AGENT_CATS for c in (app.get("cats") or []))


def main():
    meta = DATA["meta"]
    apps = DATA["apps"]["day"]
    models = DATA["views"]["global"]
    strip = DATA["strip"]

    print("Data day: %s  |  Collected: %s" % (meta["anchor_date"], meta["updated"]))
    print("App subset: %.1f%% of total value, %.1f%% of total requests\n" % (
        sum(a.get("val", 0) for a in apps) / strip["total_val"] * 100,
        sum(a.get("req", 0) for a in apps) / strip["total_req"] * 100,
    ))

    # Insight 1: agent share of app value over 6 days
    print("== 1. Agent share of app-board value ==")
    labels = apps[0].get("histLab", [])
    total_h = [0.0] * len(labels)
    agent_h = [0.0] * len(labels)
    for a in apps:
        for i, v in enumerate(a.get("hist") or []):
            if i < len(total_h):
                total_h[i] += v
                if is_agent(a):
                    agent_h[i] += v
    for i, lab in enumerate(labels):
        share = agent_h[i] / total_h[i] * 100 if total_h[i] else 0
        print("  %s  %.1f%%" % (lab, share))

    cli = [a for a in apps if (a.get("cats") or [""])[0] == "cli-agent"]
    cli_val = sum(a.get("val", 0) for a in cli)
    cli_req = sum(a.get("req", 0) for a in cli)
    app_val = sum(a.get("val", 0) for a in apps)
    app_req = sum(a.get("req", 0) for a in apps)
    print("  cli-agent: %d apps, %.1f%% of value, %.1f%% of requests" % (
        len(cli), cli_val / app_val * 100, cli_req / app_req * 100))

    # Insight 1b: unit economics by primary agent category (mutually exclusive)
    print("\n  $/req by primary agent category (cats[0]):")
    sub = defaultdict(lambda: [0.0, 0.0])
    for a in apps:
        c = (a.get("cats") or [""])[0]
        if c in AGENT_CATS:
            sub[c][0] += a.get("val", 0)
            sub[c][1] += a.get("req", 0)
    for cat, (val, req) in sorted(sub.items(), key=lambda x: -(x[1][0] / x[1][1] if x[1][1] else 0)):
        print("    %-16s $/req=%.4f" % (cat, val / req if req else 0))

    # Insight 2: input-side economics
    print("\n== 2. Input-side economics ==")
    m1m = sum(1 for m in models if (m.get("ctx") or 0) >= 1_000_000)
    print("  models with >=1M context: %d/%d" % (m1m, len(models)))
    by_name = {m["name"]: m for m in models}
    opus = by_name["Claude Opus 5.5"]
    flash = by_name["Deepseek V4.1 Flash"]
    opus_ppr = opus["val"] / opus["req"]
    flash_ppr = flash["val"] / flash["req"]
    print("  Opus 5.5 $/req=%.5f vs DeepSeek V4.1 Flash $/req=%.5f -> %.0fx" % (
        opus_ppr, flash_ppr, opus_ppr / flash_ppr))
    for m in sorted(models, key=lambda m: -(m.get("req") or 0))[:3]:
        print("    %-24s %.1fM req, $%.2f/request" % (
            m["name"][:24], m["req"] / 1e6, m["val"] / m["req"]))

    # Insight 3: capability-label gap
    print("\n== 3. Capability-label gap ==")
    for field in ("agentic", "coding", "intel"):
        missing = sum(1 for m in models if m.get(field) is None)
        print("  %-8s null for %d/%d models" % (field, missing, len(models)))

    subset_val = sum(a.get("val", 0) for a in apps) / strip["total_val"] * 100
    subset_req = sum(a.get("req", 0) for a in apps) / strip["total_req"] * 100
    print("\nReproduce note: app subset is %.1f%% of value / %.1f%% of requests — "
          "do not extrapolate to the whole board. See INSIGHTS.md Boundaries." % (
              subset_val, subset_req))


if __name__ == "__main__":
    main()
