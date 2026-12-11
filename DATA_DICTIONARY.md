# Data dictionary

> Fields are added, never removed; meanings do not change. This document reflects the methodology version 2026.11.23 snapshot structure.

---

## `site_data.json` top level

| Field | Type | Meaning |
|---|---|---|
| `meta` | object | Metadata (data day, collection time, methodology version, spec hash, source attribution) — see below |
| `strip` | object | Site-wide summary: total Adoption Value, total requests, average price, model count, up/down counts, China share, etc. |
| `views` | object | Model boards, keyed `global` / `us` / `cn`, values are model arrays (50 each) |
| `views_prev` | object | Same structure from the previous snapshot (for change comparison), may be empty |
| `apps` | object | App boards, keyed `day` / `week` / `month`, values are app arrays (110 each) |
| `spaces` | object | Hugging Face Spaces, with `likes` / `trending` / `fetched` |
| `mobile` | object | Mobile app groups |
| `idx` | object | Index data, keyed `global` / `us` / `cn` |

### Key `meta` fields

| Field | Meaning |
|---|---|
| `updated` | Collection time with timezone (e.g. `2026-12-11 07:28 +0800`) |
| `anchor_date` | Data day (source site's UTC calendar day, e.g. `2026-12-09`) |
| `model_count` / `app_count` | Number of models / apps |
| `or_cite` | OpenRouter attribution text (verbatim, must be preserved when citing) |
| `or_as_of` | Official OpenRouter channel `as_of` timestamp |
| `methodology.version` / `spec_hash` | Methodology version and fingerprint |

### Key fields of `views.<view>[]` model entries

| Field | Type | Meaning |
|---|---|---|
| `rank` / `index` | number | Rank / ordinal |
| `name` / `zhName` / `slug` | string | Name (EN / ZH) / unique identifier |
| `vendor` / `region` | string | Vendor / region |
| `val` | number | Weekly Adoption Value (USD) |
| `req` / `inreq` | number | Requests / input requests |
| `chg` / `mom` | number | Change vs previous snapshot / momentum |
| `intel` / `coding` / `agentic` | number\|null | Three capability-index subscores (null when uncovered) |
| `score` | number | Composite score (used for lower-bound ranking) |
| `score_err` / `score_rate` / `score_lo` / `score_hi` | number | Absolute error / error rate / lower bound / upper bound |
| `score_src` | string | Error basis: backtest / volatility / median / price change |
| `valshare` | number | Share of total board value |
| `hist` / `histLab` | array | Daily series / labels |
| `hasPrice` / `cap` / `blend` | — | Has list price / 64K cap / blended pricing flag |

### Key fields of `apps.<window>[]` app entries

| Field | Type | Meaning |
|---|---|---|
| `rank` / `title` / `slug` | — | Rank / name / identifier |
| `cats` | array | Categories |
| `val` / `req` | number | Weekly Adoption Value / requests |
| `reqshare` | number | Request share |
| `ascore` | number | App composite score (includes growth, distribution, reputation, monetisation weights) |
| `hist` / `mom` | — | Daily series / momentum |

---

## `or_daily.json`

| Field | Meaning |
|---|---|
| `daily.days` | List of daily data days |
| `daily.rows` | Per-model, per-day token rows |
| `daily.other` / `skipped` | Other / skipped models |
| `daily.cite` | Source attribution text |
| `daily.meta` / `meta` | Official channel metadata (as_of, version, window) |

> Used only to compute error bands — **not** Adoption Value.

---

## `valuation_daily.json`

| Field | Meaning |
|---|---|
| `updated` | Valuation update date |
| `days` | Daily company-valuation series, distinguishing listed market cap / private funding valuation / M&A offer |

---

## `news.json`

| Field | Meaning |
|---|---|
| `generated` | Generation time |
| `src` | Source list |
| `items` | News item array |

---

## Citation convention

Any citation must preserve three elements: **source (AI Ranking / OpenRouter) + data day + CC BY 4.0 notice**. See [DATA_LICENSE.md](DATA_LICENSE.md).
