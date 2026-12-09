#!/usr/bin/env python3
"""示例：调用 airanking.cc 只读 API，网络不通时回退到仓库快照。

运行：
    python examples/api_fetch.py
"""
import json
import os
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SNAPSHOT = os.path.join(HERE, "..", "api", "v1", "models.json")
URL = "https://airanking.cc/api/v1/models.json"


def fetch(url, timeout=15):
    """尝试从线上取；失败返回 None。"""
    try:
        with urllib.request.urlopen(url, timeout=timeout) as r:
            return json.load(r)
    except Exception as e:
        print(f"[线上取数失败] {e}")
        return None


def main():
    d = fetch(URL)
    if d:
        source = "线上 API"
    else:
        with open(SNAPSHOT, encoding="utf-8") as f:
            d = json.load(f)
        source = "仓库快照 api/v1/models.json"

    a = d["as_of"]
    m = d["methodology"]
    print(f"数据来源: {source}")
    print(f"数据日: {a['data_day']}  |  采集: {a.get('collected_at_local')}")
    print(f"口径版本: {m['version']}  |  spec: {m['spec_hash']}")
    print()
    print("== 全球模型榜 Top 5 ==")
    for it in d["items"][:5]:
        val = it.get("usage_value_usd")
        amt = f"${val / 1e4:,.1f}万/周" if isinstance(val, (int, float)) else "—"
        print(f"{it['rank']:>2}. {it['name']:<26} {amt}")
    print()
    print("许可:", d.get("license", {}).get("derivative", {}).get("license", "见 API.md / DATA_LICENSE.md"))
    print("\n注意：以上为挂牌价折算的估计量，非厂商实收，不构成投资建议。")


if __name__ == "__main__":
    main()
