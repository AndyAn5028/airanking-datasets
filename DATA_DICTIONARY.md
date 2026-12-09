# 数据字典

> 字段只增不删、含义不变。本文档基于口径版本 2026.11.23 的快照结构。

---

## `site_data.json` 顶层

| 字段 | 类型 | 含义 |
|---|---|---|
| `meta` | object | 元信息（数据日、采集时刻、口径版本、spec hash、来源署名）— 见下表 |
| `strip` | object | 全站汇总：总运用值、总请求、均价、模型数、涨跌家数、中国份额等 |
| `views` | object | 模型榜，键为 `global` / `us` / `cn`，值为模型数组（各 50 条） |
| `views_prev` | object | 上一快照的同结构数据（用于环比），可能为空 |
| `apps` | object | 应用榜，键为 `day` / `week` / `month`，值为应用数组（各 110 条） |
| `spaces` | object | Hugging Face Spaces，含 `likes` / `trending` / `fetched` |
| `mobile` | object | 移动端应用分组 |
| `idx` | object | 索引数据，键为 `global` / `us` / `cn` |

### `meta` 关键字段

| 字段 | 含义 |
|---|---|
| `updated` | 采集时刻，带时区（如 `2026-12-09 05:16 +0800`） |
| `anchor_date` | 数据日（源站 UTC 自然日，如 `2026-12-07`） |
| `model_count` / `app_count` | 模型 / 应用数量 |
| `or_cite` | OpenRouter 署名原文（引用时须保留） |
| `or_as_of` | OpenRouter 官方通道的 `as_of` 时间戳 |
| `methodology.version` / `spec_hash` | 口径版本与指纹 |

### `views.<视图>[]` 模型条目关键字段

| 字段 | 类型 | 含义 |
|---|---|---|
| `rank` / `index` | number | 排名 / 序号 |
| `name` / `zhName` / `slug` | string | 名称（英/中）/ 唯一标识 |
| `vendor` / `region` | string | 厂商 / 地区 |
| `val` | number | 周运用值（美元） |
| `req` / `inreq` | number | 请求数 / 输入请求数 |
| `chg` / `mom` | number | 环比 / 同比 |
| `intel` / `coding` / `agentic` | number\|null | 能力指数三子分（无覆盖为 null） |
| `score` | number | 综合分（下界排序用） |
| `score_err` / `score_rate` / `score_lo` / `score_hi` | number | 误差绝对值 / 误差率 / 下界 / 上界 |
| `score_src` | string | 误差来源：回测 / 波动 / 中位数 / 调价 |
| `valshare` | number | 占全榜金额份额 |
| `hist` / `histLab` | array | 逐日序列 / 标签 |
| `hasPrice` / `cap` / `blend` | — | 是否有挂牌价 / 64K 封顶 / 混合计价标记 |

### `apps.<窗口>[]` 应用条目关键字段

| 字段 | 类型 | 含义 |
|---|---|---|
| `rank` / `title` / `slug` | — | 排名 / 名称 / 标识 |
| `cats` | array | 分类 |
| `val` / `req` | number | 周运用值 / 请求数 |
| `reqshare` | number | 请求份额 |
| `ascore` | number | 应用综合分（含增长、分发、口碑、变现加权） |
| `hist` / `mom` | — | 逐日序列 / 环比 |

---

## `or_daily.json`

| 字段 | 含义 |
|---|---|
| `daily.days` | 逐日数据日列表 |
| `daily.rows` | 逐模型逐日 token 行 |
| `daily.other` / `skipped` | 其他 / 跳过的模型 |
| `daily.cite` | 来源署名原文 |
| `daily.meta` / `meta` | 官方通道元信息（as_of、version、窗口） |

> 用途：仅用于计算误差带，**不进运用值**。

---

## `valuation_daily.json`

| 字段 | 含义 |
|---|---|
| `updated` | 数据更新日期 |
| `days` | 公司估值按日序列，区分上市市值 / 未上市融资估值 / 并购要约三口径 |

---

## `news.json`

| 字段 | 含义 |
|---|---|
| `generated` | 生成时刻 |
| `src` | 来源列表 |
| `items` | 资讯条目数组 |

---

## 引用约定

任何引用请保留三要素：**来源（AI Ranking / OpenRouter）+ 数据日 + CC BY 4.0 许可说明**。详见 [DATA_LICENSE.md](DATA_LICENSE.md)。
