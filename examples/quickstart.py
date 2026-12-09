#!/usr/bin/env python3
"""最小示例：不需要任何依赖，只读 site_data.json。

运行：
    python examples/quickstart.py
"""
import json
import os

# 兼容从仓库根目录或 examples/ 目录运行
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data", "site_data.json")


def wan(x):
    """把美元数转成「万美元」字符串。"""
    return f"${x / 1e4:,.1f}万" if isinstance(x, (int, float)) else "—"


def main():
    with open(DATA, encoding="utf-8") as f:
        d = json.load(f)

    meta = d["meta"]
    print(f"数据日: {meta.get('anchor_date')}  |  采集: {meta.get('updated')}")
    if meta.get("or_cite"):
        print(f"署名: {meta['or_cite']}")
    print()

    print("== 全球模型榜 Top 10（按综合分下界排序）==")
    for m in d["views"]["global"][:10]:
        print(f"{m['rank']:>2}. {m['name']:<26} {wan(m['val']):>12}/周  "
              f"{m['req'] / 1e8:>5.2f}亿次  误差±{m.get('score_rate', 0) * 100:.1f}%")
    print()

    print("== 周应用榜 Top 10 ==")
    for a in d["apps"]["week"][:10]:
        print(f"{a['rank']:>2}. {a['title']:<26} {wan(a['val']):>12}/周  "
              f"{a['req'] / 1e8:>5.2f}亿次")
    print()

    s = d["strip"]
    print(f"全榜合计: {wan(s['total_val'])}/周, 总请求 {s['total_req'] / 1e8:.1f} 亿次, "
          f"中国份额 {s['cn_share']}%")
    print("\n注意：以上为挂牌价折算的估计量，非厂商实收，不构成投资建议。")


if __name__ == "__main__":
    main()
