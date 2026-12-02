# Glasser 数据验证（目录审查已完成，收费采集尚未执行）
以市场、人群、行为、原生语料为输入；数据不是文化事实的替代品。
|任务|供应商/接口|费用（目录起步或默认）|限制|
|---|---|---|---|
|主动热点|TikHub /api/v1/tiktok/web/fetch_trending_searchwords|$0.001/次|每日热搜，不等同全网|
|标签趋势|AnyAPI /tiktok.trending_hashtags|$0.0012 起，上限$0.09|27市场、7/30/90天、最多100|
|用户表达|AnyAPI /twitter.search|$0.00049 起|需要查询语法；样本偏差|
|本地讨论|AnyAPI /threads.search|$0.0012 起|关键词输入；去重|
|视频评论|AnyAPI /tiktok.video_comments|$0.0006 起|需视频URL|
|搜索联想|AnyAPI /google.autocomplete|$0.00085 起|不是搜索量|
|相对热度|AnyAPI /google.trends|$0.002 起；上限$0.016|最多5词；1h~5y；不含Rising关联查询|
|搜索供给|Serper /search|$0.001/次|最多10结果|
|新域名|DataForSEO /v3/domain_analytics/whois/overview/live|$0.12+$0.0012/行|数据库覆盖与更新滞后|
|竞品流量|AnyAPI /similarweb.overview|$0.00082起|月度估算，不能看实时UV|
|商业行为|AnyAPI /facebook.ads_search|$0.00105起|广告不代表盈利|

## 分层验证步骤
1. 已有文化事实 → 根据参与者、任务生成本地语料（标候选）。
2. 用联想、社区和评论获得真实表达，20–50条为定性初筛目标；去重、过滤广告、保留反证。
3. 对3–5个确认的词检查7天、12个月、必要时5年趋势，同窗口/地域/词组比较。低基数波动、不同请求的归一化不能混为绝对搜索量。
4. SERP逐词前10，试用至少3个替代；列已有供给与未满足任务。
5. 仅高潜力候选使用收费深度量、竞品和流量接口。建立事件→社交→搜索→上线→渠道时间线，区分相关与因果。
6. 入库观察：timestamp_utc, region, language, provider, endpoint, query, sample, metric, unit, value, raw_reference, cost_usd, limitations。不可虚构值。
## 成本及发布边界
上一轮只检索/检查目录，未执行付费调用。建议小额验证经预算确认后执行；设置每次结果上限和总费用熔断。公共仓库不得公开账号密钥、平台用户个人资料或未经授权的原始付费数据。
## 首批验证候选
来自behavior索引的14条；优先研究非高风险任务（家庭校期、入学礼物准备、分类回收、四格照片、御朱印资料）。不默认有产品需求。

## P01 最新执行规划
旧版首批14条候选仅为早期示例，不作为此次执行范围；当前采用[20市场×16维度分层抽样](../execution/P01-demand-discovery.md)。优先Serper本地联想、ScrapeCreators社区、DataForSEO固定价Trends/Google Ads搜索规模、Serper SERP及AnyAPI Similarweb。未授权收费运行。
