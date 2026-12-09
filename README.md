# AI Ranking Datasets

> 把「大家在用哪些 AI」换算成「每周花了多少钱」，并公开整个换算过程。
> 这是 [airanking.cc](https://airanking.cc) 的**只读数据与方法论**开源仓库（A 方案）。

[![Data license: CC BY 4.0](https://img.shields.io/badge/Data-CC%20BY%204.0-blue.svg)](DATA_LICENSE.md)
[![Code license: MIT](https://img.shields.io/badge/Code-MIT-green.svg)](LICENSE)

多数 AI 榜单数的是 token、评测分数或人类偏好。这里换了一个坐标轴：把公开可查的调用量，按各家公布的挂牌单价折成美元，按周给基础模型和 AI 应用分别排名。回答的问题从「谁更强」变成「**钱实际流向了哪里**」。

**两种取数方式**：本仓库提供静态数据快照（离线可读），同时收录 airanking.cc 的实时只读 API 端点说明与同源代码快照（`api/v1/`）。详见 [API.md](API.md)。

---

## 这个仓库有什么

| 文件 | 内容 | 说明 |
|---|---|---|
| `data/site_data.json` | 主快照：模型榜（全球/美国/中国三视图）、应用榜（日/周/月）、Hugging Face Spaces、移动端分组 | 核心数据，约 450 KB |
| `data/or_daily.json` | OpenRouter 官方通道的逐日 token 序列 | 用于计算误差带，不进运用值 |
| `data/valuation_daily.json` | AI 公司估值按日序列 | 上市/未上市/并购三口径 |
| `data/news.json` | 站点资讯索引 | 可选参考 |
| `api/v1/*.json` | 10 个只读 API 端点的同源快照（模型榜三视图、Agents 榜三窗口、Spaces、Mobile、index、meta） | 与线上 API 同源 |
| `API.md` | API 端点、响应结构、字段契约、更新承诺、许可署名 | 调用 API 必读 |
| `METHODOLOGY.md` | 口径说明：运用值定义、64K 封顶、误差带、家族合并、版本机制 | 复现必备 |
| `DATA_DICTIONARY.md` | 字段级数据字典 | 每个字段的含义与类型 |

**注意**：本仓库是**每日重建的快照**，不是实时接口。数据日与采集时刻见 `data/site_data.json` 的 `meta` 字段。要拿最新数据，调线上只读 API：

```bash
curl -s https://airanking.cc/api/v1/models.json | jq '.as_of.data_day, .items[0]'
```

无需密钥、无配额，普通 HTTPS GET。端点清单与字段契约见 [API.md](API.md)。

---

## 快速开始

不需要装任何依赖，也不需要 API key，直接用标准库读 JSON：

```bash
python examples/quickstart.py      # 读本地 data/ 快照
python examples/api_fetch.py       # 优先调线上 API，失败自动回退 api/v1/ 快照
```

输出示例：

```
数据日: 2026-12-07  |  采集: 2026-12-09 05:16 +0800
口径版本: 2026.11.23  |  spec: sha256:...

== 全球模型榜 Top 5（按综合分下界排序）==
 1. Claude Opus 5.5        $1710.6万/周   5893万次
 2. ...

== 周应用榜 Top 5 ==
 1. ...
```

也可以自己动手：

```python
import json
d = json.load(open("data/site_data.json", encoding="utf-8"))
for m in d["views"]["global"][:10]:
    print(m["rank"], m["name"], m["val"], m["req"])
```

字段含义见 [DATA_DICTIONARY.md](DATA_DICTIONARY.md)，口径细节见 [METHODOLOGY.md](METHODOLOGY.md)。

---

## 数据从哪来

本仓库的 `api/v1/` 与线上 `https://airanking.cc/api/v1/` 同源；`data/` 是站点内部构建产物。两者的底层来源一致：

| 来源 | 用途 | 许可 / 署名 |
|---|---|---|
| [OpenRouter](https://openrouter.ai/rankings) rankings / Data API | 模型调用量与逐日 token | **CC BY 4.0**，须保留署名（见下方） |
| [Artificial Analysis](https://artificialanalysis.ai) | 能力指数（智能/编码/智能体） | 第三方基准，标注来源；本快照该列可能为空 |
| Apple App Store / Google Play 公开榜 | 应用榜部分信号 | 公开数据 |
| [Hugging Face Spaces](https://huggingface.co/spaces) | 开源项目人气 | 公开数据 |
| 本站自建估算 | 运用值、误差带、综合分 | 本站口径，见 METHODOLOGY.md |

**OpenRouter 署名（原文）**：

> Source: OpenRouter (openrouter.ai/rankings), as of 2026-12-08T21:16:23.081Z.

署名随快照更新，以 `data/site_data.json` 中 `meta.or_cite` 字段为准。

---

## 边界声明

- 运用值是**按挂牌价折算的估计量**，基于公开调用量抽样，**不是厂商实收**，也不代表全行业规模。
- 只适合**横向相对比较**，不构成投资建议。
- 误差带是回测估计，不是精度保证；逐日历史只用于算误差，不进运用值。
- `data_day`（源站自然日）与 `collected_at`（采集时刻）是两个独立刻度，不可互相推导。

---

## 许可

- **代码 / 文档**：[MIT](LICENSE)
- **数据**：[CC BY 4.0](DATA_LICENSE.md) —— 使用时请保留 OpenRouter 署名、数据日与来源链接。

---

## 如何贡献

发现数字算错、字段含义写反、口径有歧义，欢迎开 issue 或提 PR。数据纠错请注明数据日与复算过程。
