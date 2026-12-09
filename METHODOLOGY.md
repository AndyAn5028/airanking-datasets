# Methodology: how airanking.cc turns "usage" into "money"

> This document defines how the data is computed. Every definition needed to reproduce a figure is here.
> The methodology version and spec hash are in `data/site_data.json` → `meta.methodology` / `meta.spec_hash`. Red line: all dollar figures are **estimates converted at list prices** — not actual vendor revenue, and not the size of the whole industry.

---

## 1. In one sentence

**Weekly Adoption Value = requests × price per million tokens × average tokens per request**, converted to USD at each provider's published list price, ranking base models and AI applications separately by week.

Its point is a change of axis: benchmark scores answer "which is stronger", token counts answer "how big is the scale", and Adoption Value answers "**how much the market pays for these models each week**".

---

## 2. Definition of Adoption Value

The single computation entry point is `eff_val()`. Key details:

- **The portion of a single input above 64K tokens is counted at 10%**, matching an equivalent cached-read discount.
- The parameters `REQ_IN_CAP = 64000` and `CACHE_READ_MULT = 0.10` are written into the methodology metadata and into the spec hash.
- This cap is not tightened, because it corresponds to a real pricing structure.
- Models with `hasPrice = false` do not enter the dollar computation; only their request counts are kept.

---

## 3. Composite score = Adoption Value ± dynamic error band (the core design)

Adoption Value is not a point estimate. Every model carries its own error band `score_lo / score_hi`:

- **Error-rate source**: a rolling weekly-window backtest over **35 data days of daily token history** — use last week's 7-day total to predict this week, take the median relative error of the most recent 14 periods, clipped to **1.5%–40%**.
- When history is short, use a robust daily volatility σ × 0.772; shorter still, scale by the board's median.
- **Price-change fallback**: the backtest assumes "list price unchanged". Once a model's price changes, the error rate falls back to the measured price change, **which may exceed the 40% cap** — a price change is a verifiable quantity, not statistical noise. Flagged with `price_changed`.
- All error fields `score_err / score_rate / score_lo / score_hi` are public, with `score_error_basis` labelled per row (backtest / volatility / median / price change).
- **Ranking uses the lower bound**: composite ranking uses `score_lo` (value − error), a conservative choice.
- **Red line**: daily history is used only to compute error, **never to enter Adoption Value**.

---

## 4. Family merging

Different versions of the same model (names with date stamps) are merged into one family by base name:

- `val / tok / req / tin` are summed; the representative row is the family's largest by value.
- Prevents one model being split across rows and diluting its rank.
- Merging happens after all self-checks, so it does not interfere with validation.

---

## 5. Multi-view, multi-window, three boards

- **Model board**: three views — China / global / US, candidate pool 593, top 50 per view. Preview models are ranked in the main board, not isolated.
- **App board**: three windows — day / week / month, 110 entries each.
- **Agent composite score** = anchor (Adoption Value) 75 + growth 12 + distribution 6 + reputation 5 + monetisation 2, renormalised over only the terms with data — **no median imputation** (reputation and monetisation are dropped when no source exists).
- **Valuation board**: distinguishes listed market cap, private funding valuation, and M&A/tender offer — never mixed.
- **Capability index**: intelligence / coding / agentic weighted 50/30/20; `null` when no benchmark covers the model. Complementary to Adoption Value and often inconsistent with it — which is exactly what makes it worth discussing.

---

## 6. Two time clocks, never derived from each other

- `data_day` (source site's UTC calendar day) and `collected_at` (collection moment) are always given together, as two independent clocks.
- Collected before 08:00 Beijing → data day = Beijing day − 2; after → − 1.
- Deriving one from the other is explicitly rejected, to avoid misreading "data day" as real time.

---

## 7. Reproducible versioning

- Methodology changes are expressed only through `methodology.version` and `spec_hash`.
- `spec_hash` is an automatic fingerprint of the values and field set that determine the methodology.
- Fields are added, never removed; existing field meanings do not change.
- Every rebuild recomputes everything and publishes atomically — no streaming incremental updates; failed runs are never published, and the live site never rolls back to offline or cached data.

---

## 8. Known boundaries

1. Adoption Value is based on sampled public call volumes — not actual vendor revenue, nor the size of the whole industry.
2. Only suitable for relative cross-sectional comparison; not investment advice.
3. Multiplying the estimated value by 52 weeks to infer a company's market cap yields absurd "hundreds of times" figures — the numerator is inherently smaller than real revenue; the two are not the same thing.
4. Self-hosted, on-device local inference, and private deployments are out of scope — this data reflects the portion delivered via API.
