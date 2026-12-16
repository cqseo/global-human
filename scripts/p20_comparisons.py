"""Reproduce the within-area comparisons in the P20 research note."""
from statistics import median

from build_research_index import read_csv, require


def main():
    rows = {}
    for row in read_csv("P20-lives.csv"):
        key = row["market"], row["indicator"]
        require(key not in rows, f"重复问题 {key}")
        rows[key] = row
    pairs = [
        ("roles", "parent", "双职工共担偏好与育儿决定影响相近"),
        ("roles", "wallet", "双职工共担偏好与财务决定影响相近"),
        ("distance", "neighbour", "每天联系近处亲友与每天联系邻居"),
        ("affair", "divorce", "婚外情与离婚的负面道德评价"),
    ]
    for x, y, title in pairs:
        diffs = []
        for (area, indicator), a in rows.items():
            if indicator != x or (area, y) not in rows:
                continue
            b = rows[area, y]
            for field in ("segment", "source_ids", "date_scope"):
                require(a[field] == b[field], f"{area} {x} 与 {y} 范围不符")
            require(a["unit"] == b["unit"] == "%" and a["value_relation"] == b["value_relation"] == "=",
                    f"{area} 两项均须是已报告百分比")
            diffs.append(float(a["value"]) - float(b["value"]))
        require(diffs, f"缺少可比数据 {title}")
        high, same = sum(d > 0 for d in diffs), diffs.count(0)
        print(f"{title} · {len(diffs)} 地 · 前者较高 {high} · 相等 {same} · "
              f"较低 {len(diffs) - high - same} · 差值中位数 {median(diffs):g} 个百分点")


if __name__ == "__main__":
    main()
