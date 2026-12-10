# P16-AA/AB/AC 本地支付、数字商品、原生检索供给采样（2026-12-10）
纯Web；延续P16-V及WXYZ；无付费关键词API、无注册、无订单、无开发。所有本项目商业假设E0。公开标价不等于成交，搜索结果存在不等于搜索量或KD，未进行国家定位的Google SERP排名测试。以下为公开检索结果采样。

## AA 支付基础设施与限制
| 市场 | 币种 | 方式 | 一次性 | 续费 | 约束及来源 |
|---|---|---|---|---|---|
| 美国 | USD | Stripe银行卡，符合条件的Apple Pay/Google Pay；PayPal另核 | 是 | 卡支持 | Stripe美国标准境内卡2.9%+$0.30，Billing订阅量0.7%；https://stripe.com/pricing |
| 巴西 | BRL | Pix | 是 | Pix Automático支持 | https://docs.stripe.com/payments/pix ；符合资格的BR、US等商户，最低BRL0.50，银行授权续费，后续扣款有预通知且可能处理数日。跨境IOF及手续费另核，不能将文档通用支持等同于实际账户开通 |
| 墨西哥 | MXN | OXXO | 是 | 否 | https://docs.stripe.com/payments/oxxo ；US、MX、CA、SG商户资格，部分其他地区预览；最低MXN10，凭证默认5天，到店现金支付后延迟确认；不支持原路退款，须有独立退款安排 |
| 菲律宾 | PHP | PayMongo GCash、Maya、卡 | 是 | 卡/Maya有技术文档支持；GCash待核 | https://www.paymongo.com/en-ph/products/accept-payments/payment-links ; https://docs.paymongo.com/docs/payment-acceptance-subscriptions ; https://www.paymongo.com/en-ph/products/accept-payments/subscriptions 。营销页与开发文档对GCash续费表述不一致；账户注册地/KYC见 https://docs.paymongo.com/docs/account-settings-doing-business-in-the-philippines 。Stripe GCash页面本轮未能打开，不能认定现有Stripe账户支持 |
通用币种限制 https://docs.stripe.com/currencies 。不根据访客宗教身份、内疚或悲伤定价；以用户选择币种、市场和商品为准，显示总价、税、续费周期、退款政策。商户实体所在地及账号权限未知。OXXO等异步付款仅在已验证服务端通知和付款状态成功时发放；幂等、订单归属、取消/退款/失败事件、货币金额校验。无需真实付款验证技术前可用测试环境。税务和本地消费者保护另按实际实体核实，不宣称免税。
美国境内卡一次性价格模拟：0.99净0.66129、1.99净1.63229、2.99净2.60329、4.99净4.54529、9.99净9.40029、14.99净14.25529美元；仅基础费率、未计其他成本，实际费用按结算货币舍入。建议测试组合包而非反复小额收款。

## AB 数字商品供给与反证
| ID | 商品/工具 | 公开价格/模式 | 来源及限制 |
|---|---|---|---|
| AB01 | Etsy printable scripture cards | 样本$1.00、$1.05促销、$1.56促销 | https://www.etsy.com/market/printable_bible_verse_cards ；聚合页抓取非实时成交，不把括号评价数当销量 |
| AB02 | Etsy 600 verse study cards、mini cards | 样本促销$5.69、$2.97 | https://www.etsy.com/market/christian_printable_scripture_cards |
| AB03 | Etsy 40 memory cards | 样本促销$1.69 | https://www.etsy.com/market/digital_bible_verse_cards |
| AB04 | Etsy Bible Story Journey 24 stories | 标价$2.99 | https://www.etsy.com/in-en/listing/4492292017/bible-story-journey-24-interactive-bible ；含以诺书，正典差异须独立处理；未下载验证 |
| AB05 | Manna For Kids interactive Holy Land game | 原价标示$14.99 | https://www.teacherspayteachers.com/store/manna-for-kids/specialty/vocational-education ；下载HTML、16站、经文、音频、测验，非在线SaaS；未购买 |
| AB06 | VRT Bible App | Matthew互动内容解锁$14.99 | https://apps.apple.com/us/app/vrt-bible/id6753772606 ；原生App，相邻供给，非纯Web |
| AB07 | Christian Games Now Interactive Bible | 部分章节下载$10–15 | https://www.christiangamesnow.com/dloads.html ；Windows下载非Web，不知当前成交 |
| AB08 | Christian Gifts USA 壁纸生成器 | 免费工具+实体皮革商品 | https://verse.christiangiftsusa.com/ |
| AB09 | Guide Catholic 壁纸生成器 | 免费无登录、无去水印费 | https://guidecatholic.com/lockscreen/ |
| AB10 | BibleWrite Studio | 免费经文卡、教会模板 | https://biblewrite.com/studio |
| AB11 | Crafted Parables | 免费HTML5游戏与书籍、商品并列 | https://craftedparables.com/ |
商品研究：免费壁纸/基础卡片作为可分享内容；收费候选是原创插画主题包、可打印故事套装、具有独立叙事价值的章节/音频、家庭教育包。不出售神的回应、赦免、属灵成长，不做宗教好感度、随机开箱和稀缺焦虑。收藏偏好与3D装饰购买仍无直接用户证据。

