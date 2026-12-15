# Data insights: what the snapshots say about AI agents

> All numbers below are **derived from the snapshots in this repo** (`data/site_data.json`,
> data day **2026-12-13**, collected 2026-12-15 06:01 +0800), not from general knowledge.
> Reproduce them with `python examples/agent_insights.py`.
> Read the **Boundaries** section before quoting any figure.

Adoption Value here means sampled token calls converted at published **list prices**.
It is an estimate of call-scale in dollars — **not vendor revenue and not the whole market**.
App-level figures cover only the 110 apps in the app board, which are **6.8% of total
Adoption Value and 2.6% of total requests** in this snapshot.

---

## 1. Agents are not one segment of the app board — they are its value center, and the center is tightening

Grouping the 110 apps into agent categories (cli / personal / coding / creative /
enterprise / agent-platform / rpa, assigned by primary category) versus the rest:

| Data day | Agent share of app-board value |
|---|---|
| 2026-12-08 | 81.6% |
| 2026-12-09 | 90.0% |
| 2026-12-10 | 89.2% |
| 2026-12-11 | 89.5% |
| 2026-12-12 | 90.2% |
| 2026-12-13 | 91.7% |

Agent apps rose from **about 82% to 91.7%** of app-board value in six days and stayed there.

Density is even sharper: **cli-agent has only 7 apps but 57.9% of app-board value and
33.8% of requests**. The two leaders — Claude Code (26.3M requests, -3.1% over 6 days)
and pi (16.7M, +36.6%) — diverged this week: Claude Code edged down while pi grew
double digits; the value concentration remains in CLI agents.

Unit economics split the agent category wide open ($/request):

Primary category (mutually exclusive, `cats[0]`):

| Category | Apps | Requests | Value | $/req |
|---|---|---|---|---|
| cli-agent | 7 | 69.9M | $4.36M | **0.0624** |
| personal-agent | 18 | 34.2M | $1.43M | 0.0419 |
| coding-agent | 10 | 4.5M | $0.06M | 0.0139 |
| agent-platform | 5 | 1.1M | $0.01M | 0.0127 |
| enterprise-agent | 5 | 0.8M | $0.01M | 0.0116 |
| creative-agent | 8 | 9.1M | $0.04M | 0.0046 |

A CLI coding agent burns about **14x** the dollars per request of a creative agent,
because it rereads whole repositories, carries long context and iterates across turns.
Agent value is concentrating in **coding CLI tools**, not spreading evenly.

Scope note: this is the observable app subset (6.8% of total value), not the whole board.

---

## 2. Agent economics are decided on the input side — and the board systematically overstates that side

The workload shape is visible in the model board:

- **49 of 50** ranked models have a ~1M-token context window; the top request drivers are
  cheap flash tiers (DeepSeek V4.1 Flash, GPT 6 Luna, Deepseek V4 Flash).
  Agents pour large context in and get comparatively little output back.
- **Value per request spans ~104x**: Claude Opus 5.5 is $0.295/req versus DeepSeek V4.1
  Flash at $0.00282/req. The request leader DeepSeek Flash (1.914B calls) is $5.39M,
  while Opus 5.5 takes $27.8M from only 94.4M calls. The vendor inversion is a pattern:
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
- The app side, by contrast, has full `cats` classification across 110 apps.

So a question like "which models do agents consume, and what capability drives the choice"
**cannot be answered from the model side at all** — only inferred backwards from apps
(e.g. which models Claude Code / pi / Codex draw on). For anyone doing agent selection,
research or investment work, that is a structural blind spot: these snapshots can say
*how many tokens* agents used, but not *which capability earned the choice*.

Two further gaps compound it (from `meta`):

- 313 of 600 candidate models are excluded because no per-token list price is published
  (4.3% of all tokens); coverage is 95.7%. Many are image/video/audio models billed per
  image or per second — so **agent pipelines with a generation step are under-represented**.
- Only one sampled platform; vendors not on it are absent entirely.

Any reading that treats this dataset as a full picture of the agent market is an overreach.

---

## Boundaries

- Derived from one sampled platform's snapshots; list-price estimate, not vendor revenue.
- App-level numbers cover 110 apps = 6.8% of total value, 2.6% of total requests.
- Capability fields are empty in this snapshot; cross-model agent attribution is inference.
- Figures move with every rebuild. Verify against the current `data/site_data.json`.

Methodology: [METHODOLOGY.md](METHODOLOGY.md) · Field contract: [DATA_DICTIONARY.md](DATA_DICTIONARY.md) · Live API: [API.md](API.md) · [airanking.cc](https://airanking.cc)
