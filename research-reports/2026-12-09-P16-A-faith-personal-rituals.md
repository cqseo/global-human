# P16-A 信仰、自我约束与个人仪式：原始文化采集（2026-12-09）
范围：仅 Web，成年人自愿实践；遵循 methodology/culture-first-discovery.md。此前 P16 尚未建档。本轮为文化事实采集，不立项、不调用收费 API。来源支持机构所描述的传统、流程或现有供给，不代表全部信徒实践或真实需求。所有商业需求 E0；参与率、痛点、实际付费、流量未知。市场列为后续取样方向，不是人口归因。原生词来自来源或明确标为检索种子。

## 跨国调查基线
- Pew 2025-05-06 宗教重要性：https://www.pewresearch.org/religion/2025/05/06/religious-importance-and-religious-affiliation/ ；总体宗教重要性较高的地区多见于南亚、东南亚、中东、非洲及拉美；不等于软件需求。
- Pew 2025-05-06 实践：https://www.pewresearch.org/religion/2025/05/06/spiritual-and-religious-practices/ ；宗教/精神目的点香或蜡烛的成人比例：印度91%、泰国73%、斯里兰卡70%、菲律宾65%、南非63%。样本为调查成年人口，不是单一宗教比例。
- Pew 2023-09-12 东南亚调查（2022年采集）：https://www.pewresearch.org/religion/2023/09/12/religious-practices-southeast-asia/ ；每日祈祷：印尼95%、马来西亚82%、斯里兰卡76%。与其他波次分开记录。

## 行为清单
每行的 Web 任务为推导假设，不是已验证需求；A=流量候选，B=持续使用候选，N=文化观察。所有条目仍需本地独立证据、真实使用者访谈和反例。

