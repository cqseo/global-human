"""Build P22 and P23 coverage snapshots. Counts are based on published records only."""
import argparse
import csv
import io
from collections import Counter, defaultdict

from build_lives import REPORTS, TOPICS
from build_research_index import DATA, ROOT, indexed, read_csv, require



def csv_text(header, rows):
    output = io.StringIO()
    writer = csv.writer(output, quoting=csv.QUOTE_ALL, lineterminator="\n")
    writer.writerow(header)
    writer.writerows(rows)
    return output.getvalue()


def build(check, batch_name):
    editions = list(REPORTS)[:list(REPORTS).index(batch_name)+1]
    out = ROOT / "behaviors" / batch_name
    report = REPORTS[batch_name]
    previous_name = editions[-2]

    def save(path, content):
        if check:
            require(path.is_file() and path.read_text(encoding="utf-8") == content, f"{path.name} 未同步")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8", newline="\n")

    areas = indexed("P18-areas.csv", "area")
    sources = indexed("sources.csv", "source_id")
    cards = indexed("behaviors.csv", "behavior_id")
    counts = Counter(row["market"] for row in cards.values())
    by_topic = defaultdict(list)
    batch_totals = Counter()
    seen = set()
    questions = set()
    for edition in editions:
        for row in read_csv(edition + "-lives.csv"):
            uid, code, topic = row["behavior_id"], row["market"], row["theme"]
            key = code, row["indicator"]
            require(key not in questions and uid not in seen, f"{uid} 重复档案或地区题号")
            require(code in areas and topic in TOPICS and uid in cards, f"{uid} 地区、主题或编号错误")
            require(cards[uid]["market"] == code and cards[uid]["domain"] == topic, f"{uid} 总表有误")
            require(all(row[field].strip() for field in ["segment", "date_scope", "reported_result",
                        "source_ids", "source_location", "interpretation_limit"]), f"{uid} 缺证据字段")
            require(set(row["source_ids"].split(",")) <= sources.keys(), f"{uid} 缺来源")
            questions.add(key)
            seen.add(uid)
            by_topic[code, topic].append(uid)
            batch_totals[code, edition] += 1

    header = ["market", "market_zh", "scope", "region", *TOPICS, "themes"]
    previous = indexed(previous_name + "-combined.csv", "market")
    current = Counter((r["market"], r["theme"]) for r in read_csv(batch_name + "-lives.csv"))
    batch, combined, grid = [], [], []
    missing, totals, distribution = {}, Counter(), Counter()
    completed = []
    for code, meta in areas.items():
        name = meta["area_zh"]
        prefix = [code, name, meta["scope"], meta["region"]]
        nums = [len(by_topic[code, topic]) for topic in TOPICS]
        new = [current[code, topic] for topic in TOPICS]
        per_batch = [batch_totals[code, ed] for ed in editions]
        require(counts[code] == int(meta["all_cards"]), f"{code} 总数错误")
        require(all(int(previous[code][t]) + current[code, t] == len(by_topic[code, t])
                    for t in TOPICS), f"{code} 既有覆盖不符")
        absent = [t for t in TOPICS if not by_topic[code, t]]
        covered = len(TOPICS) - len(absent)
        batch.append(prefix + new + [sum(n > 0 for n in new), sum(new), counts[code]])
        combined.append(prefix + nums + [covered, *per_batch, sum(nums), counts[code], "、".join(absent)])
        if meta["scope"] != "联合国会员国":
            continue
        missing[code] = absent
        distribution[covered] += 1
        if not absent and int(previous[code]["themes"]) < len(TOPICS):
            completed.append(code)
        for t in TOPICS:
            ids = by_topic[code, t]
            totals[t] += bool(ids)
            grid.append([code, name, meta["region"], t, "有资料" if ids else "待补", len(ids), ",".join(ids)])
    require(len(missing) == 193 and len(grid) == 193 * len(TOPICS), "会员国清单有误")
    require(sum(totals.values()) == sum(k * n for k, n in distribution.items()), "覆盖统计有误")
    save(DATA / f"{batch_name}-coverage.csv", csv_text(header + [batch_name.lower(), "all_cards"], batch))
    fields = [ed.lower() for ed in editions]
    save(DATA / f"{batch_name}-combined.csv", csv_text(
        header + [*fields, "_".join(fields), "all_cards", "missing"], combined))
    save(DATA / f"{batch_name}-member-topics.csv", csv_text(
        ["market", "market_zh", "region", "theme", "status", "count", "behavior_ids"], grid))

    def links(c):
        return " · ".join(f"[{ed}]({'' if ed == batch_name else '../' + ed + '/'}{c}.md)"
                          for ed in editions if batch_totals[c, ed])

    filled = sum(totals.values())
    n_full = distribution[len(TOPICS)]
    blocks = ["# 193 个会员国的七主题进度",
              f"[研究报告](../../research-reports/2026-12-16-{report}.md) · [本批地区](README.md) · "
              f"[全部对应编号](../../data/{batch_name}-member-topics.csv) · [含其他地区的合计表](../../data/{batch_name}-combined.csv)",
              f"本表统计 P20 至 {batch_name}。{len(grid):,} 个国家与主题组合中，{filled:,} 个有资料"
              f"（{filled / len(grid):.1%}），{len(grid) - filled} 个待补。{n_full} 国七项均有资料，"
              f"{len(missing) - n_full} 国仍有缺项。不同年份、抽样范围和证据类型的差异见原档案。",
              "一个国家的一项主题只算一格。至少一条有年份、对象、结果、解读限制和来源定位的记录才算有资料。"
              "本表只衡量资料覆盖。选定家庭、民族、宗教或其他群体之前，需另外核对调查对象。",
              "| 主题 | 有资料的会员国 | 待补 | 覆盖率 |\n|---|---:|---:|---:|\n" + "\n".join(
                  f"| {t} | {totals[t]} | {193 - totals[t]} | {totals[t]/193:.1%} |" for t in TOPICS),
              f"本批新增七项均有资料的 {len(completed)} 国　" +
              "、".join(f"[{areas[c]['area_zh']}]({c}.md)" for c in completed),
              "## 仍有缺项的国家",
              "按缺少主题从少到多排列。点击批次代码查看当地样本，空缺表示本研究尚未收录。",
              "| 国家 | 已覆盖 | 待补主题 | 已有资料 |\n|---|---:|---|---|\n" + "\n".join(
                  f"| {areas[c]['area_zh']} {c} | {7-len(missing[c])}/7 | {'、'.join(missing[c])} | {links(c)} |"
                  for c in sorted(missing, key=lambda c: (len(missing[c]), c)) if missing[c]),
              "## 七项均有资料的国家",
              "下表列出逐主题档案数。历史资料和局部样本仍需按问题评估时效和适用范围。",
              "| 国家 | " + " | ".join(TOPICS) + " | 已有资料 |\n|---|" + "---:|" * len(TOPICS) + "---|\n"
              + "\n".join(f"| {areas[c]['area_zh']} {c} | " + " | ".join(
                  str(len(by_topic[c, t])) for t in TOPICS) + f" | {links(c)} |"
                  for c in sorted(missing) if not missing[c])]
    if batch_name == "P23":
        prior = {(r["market"], r["theme"]) for r in read_csv("P22-member-topics.csv")
                 if r["status"] == "待补"}
        reviews = []
        for r in read_csv("P23-lives.csv"):
            key = r["market"], r["theme"]
            require(key in prior and by_topic[key] == [r["behavior_id"]], f"{key} 不是原空格或有重复")
            prior.remove(key)
            case = r["evidence_kind"] == "单人访谈"
            require(bool(r["value"]) != case, f"{key} 个案数值错误")
            refs = r["source_ids"].split(",")
            reviews.append([*key, r["market_zh"], "待补", "单人访谈" if case else "有数值",
                            r["behavior_id"], r["evidence_kind"], r["segment"], r["date_scope"],
                            r["reported_result"], r["interpretation_limit"], r["source_ids"],
                            r["source_location"], " ".join(sources[k]["url"] for k in refs),
                            r["collected_on"]])
        require(not prior and len(reviews) == 239 and filled == 1351, "P23 缺项核对失败")
        require({r[5] for r in reviews if r[4] == "单人访谈"} == {"KP-009", "FM-008"},
                "请复核个案与报告中的覆盖统计")
        save(DATA / "P23-review.csv", csv_text(
            ["market", "theme", "market_zh", "p22_status", "evidence_form", "behavior_id",
             "evidence_kind", "sample", "date_scope", "result", "limit", "sources", "locator",
             "urls", "reviewed_on"], reviews))
        blocks[blocks.index("## 仍有缺项的国家"):blocks.index("## 七项均有资料的国家")] = [
            "## 两项仅有单人访谈",
            "[朝鲜 · 心理需求](KP.md#心理需求)及[密克罗尼西亚联邦 · 社交习惯](FM.md#社交习惯)"
            "各有一条个人经历。排除这两条，本轮填入237格，合计1349格。"
            "[逐项查239条的样本、来源、限制和核查日期](../../data/P23-review.csv)。"]
    save(out / "coverage.md", "\n\n".join(blocks) + "\n")
    print(f"{len(seen)} 条，{filled}/{len(grid)} 格，新增七项覆盖 {len(completed)} 国")
    print("按主题数分布", dict(sorted(distribution.items())), totals)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    check = parser.parse_args().check
    for edition in ("P22", "P23"):
        build(check, edition)
