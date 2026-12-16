"""Check P20 through P23 inputs and rebuild the reading files for each area. Python 3.10+."""
import argparse
import re
from collections import Counter, defaultdict

from build_research_index import ROOT, indexed, read_csv, require

TOPICS = "婚恋 生育 家庭观念 金钱观 心理需求 社交习惯 禁忌".split()
REPORTS = {"P20": "P20-life", "P21": "P21-values", "P22": "P22-gaps", "P23": "P23-phase1"}


def number(row, uid):
    unit = row["unit"]
    ceiling = {"宗": 100000000, "人": 1000000000, "人/户": 100, "分": 10, "%": 100, "次": 14, "次/千人": 1000, "岁": 120, "个": 20, "个/女性": 20}
    require(unit in ceiling and (1 if unit == "分" else 0) <= float(row["value"]) <= ceiling[unit], f"{uid} 数值或单位不符")


def read_tables(batch):
    source = indexed("sources.csv", "source_id")
    main = indexed("behaviors.csv", "behavior_id")
    areas = indexed("P18-areas.csv", "area")
    coverage = indexed(f"{batch}-coverage.csv", "market")
    require(coverage.keys() == areas.keys(), "覆盖情况与地区目录不符")
    lives = indexed(f"{batch}-lives.csv", "behavior_id")
    results = defaultdict(list)
    breakdown = defaultdict(list)
    seen = set()
    for uid, row in lives.items():
        code = row["market"]
        key = (code, row["indicator"])
        require(key not in seen and row["theme"] in TOPICS, f"{uid} 重复问题或主题未知")
        seen.add(key)
        require(row["market_zh"] == areas[code]["area_zh"], f"{uid} 地区名不符")
        require(set(row["source_ids"].split(",")) <= source.keys(), f"{uid} 引用不存在")
        fields = {"market": "market", "theme": "domain", "segment": "segment",
                  "date_scope": "time_rule", "interpretation_limit": "counterevidence",
                  "title_zh": "local_name", "source_ids": "sources", "indicator": "candidate_terms",
                  "followup_question": "alternatives_to_check", "source_location": "friction_hypothesis"}
        require(all(row[x] and row[x] == main[uid][y] for x, y in fields.items()), f"{uid} 总表不一致")
        require(main[uid]["fact"] == row["reported_result"] + "〔" + row["source_ids"] + "〕",
                f"{uid} 事实与总表不符")
        if row["value"]:
            number(row, uid)
            require(row["value_relation"] in {"<", "="}, f"{uid} 限定符缺失")
            if row["value_relation"] == "<":
                require("不足" + row["value"] in row["reported_result"], f"{uid} 上界标记丢失")
        elif batch == "P23" and row["evidence_kind"] == "单人访谈":
            require(not row["unit"] and not row["value_relation"] and row["measure"] == "个案",
                    f"{uid} 个案不能转成数值")
        else:
            require(not row["unit"] and not row["value_relation"] and row["measure"] == "见分组表",
                    f"{uid} 缺数没有说明")
        results[code].append(row)

    groups = set()
    for row in read_csv(f"{batch}-groups.csv"):
        uid = row["behavior_id"]
        original = lives[uid]
        key = (uid, row["measure"], row["group"])
        require(key not in groups and all(row.values()), f"{uid} 分组重复或缺值")
        groups.add(key)
        require(all(row[f] == original[f] for f in ("market", "market_zh", "indicator",
                "date_scope", "source_ids", "source_location")) and row["base"] == original["segment"],
                f"{uid} 分组与主体范围不符")
        number(row, uid)
        breakdown[uid].append(row)
    for uid, row in lives.items():
        require(row["value"] or breakdown[uid] or (batch == "P23" and row["evidence_kind"] == "单人访谈"), f"{uid} 空分组")
        if row["indicator"] in {"connected", "lonely"}:
            require({r["group"] for r in breakdown[uid]} == {"男性", "女性"}, f"{uid} 缺性别分组")
            for v in breakdown[uid]:
                require(v["group"] + v["value"] + "%" in row["reported_result"], f"{uid} 分组错行")
    counts = Counter(x["market"] for x in main.values())
    for code, meta in coverage.items():
        topics = Counter(r["theme"] for r in results[code])
        area = areas[code]
        require((meta["market_zh"], meta["scope"], meta["region"]) ==
                (area["area_zh"], area["scope"], area["region"]), f"{code} 地区信息不一致")
        require(all(int(meta[t]) == topics[t] for t in TOPICS) and len(topics) == int(meta["themes"])
                and len(results[code]) == int(meta[batch.lower()]) and counts[code] == int(meta["all_cards"])
                and meta["all_cards"] == area["all_cards"], f"{code} 统计不符")
        if batch == "P20" and meta["scope"] == "联合国会员国":
            require((code, "fertility") in seen, f"{code} 缺生育指标")
    return source, coverage, results, breakdown


