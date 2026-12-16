# 结构化研究数据

[2026-12-17 P24 · 阶段验收报告](../research-reports/2026-12-17-P24-audit.md) · [4,159 条验收记录](../data/P24-reviewed.csv) · [地区分布](../data/P24-areas.csv)

本轮复核已有档案，未新增档案或来源。可用 behavior_id 回查总表，以 source_ids 关联来源。

## [全库离线检索页](https://github.com/cqseo/global-human/raw/refs/heads/main/data/exports/global-human.html)

将 HTML 下载到本地，用现代浏览器打开。搜索与导出在本机完成，点击外部原文时才需联网。

- 「行为档案」以 behaviors.csv 的 behavior_id 为单位。可组合搜索，例如“巴西 Gov.br”。点开记录可查样本、解读边界、来源和已有的访谈题。P17-C 多个对照仍只算一条档案。
- 「资料来源」包含 sources.csv 的全部登记。来源地区取自该表，跨国出版物可能标为 MULTI。在行为页筛选地区可查到该地引用的跨国材料。引用数只统计 behaviors.csv 的 sources 字段，未直接关联的来源可能用于专题矩阵等其他研究。
- CSV 导出包含当前筛选的全部结果。编号、统计人群和原文定位请与批次表合用。更新 CSV 后，在仓库根目录运行 `python3 scripts/build_research_index.py`，使用 `--check` 校验数据和已提交的离线页。仅依赖 Python 3.10+ 标准库。

使用 `python3 scripts/build_atlas.py` 从 P18 和 P19 表重建最新图册，追加 `--check` 校验。更新行为总表后也要同步地区档案数。

## P23 · 第一阶段验收（2026-12-16）

[研究报告](../research-reports/2026-12-16-P23-phase1.md) · [193 国总表](../behaviors/P23/coverage.md) · [本批目录](../behaviors/P23/README.md)

| 文件 | 内容 |
|---|---|
| [P23-review.csv](P23-review.csv) | 上版 239 个空格的逐项核查。evidence_form 区分有数值和单人访谈，evidence_kind 细分证据类型。urls 按来源顺序保存网址。 |
| [P23-member-topics.csv](P23-member-topics.csv) | 193 国 × 7 个主题。按 market 和 theme 与 P22 同名表核对，behavior_ids 列出档案。 |
| [P23-lives.csv](P23-lives.csv) | 59 国各补 2 至 5 条。值须配合单位、原题、对象、日期和范围阅读。个案的数值、单位和比较符均留空。 |
| [P23-groups.csv](P23-groups.csv) | 115 行分组，按 behavior_id 关联，分组可能重叠。 |
| [P23-coverage.csv](P23-coverage.csv) · [P23-combined.csv](P23-combined.csv) | 分别列出本批及 P20 至 P23 的逐地区统计，all_cards 为全库数。 |

在仓库根目录执行以下命令。去掉 --check 可以重建输出。先维护各批基础表、总表、来源和地区总数，再更新派生表与页面。

```sh
for name in build_coverage build_lives p20_comparisons p21_comparisons build_research_index build_atlas
do
  python3 "scripts/$name.py" --check || exit 1
done
```

可选浏览器测试使用 Python Playwright 和 Chromium。安装后运行 `python3 scripts/check_p23_offline.py`，也可以用 CHROMIUM_PATH 指定浏览器。测试在断网模式下检查两个视口的筛选、个案、来源定位和 CSV 导出。

## 历史快照 P22 · 七主题覆盖清单（2026-12-16）

[阅读报告](../research-reports/2026-12-16-P22-gaps.md) · [逐国查缺口](../behaviors/P22/coverage.md) · [本批地区](../behaviors/P22/README.md)

