"""Validate the research tables and build a self-contained Chinese search page."""
import argparse
import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUTPUT = DATA / "exports/global-human.html"
TEMPLATE = Path(__file__).with_name("research_index.html")
BATCHES = {
    "P17-A": "P17-A-community-practices.csv",
    "P17-B": "P17-B-community-practices.csv",
    "P17-C": "P17-C-within-market.csv",
    "P17-D": "P17-D-motives.csv",
    "P17-E": "P17-E-digital-help.csv",
    "P18": "P18-lived-experiences.csv",
    "P19": "P19-scenes.csv",
    "P20": "P20-lives.csv",
    "P21": "P21-lives.csv",
    "P22": "P22-lives.csv",
    "P23": "P23-lives.csv",
}


def require(condition, context):
    if not condition:
        raise ValueError(context)


def read_csv(name):
    with (DATA / name).open(encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file, strict=True)
        keys = reader.fieldnames
        require(keys and len(set(keys)) == len(keys), f"{name}: 表头为空或重复")
        for row in reader:
            require(None not in row and None not in row.values(), f"{name}:{reader.line_num} 列数不符")
            yield row


def indexed(name, key):
    result = {}
    for row in read_csv(name):
        code = row[key]
        require(code and code not in result, f"{name}: 编号缺失或重复 {code}")
        result[code] = row
    require(result, f"{name}: 没有数据")
    return result


def read_measures(edition):
    """Keep subgroup denominators, units and qualifiers with their observations."""
    points = defaultdict(list)
    seen = set()
    for row in read_csv("P17-E-measures.csv"):
        code = row["behavior_id"]
        require(code in edition and all(row.values()), f"{code}: 分组缺少档案或字段")
        card = edition[code]
        require(row["source_id"] in card["source_ids"].split(","), f"{code}: 分组来源不符")
        require(all(row[k] == card[k] for k in ("market", "market_zh", "date_scope")),
                f"{code}: 分组地区或时间不符")
        require(row["relation"] in {"报告值", ">", "约"} and row["unit"] in {"%", "百分点"},
                f"{code}: 数值限定或单位无效")
        low = 0 if row["unit"] == "%" else -100
        require(low <= float(row["value"]) <= 100, f"{code}: 数值越界")
        key = (code, row["base"], row["measure"], row["group"])
        require(key not in seen, f"分组重复 {key}")
        seen.add(key)
        points[code].append(row)
    quantitative = {key for key, row in edition.items() if "质性" not in row["evidence_kind"]}
    require(quantitative == points.keys(), "P17-E 量化档案与分组表覆盖不符")
    return points