| ID | 传统/取样市场 | local_term | 真实行为、触发与周期 | culture_source | Web 任务假设/track | 替代与反证 |
|---|---|---|---|---|---|---|
| P16-A01 | 伊斯兰/英语社群、ID、MY | muhasabah | 自愿每日回顾自己的行为 | https://yaqeeninstitute.org/watch/khutbah/how-to-practice-daily-self-accountability-khutbah | 本地私密反思模板，输入本人选定问题、输出个人记录/B | 纸笔、机构公开讲座；无付费证据；不得冒充神明 |
| P16-A02 | 伊斯兰/ID | Jadwal Sholat | 按城市查询礼拜时间，重复查询 | https://bimasislam.kemenag.go.id/jadwal-sholat | 城市选择、官方时间链接或校验后导出日历/A | 印尼宗教部已有官方查询，直接供给强 |
| P16-A03 | 伊斯兰/ID | Jadwal Imsakiyah | 斋月按城市查每日时间 | https://bimasislam.kemenag.go.id/imsakiyah | 可打印个人日历/A | 已有官方月表、季节性；不建议限制饮食或自动督促 |
| P16-A04 | 天主教/US、PH、BR、MX | Novena | 九日祷告，自选主题或节期 | https://www.usccb.org/resources/novena-nine-days-life | 用户自选起日，输出九日阅读计划/B | https://www.praymorenovenas.com/faqs 已提供邮件日程；需验证差异 |
| P16-A05 | 天主教/US、PH、BR | Rosary | 按次序诵读、默想与计数 | https://www.usccb.org/how-to-pray-the-rosary | 自愿互动念珠，离线/本地保存/A | 实体念珠和机构免费说明；内容授权 |
| P16-A06 | 天主教/US、PH | Examination of Conscience | 告解前个人反省 | https://www.usccb.org/prayer-and-worship/sacraments-and-sacramentals/penance/examinations-of-conscience | 本地无账户可清除的准备清单/A | 官方免费清单；不替代神职人员，不诊断、不判罪 |
| P16-A07 | 天主教依纳爵传统/英语社群 | Daily Examen | 每日回顾、感恩及反思 | https://www.ignatianspirituality.com/ignatian-prayer/the-examen/ | 私密逐步引导，不发送敏感文本/B | 免费现有指南，纸笔足够；不等同告解前省察 |
| P16-A08 | 东正教/希腊语与英语社群 | Ecclesiastical Calendar | 日常查询节期、圣人、读经和斋日 | https://www.goarch.org/chapel/planner | 日历筛选及来源链接/A | 官方已经提供2026–27 ICS；不同辖区和历法差异 |
| P16-A09 | 东正教/希腊语与英语社群 | fasting calendar（检索种子） | 按教会历法查询传统斋日，遵循程度有差异 | https://www.goarch.org/-/the-calendar-of-the-orthodox-church | 仅显示传统历法及官方说明/A | 现成官方日历；不生成禁食计划、不评判遵循 |
| P16-A10 | 犹太教/US、IL | Yahrzeit | 亲人周年纪念，在规定日期纪念 | https://www.chabad.org/library/article_cdo/aid/3034297/jewish/Why-and-When-to-Light-a-Yahrzeit-Candle.htm | 日期输入、历法换算、可选ICS/A | https://www.chabad.org/calendar/yahrtzeit_cdo/aid/6229/jewish/yahrtzeit.htm 与 https://www.hebcal.com/ 已覆盖；按传统、日落核对 |
| P16-A11 | 犹太教/US、IL | Shabbat times | 每周查询城市相关时间 | https://www.hebcal.com/ | 城市选择、打印时间表/A | Hebcal已提供免费工具及API；此条供给证据为主，需独立文化证据 |
| P16-A12 | 印度教BAPS传统/IN、US、GB | Daily Puja | 日常个人礼拜，包含多种仪式 | https://www.baps.org/Spiritual-Living/Hindu-Practices/Daily-Puja.aspx | 自选仪式准备说明、本地记录/N | 机构资源、线下实践；不外推到所有印度教信徒 |
| P16-A13 | 印度教BAPS传统/IN、US、GB | satsang sabha | 每周共同学习和活动 | https://www.baps.org/About-BAPS/WhoWeAre/BasicBeliefs/Practices.aspx | 仅研究成人活动协调/N | 寺院现成组织；不收集成员信仰名单 |
| P16-A14 | 印度教/IN、海外社群 | Ekadashi | 查询地区相关斋日 | https://www.drikpanchang.com/vrats/ekadashidates.html | 只做历法查询/A | 现有 Drik Panchang 地区日历；本条供给证据为主，文化来源待补 |
| P16-A15 | 锡克教/IN、CA、GB | Hukamnama | 每日阅读来自金庙的经文信息 | https://sikhnet.com/hukam/help | 来源跳转、可选个人书签/A | SikhNet 已提供每日内容、打印功能；文本权利核对 |
| P16-A16 | 锡克教/IN、CA、GB | Nitnem | 日常诵经 | https://sikhnet.com/ | 仅研究自选阅读计划/N | https://waheguru.io/ 已免费提供日课与计数；需独立宗教机构来源 |
| P16-A17 | 耆那教/IN、海外社群 | Pratikraman | 回顾过失、寻求宽恕，日常或半月等不同周期 | https://jainworld.com/education/jain-education-material/senior-level/pratikraman/ | 文化知识入口、用户自选私密反思/N | 宗教教育资源及线下仪式；流派规则不同；不评分、不收集忏悔内容 |
| P16-A18 | 巴哈伊/英语社群 | Obligatory Prayer | 每日选择一种规定祷告形式 | https://www.bahai.org/documents/bahaullah/obligatory-prayers | 官方文本链接与个人书签/N | 官方免费资料；不替代本人仪式 |
| P16-A19 | 巴哈伊/英语社群 | Greatest Name | 每日诵念95次的传统 | https://www.bahai.org/library/authoritative-texts/compilations/prayer-devotional-life/7 | 本地计数器/N | 手动计数即可；宗教适宜性及需求待核 |
| P16-A20 | 后期圣徒教会/US、英语社群 | Come, Follow Me | 每周个人、家庭经文学习 | https://www.churchofjesuschrist.org/learn/come-follow-me?lang=eng | 成人个人笔记与链接/N | 教会已有完整免费学习资源；不面向儿童做画像 |
| P16-A21 | 泰国上座部佛教/TH | วันพระ / ปฏิทินวันพระ | 按阴历查询佛日，部分参与者赴寺院 | https://myhora.com/calendar/buddhist-2569.aspx | 泰语佛日查询、日历导出/A | 已有本地网站；此来源为商业日历，独立文化来源待核 |

## 共同边界与下一批
1. 以自愿成年人的实际任务为单位，宗教传统不代表国家或所有信徒；区分机构规范、实际参与和工具需求。
2. 原生搜索词下一批补采西语、巴葡、波兰语、希腊语、罗马尼亚语、阿拉伯语、印尼语、马来语、旁遮普语、泰语；本轮未测量搜索量。
3. 对反思、欲望等敏感主题不收集或营销个人宗教/性生活数据，不制造羞耻、恐惧、依赖，不把正常性欲疾病化；不模拟神明、神职权威或承诺超自然结果。斋戒类仅文化/历法信息，不鼓励限制饮食。避免未授权复制祷文；优先官方链接与用户自有记录。
4. 下一轮重点：拉美和波兰的天主教原生实践、罗马尼亚和希腊的东正教本地资料、印尼及马来西亚的日常反思语料、南亚小型传统。每条补独立文化证据、免费 Web 替代、真实痛点、实际付费信号。
5. 不新增商业评分，不修改现有市场档案状态；本批21条行为/供给线索，需求E0，0立项，付费API新增0。
