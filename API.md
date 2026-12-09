# 只读数据 API v1

> airanking.cc 提供一套**无需密钥、无需配额、无 SLA 承诺**的只读 JSON 接口，输出与榜单页面同源的数据。
> 用途限于**核验、分析与可视化**本站派生结果——它不是上游 OpenRouter 官方 Data API，也不得被包装成竞争性的免费 API 再供。
> 线上入口：https://airanking.cc/api/ ｜本仓库 `api/v1/` 存放同一套端点的**快照副本**（数据日 2026-12-07）。

---

## 端点一览

| 路径 | 说明 | 本仓库快照 |
|---|---|---|
| `/api/v1/index.json` | 接口目录（服务索引） | `api/v1/index.json` |
| `/api/v1/meta.json` | 口径版本 · 更新承诺 · 许可 · **字段契约（机器可读，权威）** | `api/v1/meta.json` |
| `/api/v1/models.json` | 基础模型榜（全球视图，默认） | `api/v1/models.json` |
| `/api/v1/models-us.json` | 基础模型榜（美国视图） | `api/v1/models-us.json` |
| `/api/v1/models-cn.json` | 基础模型榜（中国大陆视图） | `api/v1/models-cn.json` |
| `/api/v1/agents.json` | AI Agents 榜（week 窗口，默认） | `api/v1/agents.json` |
| `/api/v1/agents-day.json` | AI Agents 榜（day 窗口） | `api/v1/agents-day.json` |
| `/api/v1/agents-month.json` | AI Agents 榜（month 窗口） | `api/v1/agents-month.json` |
| `/api/v1/spaces.json` | 开源空间榜（按累计 Likes） | `api/v1/spaces.json` |
| `/api/v1/mobile.json` | 移动端热度榜（两组并列） | `api/v1/mobile.json` |

所有端点都是普通 HTTPS GET，返回紧凑 JSON（`index.json` 与 `meta.json` 为缩进格式，便于人读）。

---

## 快速调用

```bash
# 取全球模型榜，看数据日、口径和榜首
curl -s https://airanking.cc/api/v1/models.json \
  | jq '.as_of, .methodology, (.items[0] | {rank, name, usage_value_usd})'

# 看下次重建时间
curl -s https://airanking.cc/api/v1/meta.json | jq '.update.next_expected_rebuild'
```

不用 jq 也行，Python 标准库即可：

```python
import json, urllib.request
d = json.load(urllib.request.urlopen("https://airanking.cc/api/v1/models.json"))
print(d["as_of"]["data_day"], d["items"][0]["name"], d["items"][0]["usage_value_usd"])
```

本仓库的 `examples/api_fetch.py` 是一个完整示例：优先读线上 API，网络不通时回退到 `api/v1/` 快照，并对比两者的数据日。

---

## 响应结构（通用）

每个数据端点都自带元信息，调用方不必另拉文档就能判断读的是哪一版口径：

| 字段 | 含义 |
|---|---|
| `api` | 接口名、版本、文档地址、endpoint 名、`generated_at` |
| `methodology` | `version`（语义版本）+ `spec_hash`（口径指纹）+ `doc` |
| `as_of` | `data_day`（源站 UTC 自然日）、`collected_at`（采集时刻）、`generated_at`（本次生成）、`history_days`、`snapshot_days` |
| `items` | 榜单数组，字段契约见 `meta.json` 的 `fields` |

**双时间戳**：`data_day` 与 `collected_at` 是两个独立刻度，不可互推。北京 08:00 前采集 → 数据日 = 北京日 − 2；之后 → − 1。调用方应比较 `data_day` 判断是否换日，而不是轮询文件变化。

**版本机制**：`methodology.version` 与 `spec_hash` 是两个独立标记。若 spec hash 变了而语义版本没变，应视为口径已变更；需要确定性解析的调用方可以直接盯 `spec_hash`。

---

## 字段契约

权威机器可读副本在 `/api/v1/meta.json` 的 `fields` 下——本仓库 `api/v1/meta.json` 中即有完整副本。主要字段：

- **模型榜**：`rank`、`name`、`slug`、`usage_value_usd`（周运用值）、`requests`、`input_tokens_per_request`、`usage_value_share_pct`、`score` / `score_lo` / `score_hi`（综合分及误差带）、`price_changed`、`has_price`、`price_per_mtok_usd`、`intel` / `coding` / `agentic`（能力指数权重）、`history` 走势。
- **Agents 榜**：`rank`、`title`、`slug`、`categories`、`homepage`、`usage_value_usd`、`requests`、`request_share_pct`、`momentum`、`score`、`data_source`（`openrouter_measured` / `openrouter_data_api` / `cn_estimated`）、`history`。
- **Spaces 榜**：`rank`、`id`、`name`、`author`、`likes`、`trend_score`、`sdk`、`modified`、`created`、`tags`、`index`。

**刻意不暴露**：源站环比 `change`、模型中文别名（`zh`/`zhName`）、逐模型能力分（`intel`/`coding`/`agentic` 的具体值，只公布权重）、第三方新闻标题（版权不在本站可授权范围）。

---

## 更新承诺

- 每天 2 次全量重建（北京 06:00 / 18:00），每次刷新 `generated_at`。
- 任一时刻返回的都是最近一次成功构建的产物；单场失败不写入线上，线上不回退到离线或缓存数据。
- 历史序列不做插值、不做平滑，只由真实数据日构成。
- 字段只增不删、已有字段含义不变。向后兼容的改动保留 `v1` 路径；破坏性改动走 `/api/v2/`，`v1` 继续可用。
- 端点是从边缘节点吐出的静态文件，每次重建随站点原子替换。

**明确不承诺**：数据日实时性、全行业覆盖、绝对精度、SLA/uptime、任意历史日期的完整榜单归档（只提供最近若干数据日的走势序列）。

---

## 许可与署名

上游 OpenRouter 榜单为 CC BY 4.0，本 API 的衍生结果同为 CC BY 4.0。署名是必尽义务，逐字保留：

```
Source: OpenRouter (openrouter.ai/rankings), as of 2026-12-08T21:16:23.081Z.
AI Ranking (https://airanking.cc), data day 2026-12-07
```

若转发的是**数据本体**（而非引用其中某个数值），按上游文档要求另加一句：

```
Licensed under CC BY 4.0.
```

**不得**将本接口返回的衍生数据、或上游原始数据原样转发为竞争性免费 API；需要上游原始逐日 Token 数据请直接调用 OpenRouter 官方 Data API。

---

## 限制

本仓库 `api/v1/` 是**某一数据日（2026-12-07）的快照副本**，不是实时接口。要拿最新数据请调线上端点。快照与线上同源，校验方式：对比 `as_of.data_day` 与 `methodology.spec_hash`。
