"""Build the P18–P19 offline atlas from the published CSVs. Python 3.10+."""
import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path

from build_research_index import DATA, indexed, read_csv, require

OUTPUT = DATA / "exports/P19-atlas.html"
TEMPLATE = Path(__file__).with_name("atlas.html")
# Topic, expected rows for this edition, field labels in source order, reading note.
TABLES = {
    "areas": ("地区目录", 251,
              "代码 地区 名称 范围 M49 ISO3 大区 分区 M49名称 Pew覆盖 其他专题 全库档案 P18档案 来源",
              "248 个联合国统计条目，另列三个资料范围。选中一个地区查看全部相关记录。档案数为零表示本库尚未收录。"),
    "scenes": ("地方生活", 120,
               "档案 代码 地区 主题 当地名称 题目 适用范围 资料时间 核对方式 观察 局限 访谈追问 来源 定位 查阅日",
               "每地选一项记录。只描述来源中的参与者。原文段落与公开索引摘录分别标注，访谈题尚未实地使用。"),
    "giving": ("互助与捐赠", 141,
               "代码 地区 原表地名 帮助陌生人 慈善捐款 组织志愿服务 帮助减捐款（百分点） 捐款减志愿（百分点） 来源",
               "2023 年 Gallup 调查，回顾过去一个月。三题分别作答，可以重叠。差值按原表整数相减，不表示统计显著性。"),
    "context": ("身份与经历", 16,
                "代码 地区 主题 问题 时间 统计人群 观察 局限 来源 定位",
                "不同调查的样本和分母不同。选择跨地区可查非洲邻里态度和欧洲歧视经历。"),
    "lived-experiences": ("生活档案", 37,
                          "档案 代码 地区 主题 领域 当地用语 问题 人群 时间 口径 资料 发现 条件 局限 标签 访谈追问 来源 定位 查阅日",
                          "公开资料中的生活场景。访谈追问由研究者拟定，没有个人访谈，也未验证市场需求。"),
    "religion": ("宗教归属", 201,
                 "代码 地区 原表地名 2010最大类 2010至少10% 2020最大类 2020是否过半 2020至少10% 2020达1%且低于10% 来源",
                 "Pew 2010 与 2020 年估计，含无宗教归属。区间按已舍入的七类占比计算。未列出不代表没有信众。"),
    "supplement": ("11 国补充", 11, "代码 地区 时间 口径 节选 局限 来源",
                   "Pew 表外的会员国。选录不同时期、不同分类的普查或估计，不能并入上表作同期比较。"),
    "nepal-faith": ("尼泊尔宗教", 10, "代码 普查名称 中文或原名 人数 口径 来源",
                    "尼泊尔 2021 年普查。保留当地十类名称。宗教归属与参加活动分开记录。"),
    "china": ("中国民族", 56, "代码 民族 概况页人数 注记 地方背景 来源",
              "各概况页标注的 2020 年人口。汉族另列七普公报值，高山族年份冲突留空。请勿加总。"),
    "communities": ("尼泊尔与危地马拉", 164, "代码 年份 分类 当地名称 人数 口径 来源",
                    "尼泊尔列 142 个种姓或族群。危地马拉列 22 个玛雅语言社群，归属不能代表语言熟练度。"),
    "africa": ("非洲族群认同", 33, "代码 地区 原表地名 两种认同同等重要% 最大回答组 欢迎异族邻居% 不介意% 来源",
               "Afrobarometer 第 9 轮，2021 至 2023 年。族群与国家认同、邻里态度分题，不能由态度推断实际交往。"),
    "color": ("肤色与社会经历", 11, "代码 地区 年份 测量 人群 发现 局限 来源",
              "自评色卡、访员观察与普查分类有不同含义。研究社会经历和机会差异，不能据此推断个人特质。"),
    "definitions": ("性取向与性别", 6, "代码 维度 人群 记录 局限 来源",
                    "分别阅读性取向、性别认同、先天性征、伴侣及家庭资料。保留问卷原有的统计单位。"),
    "partners": ("同性伴侣", 30, "代码 地区 经常或始终避免牵手% 较为或非常公开身份% 来源",
                 "2023 年 FRA 线上自愿调查，15 岁及以上 LGBTIQ 受访者。与同性伴侣牵手和公开身份的两题适用人群可不同。"),
    "identity": ("LGBT+ 自报", 26, "代码 地区 调查市场 年龄 LGBT+合并自报% 样本 来源",
                 "Ipsos 2025 年 26 个市场线上调查，合并了性取向和性别认同等选项。不能当作同性恋比例。英国行仅大不列颠。"),
}


