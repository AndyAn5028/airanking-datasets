# Read-only Data API v1

> airanking.cc offers a set of read-only JSON endpoints with **no key, no quota and no SLA**. The output is the same data that backs the ranking pages.
> Scope is limited to **verifying, analysing and visualising** this site's derived results — it is not the upstream OpenRouter official Data API, and must not be repackaged as a competing free API.
> Live entry: https://airanking.cc/api/ ｜ This repo's `api/v1/` holds a **snapshot copy** of the same endpoints (data day 2026-12-09).

---

## Endpoints

| Path | Description | Snapshot in this repo |
|---|---|---|
| `/api/v1/index.json` | Service index | `api/v1/index.json` |
| `/api/v1/meta.json` | Methodology version · update commitment · licence · **field contract (machine-readable, authoritative)** | `api/v1/meta.json` |
| `/api/v1/models.json` | Base-model board (global view, default) | `api/v1/models.json` |
| `/api/v1/models-us.json` | Base-model board (US view) | `api/v1/models-us.json` |
| `/api/v1/models-cn.json` | Base-model board (mainland China view) | `api/v1/models-cn.json` |
| `/api/v1/agents.json` | AI Agents board (week window, default) | `api/v1/agents.json` |
| `/api/v1/agents-day.json` | AI Agents board (day window) | `api/v1/agents-day.json` |
| `/api/v1/agents-month.json` | AI Agents board (month window) | `api/v1/agents-month.json` |
| `/api/v1/spaces.json` | Open-source Spaces board (by cumulative likes) | `api/v1/spaces.json` |
| `/api/v1/mobile.json` | Mobile heat board (two groups side by side) | `api/v1/mobile.json` |

All endpoints are plain HTTPS GETs returning compact JSON (`index.json` and `meta.json` are pretty-printed for humans).

---

## Quick calls

```bash
# Global model board: data day, methodology, and the top item
curl -s https://airanking.cc/api/v1/models.json \
  | jq '.as_of, .methodology, (.items[0] | {rank, name, usage_value_usd})'

# Next scheduled rebuild
curl -s https://airanking.cc/api/v1/meta.json | jq '.update.next_expected_rebuild'
```

No jq needed — the Python standard library is enough:

```python
import json, urllib.request
d = json.load(urllib.request.urlopen("https://airanking.cc/api/v1/models.json"))
print(d["as_of"]["data_day"], d["items"][0]["name"], d["items"][0]["usage_value_usd"])
```

`examples/api_fetch.py` is a complete example: it tries the live API first, falls back to the `api/v1/` snapshot when the network fails, and compares the data days.

---

## Response structure (common)

Every data endpoint carries its own metadata, so callers can tell which methodology version they are reading without a separate document:

| Field | Meaning |
|---|---|
| `api` | API name, version, docs URL, endpoint name, `generated_at` |
| `methodology` | `version` (semantic version) + `spec_hash` (methodology fingerprint) + `doc` |
| `as_of` | `data_day` (source site's UTC calendar day), `collected_at` (collection moment), `generated_at` (this generation), `history_days`, `snapshot_days` |
| `items` | Board array; field contract in `meta.json` → `fields` |

**Dual timestamps**: `data_day` and `collected_at` are independent clocks — neither can be derived from the other. Collected before 08:00 Beijing → data day = Beijing day − 2; after → − 1. Callers should compare `data_day` to detect a new day, not poll the file for changes.

**Versioning**: `methodology.version` and `spec_hash` are two independent markers. If the spec hash changes while the semantic version does not, treat the methodology as changed. Callers needing deterministic parsing can watch `spec_hash` directly.

---

## Field contract

The authoritative machine-readable copy is under `fields` in `/api/v1/meta.json` — a full copy is in this repo's `api/v1/meta.json`. Main fields:

- **Model board**: `rank`, `name`, `slug`, `usage_value_usd` (weekly Adoption Value), `requests`, `input_tokens_per_request`, `usage_value_share_pct`, `score` / `score_lo` / `score_hi` (composite score and error band), `price_changed`, `has_price`, `price_per_mtok_usd`, `intel` / `coding` / `agentic` (capability-index weights), `history`.
- **Agents board**: `rank`, `title`, `slug`, `categories`, `homepage`, `usage_value_usd`, `requests`, `request_share_pct`, `momentum`, `score`, `data_source` (`openrouter_measured` / `openrouter_data_api` / `cn_estimated`), `history`.
- **Spaces board**: `rank`, `id`, `name`, `author`, `likes`, `trend_score`, `sdk`, `modified`, `created`, `tags`, `index`.

**Deliberately not exposed**: upstream change figure `change`, Chinese model aliases (`zh` / `zhName`), per-model raw capability scores (only their weights are published), third-party news headlines (copyright outside what we can license).

---

## Update commitment

- Two full rebuilds per day (06:00 / 18:00 Beijing); each refreshes `generated_at`.
- Any moment returns the last successful build; a failed run is never published, and the live site never rolls back to offline or cached data.
- History series are neither interpolated nor smoothed — only real data days.
- Fields are added, never removed; existing field meanings do not change. Backwards-compatible changes keep the `v1` path; breaking changes go to `/api/v2/`, with `v1` remaining available.
- Endpoints are static files served from the edge, atomically replaced with the site on each rebuild.

**Explicitly not committed**: data-day freshness, full-industry coverage, absolute precision, SLA/uptime, or a complete archive of any historical day's board (only recent trend series are provided).

---

## Licence & attribution

The upstream OpenRouter rankings are CC BY 4.0, and this API's derived results are CC BY 4.0 as well. Attribution is mandatory, verbatim:

```
Source: OpenRouter (openrouter.ai/rankings), as of 2026-12-10T10:55:51.575Z.
AI Ranking (https://airanking.cc), data day 2026-12-09
```

If you redistribute the **data itself** (rather than quoting a figure), add one line per the upstream docs:

```
Licensed under CC BY 4.0.
```

You **may not** republish the derived data returned here, or the upstream raw data, as a competing free API. For upstream raw daily token data, call the official OpenRouter Data API directly.

---

## Limitations

`api/v1/` in this repo is a **snapshot of one data day (2026-12-09)**, not a live interface. Call the live endpoints for the latest data. The snapshot is byte-identical to the live source; verify by comparing `as_of.data_day` and `methodology.spec_hash`.