def build():
    cards = indexed("behaviors.csv", "behavior_id")
    sources = indexed("sources.csv", "source_id")
    urls = set()
    for key, row in sources.items():
        url = row["url"]
        parts = urlsplit(url)
        require(re.fullmatch(r"S\d{3,}", key), f"来源编号无效 {key}")
        require(parts.scheme in {"http", "https"} and parts.hostname and not re.search(r"\s", url),
                f"{key}: 来源网址格式无效")
        require(url not in urls, f"{key}: 来源网址重复")
        urls.add(url)
    for key, card in cards.items():
        refs = card["sources"].split(",")
        require(re.fullmatch(r"[A-Z]{2}-\d{3,}", key) and key[:2] == card["market"],
                f"{key}: 档案编号与地区不符")
        require(set(refs) <= sources.keys() and len(refs) == len(set(refs)),
                f"{key}: 缺失或重复来源 {refs}")

    # P17-C has multiple comparisons per behavior. The search unit is the behavior.
    names = {"SA": "沙特阿拉伯", "PH": "菲律宾", "IT": "意大利",
             "GLOBAL": "全球", "MULTI": "多地", "EU": "欧盟"}
    details, edition = {}, {}
    for batch, filename in BATCHES.items():
        for row in read_csv(filename):
            key = row["behavior_id"]
            require(key in cards and row["market"] == cards[key]["market"], f"{filename}: 地区或档案不符 {key}")
            require(set(row["source_ids"].split(",")) == set(cards[key]["sources"].split(",")),
                    f"{filename}: {key} 与总表引用不符")
            if key in details:
                require(batch == "P17-C" and details[key]["batch"] == batch, f"档案重复 {key}")
                continue
            name = row.get("country_zh") or row["market_zh"]
            names[row["market"]] = name if batch in {"P19", "P20", "P21", "P22", "P23"} else name.split("（")[0]
            details[key] = dict(batch=batch, title=row["title_zh"], theme=row["theme"],
                                question=row.get("follow_up") or row["followup_question"],
                                locator=row.get("locator") or row.get("source_location", ""),
                                tags=row.get("analyst_tags") or row.get("motive_index", ""))
            if batch in {"P20", "P21", "P22", "P23"}:
                require(cards[key]["fact"] == row["reported_result"] + "〔" + row["source_ids"] + "〕"
                        and row["theme"] == cards[key]["domain"], f"{key} {batch} 与总表不符")
                details[key].update(tags=row["evidence_kind"], indicator=row["indicator"],
                                    metric=row["measure"], relation=row["value_relation"],
                                    value=row["value"], unit=row["unit"])
            if batch == "P17-E":
                edition[key] = row
            if batch in {"P17-E", "P18", "P19"}:
                if batch == "P19":
                    require(cards[key]["fact"].startswith(row["reported_result"]), f"{key}: 总表事实不符")
                    details[key]["tags"] = row["verification"]
                text = (ROOT / "behaviors" / key[:2] / f"{key}.md").read_text(encoding="utf-8")
                for field in ("reported_result", "interpretation_limit", "followup_question"):
                    require(row[field] in text, f"{key}: 档案与批次表 {field} 不符")
                for ref in row["source_ids"].split(","):
                    require(sources[ref]["url"] in text, f"{key}: 缺少 {ref} 原文链接")

    points = read_measures(edition)
    for batch in ("P20", "P21", "P22", "P23"):
        for row in read_csv(f"{batch}-groups.csv"):
            key = row["behavior_id"]
            require(details[key]["batch"] == batch and row["base"] == cards[key]["segment"]
                    and row["source_ids"] == cards[key]["sources"], f"{key}: {batch} 分组不符")
            points[key].append(dict(base=row["base"], measure=row["measure"], group=row["group"],
                                    relation="报告值", value=row["value"], unit=row["unit"]))
    # Share field names and recurring text in the offline export. Literal cells are strings.
    tables = {
        "cards": list(cards.values()), "sources": list(sources.values()),
        "details": [dict(v, behavior_id=k) for k, v in details.items()],
        "points": [dict(v, behavior_id=k) for k, group in points.items() for v in group],
    }
    freq = Counter(v for table in tables.values() for row in table for v in row.values())
    pool = {v: i for i, v in enumerate(v for v, n in freq.items() if n > 1 and len(v) > 3)}
    packed = {}
    for name, table in tables.items():
        columns = list(dict.fromkeys(k for row in table for k in row))
        packed[name] = [columns, [[pool.get(r.get(k), r.get(k)) for k in columns] for r in table]]
    members = [r["area"] for r in read_csv("P18-areas.csv") if r["scope"] == "联合国会员国"]
    require(len(set(members)) == len(members) == 193, "会员国代码有误")
    data = dict(names=names, pool=list(pool), tables=packed, members=members)
    # JSON stays inside a non-executable script element, including literal HTML in source titles.
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
    template = TEMPLATE.read_text(encoding="utf-8")
    require(template.count("__RESEARCH_DATA__") == 1, "模板必须包含一个数据占位符")
    print(f"{len(cards)} 条档案，{len({r['market'] for r in cards.values()})} 个市场代码，"
          f"{len(sources)} 份来源，P17-E、P20 至 P23 共 {sum(map(len, points.values()))} 行分组数据")
    return template.replace("__RESEARCH_DATA__", payload)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="只检查数据和导出页是否一致")
    args = parser.parse_args()
    page = build()
    if args.check:
        if not OUTPUT.exists() or OUTPUT.read_text(encoding="utf-8") != page:
            parser.error("检索页未同步，请运行 python3 scripts/build_research_index.py")
    else:
        OUTPUT.parent.mkdir(exist_ok=True)
        OUTPUT.write_text(page, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