def build():
    tables = {}
    for key in TABLES:
        edition = "P19" if key in {"scenes", "giving", "context"} else "P18"
        tables[key] = list(read_csv(f"{edition}-{key}.csv"))
    areas = {r["area"]: r for r in tables["areas"]}
    sources = indexed("sources.csv", "source_id")
    cards = indexed("behaviors.csv", "behavior_id")
    counts = Counter(r["market"] for r in cards.values())
    require(counts.keys() <= areas.keys(), "存在未入目录的行为地区")
    members = {k for k, row in areas.items() if row["scope"] == "联合国会员国"}
    m49 = [r["m49"] for r in areas.values() if r["m49"]]
    require(len(areas) == 251 and len(members) == 193 and len(m49) == len(set(m49)) == 248,
            "统计目录或会员国数量异常")
    require(all(counts[c] for c in members), "会员国仍缺少行为档案")
    require(len({r["market"] for r in tables["scenes"]}) == 120, "地方档案重复计入同一国家")
    for record in tables["scenes"]:
        code, key = record["market"], record["behavior_id"]
        require(code in members and key in cards and code == cards[key]["market"], f"{key} 地方档案编号错误")
        require(record["source_ids"] == cards[key]["sources"] and record["verification"] in
                {"原文段落", "公开索引摘录"}, f"{key} 来源或核对方式错误")
    covered = {r["area"] for r in tables["religion"]}
    require(members - covered == {r["area"] for r in tables["supplement"]}, "补充表与会员国缺口不符")
    require(len(covered) == 201 and covered - {k for k, r in areas.items() if r["m49"]} == {"XK", "TW", "CHI"},
            "Pew 地区对应有误")
    require(sum(int(r["population"]) for r in tables["nepal-faith"]) == 29164578, "尼泊尔归属人数不符")
    for code, size, total in (("NP", 142, 29016847), ("GT", 22, 6207503)):
        rows = [r for r in tables["communities"] if r["area"] == code]
        require(len(rows) == size and sum(int(r["population"]) for r in rows) == total,
                f"{code} 社群数量或人口不符")
    required = set()
    profiles = defaultdict(list)
    topics = defaultdict(list)
    output = []
    for key, (title, size, labels, note) in TABLES.items():
        rows = tables[key]
        require(len(rows) == size and len(rows[0]) == len(labels.split()), f"{key} 表头或数量错误")
        seen = set()
        for row in rows:
            code = row.get("area") or row["market"]
            require(code in areas or (code == "MULTI" and key in {"definitions", "context"}), f"{key} 地区未知 {code}")
            if code in areas:
                name = row.get("area_zh") or row.get("market_zh") or areas[code]["area_zh"]
                require(name == areas[code]["area_zh"], f"{key} 地区名不符 {code}")
            pk = {"scenes": "behavior_id", "lived-experiences": "behavior_id", "communities": "local_name",
                  "china": "name", "nepal-faith": "local_label", "color": "year",
                  "definitions": "dimension", "context": "question"}.get(key, "area")
            ident = (code, row[pk])
            require(ident not in seen, f"{key} 重复项 {ident}")
            seen.add(ident)
            refs = row["source_ids"].split(",")
            require(len(set(refs)) == len(refs) and set(refs) <= sources.keys(), f"{key} 来源不符 {ident}")
            required.update(refs)
            for col, val in row.items():
                if col.endswith("_pct"):
                    require(0 <= float(val) <= 100, f"{key} 百分比越界 {ident}")
            if key == "giving":
                bands = {"不到四分之一": range(25), "四分之一至不足一半": range(25, 50),
                         "一半至不足四分之三": range(50, 75), "至少四分之三": range(75, 101)}
                h, d, v = (bands[row[k + "_band"]] for k in ("help", "donation", "volunteer"))
                require(any(x + int(row["help_minus_donation_pp"]) in h and
                            x - int(row["donation_minus_volunteer_pp"]) in v for x in d),
                        f"{code} 互助区间与百分点不相容")
            if key == "lived-experiences":
                profiles[code].append(row["behavior_id"])
            elif key not in ("areas", "religion") and key not in topics[code]:
                topics[code].append(key)
        output.append(dict(key=key, title=title, note=note, fields=list(rows[0]),
                           labels=labels.split(), rows=[list(row.values()) for row in rows]))
    for code, r in areas.items():
        require(counts[code] == int(r["all_cards"]) and r["p18_cards"] == ",".join(profiles[code]),
                f"{code} 地区档案清单有误")
        require(set(filter(None, r["other_tables"].split(","))) == set(topics[code]), f"{code} 专题清单有误")
        require((code in covered) == (r["pew_status"] in {"单列", "合计，不能拆分"}), f"{code} 宗教表不符")
    atlas = dict(tables=output, sources={s: sources[s] for s in sorted(required)})
    payload = json.dumps(atlas, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
    template = TEMPLATE.read_text(encoding="utf-8")
    require(template.count("__ATLAS__") == 1, "图册数据占位符错误")
    print(f"{len(tables)} 张表，{sum(map(len, tables.values()))} 行，{len(required)} 份关联资料")
    return template.replace("__ATLAS__", payload)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    page = build()
    if args.check:
        require(OUTPUT.exists() and OUTPUT.read_text(encoding="utf-8") == page, "请重新生成图册")
    else:
        OUTPUT.parent.mkdir(exist_ok=True)
        OUTPUT.write_text(page, encoding="utf-8", newline="\n")
