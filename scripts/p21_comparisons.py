"""Validate the joint-study index and build descriptive within-sample comparisons."""
import argparse
import csv
import io
from collections import Counter, defaultdict
from decimal import Decimal
from statistics import median

from build_lives import TOPICS
from build_research_index import DATA, ROOT, indexed, read_csv, require

# The size and sign of a contrast depend on the order. Never pool EVS and WVS.
PAIRS = [
    ("责任认同", "D026_05", "长期照护父母", "D026_03", "生育的社会责任"),
    ("日常信任", "G007_33_B", "亲自认识的人", "G007_34_B", "初次见面的人"),
    ("交往边界", "G007_35_B", "不同宗教", "G007_36_B", "不同国籍"),
    ("生活优先项", "A005", "工作非常重要", "A003", "闲暇非常重要"),
    ("情感联结", "G255", "所在村镇或城市", "G063", "世界整体"),
    ("婚恋评价", "F121", "离婚", "F132", "非固定伴侣性关系"),
    ("工作准则", "C039", "工作是社会义务", "C041", "工作应优先于闲暇"),
    ("家庭与友谊", "A001", "家庭非常重要", "A002", "朋友非常重要"),
    ("家教取舍", "A032", "节俭", "A032", "服从"),
    ("家教取舍", "A032", "独立", "A032", "想象力"),
]


def coverage():
    first, second, combined = [
        indexed(f"{stem}.csv", "market") for stem in ("P20-coverage", "P21-coverage", "P21-combined")
    ]
    require(first.keys() == second.keys() == combined.keys(), "两批地区清单不一致")
    members = Counter()
    for code, row in combined.items():
        a, b = first[code], second[code]
        counts = {t: int(a[t]) + int(b[t]) for t in TOPICS}
        n = sum(v > 0 for v in counts.values())
        require(all(row[k] == a[k] == b[k] for k in ("scope", "region", "market_zh", "all_cards"))
                and row["p20"] == a["p20"] and row["p21"] == b["p21"]
                and all(int(row[k]) == v for k, v in counts.items())
                and n == int(row["themes"]) and sum(counts.values()) == int(row["p20_p21"]),
                f"{code} 合并覆盖有误")
        if row["scope"] == "联合国会员国":
            members[n] += 1
    require(sum(members.values()) == 193, "会员国范围有误")
    print("会员国按主题数分布", dict(sorted(members.items())))


def values():
    questions = indexed("P21-questions.csv", "indicator")
    area_rows = defaultdict(dict)
    answers = defaultdict(list)
    groups = {(r["behavior_id"], r["group"]): Decimal(r["value"]) for r in read_csv("P21-groups.csv")
              if r["indicator"] == "joint-A032"}
    for row in read_csv("P21-lives.csv"):
        key = row["indicator"]
        if not key.startswith("joint-"):
            continue
        q = questions[key]
        require(all(q[k] == row[k] for k in ("theme", "title_zh", "measure", "unit",
                                              "interpretation_limit", "followup_question"))
                and row["source_location"].startswith(q["variables"] + " · ")
                and row["value_relation"] == "=" and row["source_ids"].startswith("S1416,S1417"),
                f"{row['behavior_id']} 题号或口径错误")
        value = Decimal(row["value"])
        if key == "joint-A032":
            require(groups[row["behavior_id"], "责任感"] == value, "家教主指标有误")
        answers[key].append(value)
        area = area_rows[row["market"]]
        require(key not in area, "每地同一题只能入选一次")
        area[key] = row
        expected = f"本题{q['areas']}地的{q['measure']}中位数为{q['median']}{q['unit']}。"
        require(row["reported_result"].endswith(expected), f"{row['behavior_id']} 参照值有误")
    require(answers.keys() == questions.keys(), "问题目录覆盖不全")
    for key, nums in answers.items():
        q = questions[key]
        require(int(q["areas"]) == len(nums) and f"{median(nums):.1f}" == q["median"], f"{key} 中位数有误")
    print(len(area_rows), "地", len(answers), "题", sum(map(len, answers.values())), "条")
    for skip in read_csv("P21-exclusions.csv"):
        area = area_rows[skip["market"]]
        if skip["variable"] == "A124_06":
            uid = area["joint-A124_02"]["behavior_id"]
            require(not any(r["behavior_id"] == uid and r["group"] == "移民或外籍劳工"
                            for r in read_csv("P21-groups.csv")), "排除的多选项已混入")
            continue
        row = area.get("joint-" + skip["variable"])
        if skip["treatment"] == "本题留空":
            require(row is None, f"排除的题目已混入 {skip}")
        else:
            require(row and row["segment"].split()[0] != skip["survey"]
                    and row["date_scope"][:-1] == skip["treatment"][-4:], f"替代样本有误 {skip}")
    return area_rows, groups