| 文件 | 统计单位与用途 |
|---|---|
| [P22-member-topics.csv](P22-member-topics.csv) | 193 国 × 7 主题，一行一格。筛选 status 为待补可得到 239 项。behavior_ids 用逗号分隔，按编号与总表关联 |
| [P22-combined.csv](P22-combined.csv) | 全部统计地区。七列为 P20 至 P22 的主题档案数。themes 为非零主题数，missing 为尚无档案的主题，all_cards 为全库数量 |
| [P22-coverage.csv](P22-coverage.csv) | 只统计 P22 这一批。历史批次统计表保留原批题数，all_cards 随全库更新 |
| [P22-lives.csv](P22-lives.csv) | 24 个会员国的 39 条研究，沿用 P20 字段 |
| [P22-groups.csv](P22-groups.csv) | 132 行分组，使用 behavior_id、measure 和 group 定位。多个分组可重叠，不得直接相加 |

原版「查看缺口」在当前离线页中已改为「查看本次补录」。点国家会清除原来的查询条件，并展示该国历批生活研究。覆盖只反映有无资料，不衡量全部族群的调查深度。资料核查和第一版验收建议见研究报告。

## P21 · 价值观调查与地方研究（2026-12-16）

[研究报告](../research-reports/2026-12-16-P21-values.md) · [地区目录](../behaviors/P21/README.md) · [十组问题对照](../behaviors/P21/comparisons.md)

| 文件 | 用法 |
|---|---|
| [P21-lives.csv](P21-lives.csv) | 每行是一个地区的一个调查或统计问题，共 6,983 条。沿用 P20 字段。分表示十级量表，均分的基数见结果文字 |
| [P21-groups.csv](P21-groups.csv) | 4,348 行分组或多选项。按 behavior_id 关联，需同时保留 measure 和 group |
| [P21-questions.csv](P21-questions.csv) | 78 个联合调查指标，记录题号、口径、样本覆盖地数与地区中位数。其他来源的 16 种指标直接看逐题表 |
| [P21-comparisons.csv](P21-comparisons.csv) | 同地同年同调查的 892 行比较。两个编号相同表示同一多选题。a_minus_b 等于左值减右值 |
| [P21-exclusions.csv](P21-exclusions.csv) | 19 项未采纳的表格提取结果及处理方式，不当作零值 |
| [P21-coverage.csv](P21-coverage.csv) | P21 单批每地题量，最后一列 all_cards 为当前全库数量 |
| [P21-combined.csv](P21-combined.csv) | P20 和 P21 合计主题覆盖。按 scope 选联合国会员国。零表示缺资料，themes 是已有资料的主题数 |

离线检索页的「七主题合计」合并 P20 至 P23，批次下拉仍可单选。地区对照把同一问题放在一起。分组内容可以按文字搜索，导出行为 CSV 时 groups_json 保留分组数组。JSON 内的数字引用由页面自动还原，原始数据以仓库 CSV 为准。

### 重建与检查

在仓库根目录使用 Python 3.10 或更高版本。以下命令仅校验，移除 --check 可重建对应的阅读页、比较表和离线页。源数据来自已整理的 CSV，脚本不会下载或重新识别原始报告。

    python3 scripts/build_coverage.py --check
    python3 scripts/build_lives.py --check
    python3 scripts/p21_comparisons.py --check
    python3 scripts/build_research_index.py --check
    python3 scripts/build_atlas.py --check

联合库中同地同题取一份合格样本，优先年份较新者，同年优先 WVS。题中各项比例可受舍入和未回答影响。量表均分与百分比用不同分母。详细方法与排除规则见报告。

## P20 · 七个生活主题（2026-12-16）

[逐地阅读](../behaviors/P20/README.md) · [研究报告与方法](../research-reports/2026-12-16-P20-life.md) · [问题明细](P20-lives.csv) · [分组数据](P20-groups.csv) · [覆盖情况](P20-coverage.csv)

本批 3,646 条，按地区和研究问题去重，同题多轮调查共用一行。离线检索页可选主题，再选问题、地区和第二个对照地区。对照结果按问题排列，选项数量和分母可能不同。按钮“本批全部”只显示 P20，重置可返回全库。

