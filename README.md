# AI Ranking Datasets

> Turning "which AI people actually use" into "how much they spend per week" — and publishing the entire conversion method.
> This is the **read-only data & methodology** open-source repository (Plan A) of [airanking.cc](https://airanking.cc).

[![Data license: CC BY 4.0](https://img.shields.io/badge/Data-CC%20BY%204.0-blue.svg)](DATA_LICENSE.md)
[![Code license: MIT](https://img.shields.io/badge/Code-MIT-green.svg)](LICENSE)
[![Data day](https://img.shields.io/badge/Data%20day-2026--12--28-orange.svg)](data/site_data.json)
[![API](https://img.shields.io/badge/API-v1%20read--only-brightgreen.svg)](API.md)
[![Cite: CITATION.cff](https://img.shields.io/badge/Cite-CITATION.cff-lightgrey.svg)](CITATION.cff)

Most AI leaderboards count tokens, benchmark scores, or human preferences. This one changes the axis: it takes publicly observable call volumes, converts them to US dollars at each provider's published list price, and ranks base models and AI applications by the week. The question shifts from "which is strongest" to "**where the money actually flows**."

**Two ways in**: this repo ships static data snapshots (readable offline), plus the definition and byte-identical snapshots of airanking.cc's live read-only API (`api/v1/`). See [API.md](API.md).

**Data insights**: [INSIGHTS.md](INSIGHTS.md) derives three findings about AI agents directly from these snapshots — value concentrating in CLI coding agents (94% of the app board), input-side pricing as the driver of agent economics, and the capability-label gap that blocks model-level attribution. Every figure is reproducible with `python examples/agent_insights.py`.

---

## What's in this repo

| File | Contents | Notes |
|---|---|---|
| `data/site_data.json` | Main snapshot: model boards (global/US/CN), app boards (day/week/month), Hugging Face Spaces, mobile groups | Core data, ~450 KB |
| `data/or_daily.json` | Daily token series from OpenRouter's official channel | Used for error bands only, not Adoption Value |
| `data/valuation_daily.json` | Daily AI-company valuation series | Public / private / M&A three ways |
| `data/news.json` | Site news index | Optional reference |
| `api/v1/*.json` | Snapshots of 10 read-only API endpoints (models ×3 views, agents ×3 windows, Spaces, Mobile, index, meta) | Byte-identical to the live API |
| `API.md` | Endpoints, response structure, field contract, update commitment, licence & attribution | Read before calling the API |
| `METHODOLOGY.md` | How Adoption Value is computed: 64K cap, error bands, family merging, versioning | Required to reproduce a number |
| `DATA_DICTIONARY.md` | Field-level dictionary | Meaning and type of every field |
| `INSIGHTS.md` | Three data-derived findings on AI agents | Reproducible with `examples/agent_insights.py` |

**Note**: this repo is a **rebuilt snapshot**, not a live endpoint. The data day and collection time are in the `meta` field of `data/site_data.json`. For the latest data, call the live read-only API:

```bash
curl -s https://airanking.cc/api/v1/models.json | jq '.as_of.data_day, .items[0]'
```

No key, no quota — a plain HTTPS GET. Endpoint list and field contract are in [API.md](API.md).

---

## Quick start

No dependencies, no API key — just the Python standard library:

```bash
python examples/quickstart.py      # read the local data/ snapshot
python examples/api_fetch.py       # try the live API, fall back to the api/v1/ snapshot
python examples/agent_insights.py  # reproduce the three agent findings in INSIGHTS.md
```

Example output:

```
Data day: 2026-12-28  |  Collected: 2026-12-29 18:01 +0800
Methodology: 2026.12.18  |  spec: sha256:64c84f86a9549bc6

== Global model board, Top 5 ==
 1. Claude Opus 5.5               $13.4M/week    47.5M req  err +/-33.0%
 2. GPT 6.3 Astra                  $9.2M/week    17.5M req  err +/-12.5%
 3. Deepseek V4.1 Flash            $7.5M/week  2875.2M req  err +/-30.0%
 4. Claude Fable 5.2               $5.4M/week     9.5M req  err +/-40.0%
 5. Gemini 4 Neon                  $5.4M/week    23.5M req  err +/-5.5%
```

Or write your own:

```python
import json
d = json.load(open("data/site_data.json", encoding="utf-8"))
for m in d["views"]["global"][:10]:
    print(m["rank"], m["name"], m["val"], m["req"])
```

Field meanings are in [DATA_DICTIONARY.md](DATA_DICTIONARY.md); methodology details in [METHODOLOGY.md](METHODOLOGY.md).

---

## Where the data comes from

`api/v1/` here is byte-identical to `https://airanking.cc/api/v1/`; `data/` is the site's internal build artifact. Both share the same underlying sources:

| Source | Used for | Licence / attribution |
|---|---|---|
| [OpenRouter](https://openrouter.ai/rankings) rankings / Data API | Model call volumes and daily tokens | **CC BY 4.0**, attribution required (see below) |
| [Artificial Analysis](https://artificialanalysis.ai) | Capability indices (intelligence / coding / agentic) | Third-party benchmark, source noted; the column may be empty in a snapshot |
| Apple App Store / Google Play public charts | App-board signals | Public data |
| [Hugging Face Spaces](https://huggingface.co/spaces) | Open-source project popularity | Public data |
| Site's own estimates | Adoption Value, error bands, composite score | Site methodology, see METHODOLOGY.md |

**OpenRouter attribution (verbatim)**:

> Source: OpenRouter (openrouter.ai/rankings), as of 2026-12-29T10:02:10.255Z.

Attribution updates with each snapshot; the authoritative text is the `meta.or_cite` field of `data/site_data.json`.

---

## Boundaries

- Adoption Value is an **estimate converted at list prices** from sampled call volumes — **not actual vendor revenue**, nor the size of the whole industry.
- Only suitable for **relative cross-sectional comparison**; not investment advice.
- Error bands are backtest estimates, not a precision guarantee; raw daily history is used only to compute error, not Adoption Value.
- `data_day` (source site's calendar day) and `collected_at` (collection moment) are two independent clocks — neither can be derived from the other.

---

## Citing this dataset

Citation metadata lives in [CITATION.cff](CITATION.cff) — GitHub's **Cite this repository** button reads it — and the site's [press & citation kit](https://airanking.cc/press/) has the same formats for the live boards.

**In running text**

> Source: AI Ranking (airanking.cc), dataset snapshot for data day 2026-12-28, licensed under CC BY 4.0.

**BibTeX**

```bibtex
@misc{airanking_datasets_2026,
  title        = {AI Ranking Datasets: weekly AI adoption value for AI models and agents},
  author       = {{AI Ranking}},
  year         = {2026},
  howpublished = {\url{https://github.com/AndyAn5028/airanking-datasets}},
  note         = {Data day 2026-12-28; CC BY 4.0 (code MIT); live boards: https://airanking.cc/}
}
```

**Attribution line (required when reusing the data, verbatim)**

```
Source: OpenRouter (openrouter.ai/rankings), as of 2026-12-29T10:02:10.255Z.
AI Ranking (https://airanking.cc), data day 2026-12-28
```

---

## Licence

- **Code / docs**: [MIT](LICENSE)
- **Data**: [CC BY 4.0](DATA_LICENSE.md) — keep the OpenRouter attribution, data day and source link when reusing.

---

## Contributing

Found a wrong figure, a mislabeled field, or an ambiguous method? Open an issue or send a PR. For data corrections, include the data day and your recomputation.
