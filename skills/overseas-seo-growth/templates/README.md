# 研究数据库模板（六个主库 + GEO观察表）

CSV 是 UTF-8 表头模板，不是已有数据或在线数据库。可导入本地数据库、表格或 Git 仓库。按任务仅更新相关库。每条记录使用稳定 ID（如 D-0001、K-0001、O-0001、C-0001、B-0001、E-0001）；多个关联站分别记录，以 operator_id 关联，未知关联留空；同一关键词按语言/国家/时间区别，不把不同地区指标混用。URL 或文件页码及观测日期必须保留。evidence_type 可用 first_party / public_observation / estimate / inference / unknown。status 建议 candidate / validating / validated / rejected / archived；validated 指该记录的特定假设获证，不等于产品必然盈利。历史观察另行追加，修订记录保留版本。不得写入私人凭据、用户敏感数据或未经证实的站长身份。

| 文件 | 用途 |
|---|---|
| human-demand.csv | 人群、需求、场景、替代方案、反证 |
| keyword-roots.csv | 私有词根和候选词的证据 |
| operator-library.csv | 公开可确认的站长和站点关系 |
| competitor-library.csv | 竞品、增长、定价、用户体验、历史 |
| backlink-library.csv | 合法外链/引荐来源、成本、效果 |
| experiment-log.csv | 假设、实验、结论与退出条件 |
| geo-observations.csv | AI问题、引用和复测（扩展表） |

使用时先复制这些模板到授权的数据目录，保留本 Skill 内模板不变。数据库尚未部署或接入任何账号；自动监控需要另行配置。
