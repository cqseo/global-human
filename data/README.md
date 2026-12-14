# 结构化研究数据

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