| 字段 | 读法 |
|---|---|
| behavior_id | 全库唯一编号，分组表可多行对应同一档案 |
| market 与 indicator | P20 内的联合键。地区用于查找，具体抽样范围看 segment |
| measure、value、unit、value_relation | 一个核对指标，等号为报告值，小于号保留上界。多轮题取末轮。只有分组结果时数值留空 |
| evidence_kind、date_scope | 自报经历、态度、估计或预测，时间按原始口径记录 |
| reported_result、interpretation_limit、followup_question | 已有发现、适用范围、尚待访谈的问题 |
| source_ids、source_location | 对应来源表及原报告表号、章节或关键词 |
| P20-coverage 中的七个主题 | 本批各主题记录数，零是资料空缺。themes、p20、all_cards 为主题数、本批条数和全库条数 |

本批沿用全库旧字段。local_name 存中文题名，workflow_model 存证据类型，alternatives_to_check 存追问。需要结构化计算请优先使用 P20-lives。导出的比较指标中“报告值”对应原表等号。

在仓库根目录使用 Python 3.10 以上运行。下面三条构建命令去掉 --check 会重建地区阅读页、搜索页和图册。最后一条复算报告中的四组对照。

```sh
python3 scripts/build_lives.py --check
python3 scripts/build_research_index.py --check
python3 scripts/build_atlas.py --check
python3 scripts/p20_comparisons.py
```

## P19 · 地方生活、互助和身份经历（2026-12-16）

