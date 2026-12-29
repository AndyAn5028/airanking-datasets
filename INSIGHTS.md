# Data insights: what the snapshots say about AI agents

> All numbers below are **derived from the snapshots in this repo** (`data/site_data.json`,
> data day **2026-12-28**, collected 2026-12-29 18:01 +0800), not from general knowledge.
> Reproduce them with `python examples/agent_insights.py`.
> Read the **Boundaries** section before quoting any figure.

Adoption Value here means sampled token calls converted at published **list prices**.
It is an estimate of call-scale in dollars — **not vendor revenue and not the whole market**.
App-level figures cover only the 110 apps in the app board, which are **4.8% of total
Adoption Value and 2.5% of total requests** in this snapshot.

---

## 1. Agents are not one segment of the app board — they are its value center, and the center is tightening

Grouping the 110 apps into agent categories (cli / personal / coding / creative /
enterprise / agent-platform / rpa, assigned by primary category) versus the rest:

| Data day | Agent share of app-board value |
|---|---|
| 2026-12-23 | 83.1% |
| 2026-12-24 | 89.5% |
| 2026-12-25 | 90.9% |
| 2026-12-26 | 93.0% |
| 2026-12-27 | 94.4% |
| 2026-12-28 | 94.4% |

Agent apps rose from **about 83% to 94.4%** of app-board value in six days and held there.

Density is even sharper: **cli-agent has only 9 apps but 55.3% of app-board value and
28.3% of requests**. Top of the board by value: **Hermes Agent** ($0.81M, 19.7M requests), **pi** ($0.65M, 16.3M requests) and **Claude Code** ($0.60M, 11.3M);
over the six days their value moved +15.2%, +9.4%, +11.5%. The value concentration remains in CLI agents.

Unit economics split the agent category wide open ($/request):

Primary category (mutually exclusive, `cats[0]`):

| Category | Apps | Requests | Value | $/req |
|---|---|---|---|---|
| cli-agent | 9 | 57.3M | $2.31M | **0.0404** |
| personal-agent | 18 | 40.5M | $1.03M | 0.0255 |
| coding-agent | 10 | 5.9M | $0.05M | 0.0085 |
| agent-platform | 5 | 1.5M | $0.01M | 0.0078 |
| enterprise-agent | 5 | 1.0M | $0.01M | 0.0071 |
| creative-agent | 8 | 12.0M | $0.03M | 0.0028 |

A CLI coding agent burns about **14x** the dollars per request of a creative agent,
because it rereads whole repositories, carries long context and iterates across turns.
Agent value is concentrating in **coding CLI tools**, not spreading evenly.

Scope note: this is the observable app subset (4.8% of total value), not the whole board.

---

## 2. Agent economics are decided on the input side — and the board systematically overstates that side

The workload shape is visible in the model board:

- **49 of 50** ranked models have a ~1M-token context window; the top request drivers are
  cheap flash tiers (Deepseek V4.1 Flash, GPT 6 Luna, Deepseek V4 Flash).
  Agents pour large context in and get comparatively little output back.
- **Value per request spans ~108x**: Claude Opus 5.5 is $0.283/req versus Deepseek V4.1 Flash
  at $0.00262/req. The request leader Deepseek V4.1 Flash (2.88B calls) is $7.53M,
  while Claude Opus 5.5 takes $13.44M from only 47.5M calls. The vendor inversion is a pattern:
  **cheap models absorb the call volume, expensive models handle the critical steps.**
- The methodology itself flags the trap: input is priced in bands — the first 64K at full
  list price, tokens beyond that at cache-read price (**10% of list input price**).
  A long agent prompt's real marginal cost is therefore tiny, but a naive full-list
  calculation **inflates its ranked value**.

Implication: when reading any agent-related usage figure, do not treat board Adoption Value
as actual spend. The variable that matters is **the share of input tokens falling in the
cache-priced band** — the higher it is, the better the real economics and the more the
board overstates them. This follows directly from the published pricing rule.

---

## 3. The model side has no agentic capability labels — so attribution is only possible backwards, from apps

This insight comes from a **gap in the data**:

- The `agentic`, `coding` and `intel` capability fields are `null` for **all 50 models**.
- The app side, by contrast, carries `cats` category labels for 61 of 110 apps (the rest carry none).

So a question like "which models do agents consume, and what capability drives the choice"
**cannot be answered from the model side at all** — only inferred backwards from apps
(e.g. which models the leading CLI agents draw on). For anyone doing agent selection,
research or investment work, that is a structural blind spot: these snapshots can say
*how many tokens* agents used, but not *which capability earned the choice*.

Two further gaps compound it (from `meta`):

- 353 of 637 candidate models are excluded because no per-token list price is published (3.9% of all tokens); coverage is 96.1%. Many are image/video/audio models billed per
  image or per second — so **agent pipelines with a generation step are under-represented**.
- Only one sampled platform; vendors not on it are absent entirely.

Any reading that treats this dataset as a full picture of the agent market is an overreach.

---

## Boundaries

- Derived from one sampled platform's snapshots; list-price estimate, not vendor revenue.
- App-level numbers cover 110 apps = 4.8% of total value, 2.5% of total requests.
- Capability fields are empty in this snapshot; cross-model agent attribution is inference.
- Figures move with every rebuild. Verify against the current `data/site_data.json`.

Methodology: [METHODOLOGY.md](METHODOLOGY.md) · Field contract: [DATA_DICTIONARY.md](DATA_DICTIONARY.md) · Live API: [API.md](API.md) · [airanking.cc](https://airanking.cc)