## AC 原生检索供给样本（非排名、非量化）
| ID | 英语/本地检索种子 | 可见替代工具 | 观察 |
|---|---|---|---|
| AC01 | light a candle online | https://inpeace.online/en/candle/ ; https://www.247candle.com/ ; https://moodchurch.com/light-a-candle/ ; https://www.sttheresa.cc/light-a-prayer-candle | 3D及简单网页、教会均已供给；基础仪式免费 |
| AC02 | online examination of conscience | https://confessionapp.org/ ; https://comeaside.app/examination-of-conscience/ ; https://www.confessor.app/ | 告解准备工具已存在；隐私优先，免费且不模拟圣事 |
| AC03 | bible verse wallpaper maker | https://faithwall.app/bible-verse-wallpaper-maker ; https://baeble.app/en/tools/bible-verse-wallpaper ; https://guidecatholic.com/lockscreen/ | 免费可下载工具多；普通图片收费受替代制约 |
| AC04 | interactive Bible map / Jesus journeys | https://xdreamers.com/bible-maps ; https://weeveministry.com/bible-map ; https://zionmaps.com/ ; https://holymap.org/ | 免费地图和3D故事入口已经存在，必须原创且经文/考据清晰 |
| AC05 | Bible games & quizzes | https://grace-word.com/explore/ ; https://craftedparables.com/ | 免费互动测验、小游戏；不测量宗教虔诚度 |
| AC06 | terço online (pt-BR) | https://rezadiaria.com/ ; https://www.virgemdosremedios.com.br/tercoonline ; https://catholicforce.com.br/sobre.php | 教堂与独立工具并存 |
| AC07 | devocional diário (pt-BR) | https://www.oraronline.com.br/ ; https://devocionaldia.com.br/ | 日常经文/音频/WhatsApp供给，纯Web偏好未知 |
| AC08 | rosario en línea / rosario interactivo (es) | https://rosariovivo.lat/ ; https://orabimus.com/es/rosario-en-grupo-online ; https://catholicdoorway.com/es/rosario ; https://schoenstattslp.org/rosario.php | 逐步念珠、无障碍、共同祷告；不能假定西语结果仅墨西哥 |
菲律宾本地化查询本轮未获得足够独立本地工具供给证据，不以美国或国际结果代替。待补 Filipino/Cebuano 本地用词及当地SERP。所有以上查询未获取月搜索量、KD、CPC、真实点击、转化。Google Trends方法 https://developers.google.com/search/docs/monitor-debug/trends-start ；Google Ads历史量、广告竞争度及出价 https://developers.google.com/google-ads/api/docs/keyword-planning/overview （广告竞争度不等于SEO KD）。下一阶段取得授权数据再量化，或先手工按国家语言采集SERP，记录日期、页面类型、免费替代及内容缺口。
## 下一批
P16-AD 综合证据矩阵，先验证用户实际任务、Web入口和3D增益；无搜索量、3D付费转化及留存前不宣称项目成立。当前无开发、无支付改动、无付费API。