[读研究报告与逐国目录](../research-reports/2026-12-16-P19-communities.md) · [下载新版离线图册](https://github.com/cqseo/global-human/raw/refs/heads/main/data/exports/P19-atlas.html) · [120 条场景](../data/P19-scenes.csv) · [141 地互助表](../data/P19-giving.csv) · [16 条专题对照](../data/P19-context.csv)

P19 完成时全库有 536 条行为档案和 1,389 份来源。193 个联合国会员国均有记录，156 国仅有一条。新增 120 国各一个生活场景，其中 34 条核到原文段落，86 条据公开索引摘录，逐条标注。沿用行为 E1、需求 E0。

图册可选择两个地区比较同题调查，搜索“木薯”查看不同地区的家庭分工，或在“身份与经历”查看宗教变化、肤色、求职和性取向等研究。调查与地方个案分别呈现。

[字段、分母与地理范围说明](../demographics/README.md)。P18-areas.csv 是沿用的地区索引，all_cards 及 other_tables 随全库更新。P18-atlas.html 保留上轮快照。

## P18 · 人群、身份与生活经历（2026-12-16）

[研究报告](../research-reports/2026-12-16-P18-people.md) · [按国家或地区查表](../data/P18-areas.csv) · [专题说明](../demographics/README.md) · [下载离线图册](https://github.com/cqseo/global-human/raw/refs/heads/main/data/exports/P18-atlas.html)

193 个联合国会员国全部列入目录。201 个国家或地区有宗教归属对照，其中包括 182 个会员国。其余 11 个会员国另列不同年份的资料。另整理了中国 56 个民族、尼泊尔 142 个种姓或族群、危地马拉 22 个玛雅语言社群、非洲 33 国的族群认同、欧洲 30 国的同性伴侣经历和 26 个市场的 LGBT+ 自报数据。各表范围有交集，不能相加。

新增 23 地 37 条生活档案和 135 份来源（S1132–S1266）。全库累计 416 条行为档案、77 个地区代码、1266 份资料。地区目录的覆盖面大于行为研究，具体缺口见分表。沿用行为 E1、需求 E0，本批只整理公开汇总资料。

## P17-E · 谁在操作，事情办完了吗（2026-12-16）

18 个国家，24 条新档案，17 份资料（S1115–S1131）。从借手机、请人帮忙到换渠道追问结果，分开记录当事人和帮助者的回答。行为总表累计 **379 条**，涉及 **76 个市场代码**，来源登记 **1131 条**。

[研究报告与档案目录](../research-reports/2026-12-16-P17-E-digital-help.md) · [逐条访谈问题](../data/P17-E-digital-help.csv) · [87 条分组数据](../data/P17-E-measures.csv) · [下载全库离线检索页](https://github.com/cqseo/global-human/raw/refs/heads/main/data/exports/global-human.html)

- 档案表沿用 P17-D 列名，source_ids 按英文逗号分隔。analyst_tags 是研究者分类，followup_question 尚未用于实际访谈。
- 分组表用 behavior_id 连接档案，用 source_id 连接来源。同一题按 base（分母）、measure（指标）及 group（组别或选项）拆行。value 为原单位下的数值，unit 区分百分比与百分点。relation 中「报告值」沿用来源精度，「约」为近似值，「>」为严格下界。保留这两列再作分析。
- AU-020 是定性材料，无百分比行。其余 23 条档案对应 87 行。S1115 与 S1116、S1118 与 S1119、S1125 与 S1126、S1129 与 S1130 各自出自同一轮调查。

## P17-D · 人们为什么参与、犹豫或退出（2026-12-14）

新增17个国家和地区的32条行为档案、29份资料（S1086–S1114），另整理14国移动上网障碍的56条分组记录。行为总表累计355条，涉及73个市场代码，来源登记1114条。

[本批报告与目录](../research-reports/2026-12-14-P17-D-motives.md) · [按动机查看](../human-nature/README.md) · [32条记录与访谈问题](../data/P17-D-motives.csv) · [14国对照表](../data/P17-D-mobile-barriers.csv)

- P17-D-motives.csv 按 behavior_id 关联行为总表，source_ids 可按英文逗号拆分后查询 sources.csv。reported_result 为来源转述，context_or_constraint 可能含研究备注。analyst_tags 沿用 M01–M12，followup_question 为尚未问过的访谈题。
- P17-D-mobile-barriers.csv 按市场、调查年份、受访组和性别区分记录，M 为男性，W 为女性，百分数 5 代表 5%。图19询问知晓移动互联网、过去三个月未在任何设备上使用过移动互联网的成年人。图21询问现有成年用户增加使用量的障碍。每位受访者选一个最重要的障碍。这里只摘录手机购置成本、流量费、读写困难三个选项，三列之和无需达到100%。各国子样本人数范围分别为图19女性62–238人、男性43–240人，图21女性115–531人、男性181–785人。两组独立，未追踪个人变化。小样本的几个百分点差异不宜用来排名。
- [下载离线筛选页](https://github.com/cqseo/global-human/raw/refs/heads/main/data/exports/P17-D-motives.html)。筛选与搜索在本地运行，访问原文需要联网。

## P17-C · 同一地区，不同人群怎样参与（2026-12-14）

本批覆盖18个国家和地区，新增43条档案、68组同一调查内的对照和28份资料，来自12项调查。行为总表累计323条，涉及69个市场代码，来源登记1085条。

[六个问题与对照表](../research-reports/2026-12-14-P17-C-within-market.md) · [下载分组数据](../data/P17-C-within-market.csv)

## P17-B · 家庭、社团与节庆中的参与分工（2026-12-13）

新增30个国家和地区的30条行为档案，登记60份公开资料（S998–S1057）。行为总表累计280条，覆盖68个市场代码，来源总表累计1057条。原两张矩阵中的50个市场均有至少一条档案。 本批只收集行为资料。

[本批报告与档案目录](../research-reports/2026-12-13-P17-B-community-practices.md) · [筛选表](../data/P17-B-community-practices.csv) · [来源登记](../data/sources.csv)

## P17-A · 社群、礼俗、兴趣与日常互助（2026-12-13）

本批登记24份行为档案，涉及24个国家，附57份公开资料（S941–S997）。行为总表共250条，来源总表共997条。需求未研究。

- [本批筛选表](P17-A-community-practices.csv)用 behavior_id 关联 [behaviors.csv](behaviors.csv)。source_ids 为逗号分隔的 [sources.csv](sources.csv) 编号，按标准 CSV 解析。
- theme 表示本批分组，dimension 对应原16个领域之一。role 记录角色。evidence_voice 表示解释的出处。motive_index 供分类检索。limitations 和 follow_up 分别保留证据限制与未解问题。
- [本批报告](../research-reports/2026-12-13-P17-A-community-practices.md)逐条链接到行为档案。未知项维持未研究，不转写成零值。

## 历史基线
behaviors.csv：26条档案；sources.csv：54条来源；global-calendar/events.csv：年度事件及周期线索；global-calendar/days-2027.csv：365日日期索引。空值代表未采集，不代表零。行为事实E1；市场需求E0。CSV字段含逗号时按标准CSV解析。


## 第三批结构化研究矩阵
- dimension-coverage.csv：320行市场-维度覆盖及事实状态。
- local-research-seeds.csv：1279条本地候选行为/检索种子，全部E0，不是实测搜索词。
- 二级分类定义见../dimensions/README.md；每个市场-二级单元均待证据填充。

## P08（2026-12-04）
behaviors.csv现34条，sources.csv现80条；dimension-coverage.csv现75/320有初步本地证据入口，245待补。新增8条候选见../opportunities/P08-local-behaviors.csv；原1279种子不变。

## P09（2026-12-04）
behaviors.csv现42条，sources.csv现110条；dimension-coverage.csv现82/320有初步本地证据入口，238待补。新增候选见../opportunities/P09-local-behaviors.csv；原1279种子不变。

## P10（2026-12-04）
behaviors.csv现50条，sources.csv现145条；dimension-coverage.csv现90/320有初步本地证据入口，230待补。新增候选见../opportunities/P10-local-behaviors.csv；原1279种子不变。

## P11（2026-12-04）
behaviors.csv现58条，sources.csv现172条；dimension-coverage.csv现98/320有初步本地证据入口，222待补。新增候选见../opportunities/P11-local-behaviors.csv；原1279种子不变。

## P12（2026-12-04）
behaviors.csv现66条，sources.csv现207条；dimension-coverage.csv现105/320有初步本地证据入口，215待补。新增候选见../opportunities/P12-local-behaviors.csv；原1279种子不变。

## P13（2026-12-04）
behaviors.csv现74条，sources.csv现245条；dimension-coverage.csv现113/320有初步本地证据入口，207待补。新增候选见../opportunities/P13-local-behaviors.csv；原1279种子不变。

## P14-A（2026-12-05）
behaviors.csv现75条，sources.csv现252条；dimension-coverage.csv现114/320有初步本地证据入口，206待补。见[候选](../opportunities/P14-A-local-behaviors.csv)；原1279种子不变。

## P14-B（2026-12-05）
behaviors.csv现82条，sources.csv现283条；dimension-coverage.csv现118/320有初步本地证据入口，202待补。新增候选见../opportunities/P14-B-local-behaviors.csv；原1279种子不变。

## P14-C（2026-12-05）
behaviors.csv现90条，sources.csv现319条；dimension-coverage.csv现124/320有初步本地证据入口，196待补。新增候选见../opportunities/P14-C-local-behaviors.csv；原1279种子不变。

## P14-D（2026-12-05）
behaviors.csv现97条，sources.csv现355条；dimension-coverage.csv现130/320有初步本地证据入口，190待补。新增候选见../opportunities/P14-D-local-behaviors.csv；原1279种子不变。

## P14-E（2026-12-05）
behaviors.csv现102条，sources.csv现383条；dimension-coverage.csv现134/320有初步本地证据入口，186待补。新增候选见../opportunities/P14-E-local-behaviors.csv；原1279种子不变。

## P14-F（2026-12-05）
102行为不变；400来源；134/320专题证据入口不变；4个原行为补充事实和竞争。需求仍E0。

## P14-G（2026-12-05）
behaviors.csv现109条，sources.csv现417条；dimension-coverage.csv现140/320有初步本地证据入口，180待补。原1279种子保留，需求字段暂不研究，不新增机会清单。

## P14-H（2026-12-05）
behaviors.csv现117条，sources.csv现439条；dimension-coverage.csv现148/320有初步本地证据入口，172待补。原1279种子不变；不新增商业候选。

## P14-I（2026-12-05）
behaviors.csv现125条，sources.csv现457条；dimension-coverage.csv现156/320有初步本地证据入口，164待补。原1279种子不变；不新增商业候选。