def contrasts():
    areas, groups = values()
    output = io.StringIO()
    writer = csv.writer(output, quoting=csv.QUOTE_ALL, lineterminator="\n")
    writer.writerow("market market_zh date_scope sample topic id_a label_a value_a id_b label_b value_b "
                    "unit a_minus_b difference_unit".split())
    for topic, ka, left, kb, right in PAIRS:
        differences = []
        for code, items in sorted(areas.items()):
            a, b = items.get("joint-" + ka), items.get("joint-" + kb)
            if not a or not b or any(a[k] != b[k] for k in ("segment", "date_scope", "unit")):
                continue
            if ka == kb:
                x, y = (groups.get((a["behavior_id"], k)) for k in (left, right))
                if x is None or y is None:
                    continue
            else:
                x, y = Decimal(a["value"]), Decimal(b["value"])
            unit = "百分点" if a["unit"] == "%" else "分"
            writer.writerow([code, a["market_zh"], a["date_scope"], a["segment"], topic,
                             a["behavior_id"], left, x, b["behavior_id"], right, y,
                             a["unit"], x - y, unit])
            differences.append(x - y)
        print(left, "减", right, len(differences), "地，正值", sum(x > 0 for x in differences),
              "相同", differences.count(0), "中位差", median(differences), unit)
    return output.getvalue()


def reading_table(text):
    sections = defaultdict(list)
    for row in csv.DictReader(io.StringIO(text)):
        sections[row["label_a"], row["label_b"]].append(row)
    blocks = ["# 同一地区的两道题怎么读",
              "[地区目录](README.md) · [方法与讨论](../../research-reports/2026-12-16-P21-values.md) · "
              "[下载明细](../../data/P21-comparisons.csv)",
              "每行来自同一地区、调查与年份。差值按左项减右项计算。百分比之差用百分点表示，"
              "量表均分之差用分表示。空缺或不同轮次不配对。结果没有经过显著性检验。英国各行仅为大不列颠。"
              "点击地区名称打开原档，按编号查问法与分母。"]
    blocks.append("\n".join(f"- [{a}与{b}](#对照{i})" for i, (a, b) in enumerate(sections, 1)))
    for i, ((left, right), rows) in enumerate(sections.items(), 1):
        units = rows[0]["unit"]
        changes = [Decimal(r["a_minus_b"]) for r in rows]
        blocks.extend([f"## 对照{i}", f"**{rows[0]['topic']} · {left}与{right}**　共 {len(rows)} 地，"
                       f"差值中位数 {median(changes)} {rows[0]['difference_unit']}。",
                       f"| 地区 | 年份及调查 | {left} | {right} | 差值 | 档案编号 |\n"
                       "|---|---|---:|---:|---:|---|\n" + "\n".join(
                           f"| [{r['market_zh']}]({r['market']}.md) | {r['date_scope']} {r['sample'][:3]} | "
                           f"{r['value_a']}{units} | {r['value_b']}{units} | {r['a_minus_b']} | "
                           + " / ".join(dict.fromkeys([r["id_a"], r["id_b"]])) + " |" for r in rows)])
    return "\n\n".join(blocks) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    coverage()
    text = contrasts()
    for path, content in [(DATA / "P21-comparisons.csv", text),
                          (ROOT / "behaviors/P21/comparisons.md", reading_table(text))]:
        if args.check:
            require(content == path.read_text(encoding="utf-8"), f"{path.name} 需重建")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8", newline="\n")