def chapter(name, rows, sources, groups, report, batch):
    topics = Counter(r["theme"] for r in rows)
    missing = "、".join(t for t in TOPICS if not topics[t]) or "七个主题均有材料，样本范围见各条"
    out = [f"# {name} · 日常生活研究", f"[地区目录](README.md) · [跨地区研究与方法]({report})",
           f"本批 {len(rows)} 条，覆盖 {len(topics)} 个主题。请先看年份和调查对象，地区代码不等于个人身份。",
           " / ".join(f"[{t} {topics[t]}](#{t})" for t in TOPICS if topics[t])]
    if batch == "P23":
        out.append("这里只列原先空缺的主题。[查看全七项及往期档案](coverage.md#七项均有资料的国家)")
    elif len(topics) < len(TOPICS):
        out.append("本批尚缺" + missing + "。")
    for topic in TOPICS:
        if topic not in topics:
            continue
        out.append("## " + topic)
        for row in rows:
            if row["theme"] != topic:
                continue
            uid = row["behavior_id"]
            out.extend([f"### {uid} · {row['title_zh']}",
                        f"**{row['date_scope']}** · {row['evidence_kind']} · {row['segment']}",
                        row["reported_result"]])
            if groups.get(uid):
                out.append("| 分组 | 指标 | 结果 |\n|---|---|---:|\n" + "\n".join(
                    f"| {v['group']} | {v['measure']} | {v['value']}{v['unit']} |" for v in groups[uid]))
            out.append("**解读边界**　" + row["interpretation_limit"])
            out.append("**值得追问**　" + row["followup_question"])
            links = [f"[{k} · {sources[k]['publisher']}]({sources[k]['url']})"
                     for k in row["source_ids"].split(",")]
            out.append(" · ".join(links + [row["source_location"]]))
    return "\n\n".join(out) + "\n"


def build(batch, check):
    directory = ROOT / "behaviors" / batch
    report = "../../research-reports/2026-12-16-" + REPORTS[batch] + ".md"
    source, cover, results, breakdown = read_tables(batch)

    def save(filename, text):
        path = directory / filename
        if check:
            require(path.exists() and path.read_text(encoding="utf-8") == text, f"{filename} 需重建")
        else:
            directory.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8", newline="\n")

    intro = ["# 七个主题 · 按国家和地区阅读",
             f"[研究发现与方法]({report}) · [覆盖表](../../data/{batch}-coverage.csv) · "
             f"[全部分组](../../data/{batch}-groups.csv) · [全库索引](../README.md)",
             "每列按研究问题计数。空格表示本批未收录，不代表当地没有这种现象。相同问题的不同回答、历次调查和分组不另计。"]
    if batch == "P21":
        intro.append("[十组问题对照](comparisons.md) · [上一批各地资料](../P20/README.md) · [两批合计](../../data/P21-combined.csv) · "
                     "[调查题号与中位数](../../data/P21-questions.csv)")
    if batch == "P23":
        intro.append("[第一阶段总表](coverage.md) · [逐项核查](../../data/P23-review.csv) · "
                     "[本批原始字段](../../data/P23-lives.csv)")
    if batch == "P22":
        intro.append("[查看 193 国逐项进度与缺口](coverage.md) · [全部档案编号](../../data/P22-member-topics.csv)")
    for region in dict.fromkeys(x["region"] for x in cover.values()):
        block = []
        for c, r in cover.items():
            if r["region"] != region or not results[c]:
                continue
            name = r["market_zh"]
            save(c + ".md", chapter(name, results[c], source, breakdown, report, batch))
            block.append(f"| [{name}]({c}.md) | {c} | " + " | ".join(r[t] if r[t] != "0" else ""
                         for t in TOPICS) + f" | {r[batch.lower()]} |")
        if block:
            intro.extend(["## " + (region or "其他范围"), "| 地区 | 代码 | " + " | ".join(TOPICS)
                          + " | 本批 |\n|---|---|" + "---:|" * 8 + "\n" + "\n".join(block)])
    save("README.md", "\n\n".join(intro) + "\n")
    print(f"{sum(map(len, results.values()))} 条，{sum(bool(v) for v in results.values())} 地，"
          f"{sum(map(len, breakdown.values()))} 行分组")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    check = parser.parse_args().check
    for batch in REPORTS:
        build(batch, check)
