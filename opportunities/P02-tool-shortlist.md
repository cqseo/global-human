# P02 可开发工具候选（2026-12-02）
用户要求聚焦可以实现的网页工具，而不是泛研究说明。以公开网页核对具体任务和现有供给，本轮新增21个工具候选/变体，其中3个优先MVP测试、3个观察、15个暂缓。MVP_TEST只表示值得制作最小验证原型，不是市场验证或正式立项；不声明无竞争。新增Glasser成本$0，引用P01既有搜索估算，新增词尚未购买量。没有访谈、付费、功能实测、收入或流量承诺。
## 可执行候选
### T001 Sinterklaas 实物礼物盒结构生成器 (NL)
- 输入：礼物三边、外形主题、纸板规格、可用工具
- 输出：带容纳空间与开口的裁切图、A4拼页、材料表及装配步骤
- 本地搜索种子：surprise maken; surprise bouwtekening; surprise maken van een doos
- 量化：P01 月均2900，2025-11峰值27100，仅对应制作总词
- 任务来源：https://sinterklaas.nl/surprise-maken/ideeen/tekenen-en-knutselen/
- 竞品：https://www.kartent.com/collections/sinterklaas/products/schatkist-surprise
- 差异与风险：现成教程和固定尺寸套装；定制物理容纳及可打印结构为待验证差异
- 决策：MVP_TEST；中：参数化SVG/PDF，先5个经过实物验证的基础造型；不生成未经验证复杂结构
- 时间：2027年8–10月准备；11月季节峰值；免费预览、可选付费图纸包；价格待测

### T002 市集出摊装箱与逆序装车计划器 (US/GB/CA/AU)
- 输入：设备、箱子、装配依赖、开场时间、人员
- 输出：按依赖排序的装箱编号、装车次序、到场搭建清单及打印标签
- 本地搜索种子：craft fair packing list; craft fair booth setup; artist alley packing list
- 量化：未采集搜索量
- 任务来源：https://www.reddit.com/r/CraftFairs/comments/1qxlyt6/if_you_had_one_piece_of_advice_for_someone/
- 竞品：https://onlinetoolslist.com/tools/craft-fair-packing-checklist-generator/ | https://agenticflow.itch.io/artist-alley-packing-and-load-out-kit
- 差异与风险：清单生成与手填顺序PDF已有；自动依赖排序、可复用箱号及倒排时间尚需实测竞争
- 决策：MVP_TEST；低：表单、拓扑排序、标签PDF、浏览器存储；非车辆承载安全计算
- 时间：全年，活动前1–2周；免费单场、付费多场模板/导出待测

### T003 生日咖啡馆特典分配与打包计划器 (KR/全球)
- 输入：场次/地点、预计客数、消费档位、每档特典、现有库存、损耗比例
- 输出：各批次生产量、分配数量、打包标签及余量预警
- 本地搜索种子：생일카페 특전 수량; 생카 특전 제작; 생일카페 대관 비용
- 量化：P01 主词1300/月，租场90/月、准备20/月；新长尾未测
- 任务来源：https://www.haniseoul.com/ko/travels/korea/host-kpop-birthday-cafe-seoul-from-overseas
- 竞品：https://dukplace.com/ko/magazine/event-run/birthday-cafe-goods-cost-budget-guide | https://honglifecalc.com/ko/home/birthday-cafe-budget-calculator.html
- 差异与风险：通用预算计算器已有；分档赠品库存与多场配货为差异假设，主办者访谈优先
- 决策：MVP_TEST；低至中：表格计算、冲突提示、CSV/标签；不处理支付或未授权肖像
- 时间：全年，活动前6–8周为资料案例而非普遍规律；免费预算预览，可选导出/场次保存待测

### T004 Schultüte 礼物筒布套/装饰裁剪图 (DE)
- 输入：实测底坯高度、口径、缝份、开合长度、纸张
- 输出：实寸分片布套纸样、缝份、定位线、A4拼页及材料估算
- 本地搜索种子：Schultüte nähen Schnittmuster; Schultüte basteln Vorlage
- 量化：P01 制作词14800/月，模板880/月；布套长尾未测
- 任务来源：https://diy-stoffe.de/produkt/schultuete-anleitung-schnittmuster/
- 竞品：https://aoneko-tools.com/de/cone-template-print/ | https://julchenslieblingsstuecke.com/schnittmuster-schultueten/
- 差异与风险：通用圆锥打印和付费纸样已存在；布套分片与装饰定位为差异假设
- 决策：WATCH；中：几何展开及实物试缝，必须校验打印比例
- 时间：2027年3–5月准备；7–8月需求峰值；可打印套件付费待测

### T005 進香行李與同行分工清單 (TW)
- 输入：天数、背包/行李车、住宿计划、自带物品、同行者代号
- 输出：按参与方式的可勾选清单、同行共用品分工、离线打印
- 本地搜索种子：白沙屯進香準備; 進香裝備清單
- 量化：P01 進香準備约10/月，4词缺失；主词趋势增长不代表工具量
- 任务来源：https://miyastravel.com/blog/post/mazu
- 竞品：https://www.baishatunmazu.org.tw/guide-walk.php
- 差异与风险：官方静态清单已有；按参与方式与分工的增量价值未证实；优先作为已有内容站功能
- 决策：WATCH；低：本地存储、模板规则、PDF；不预测路线/日期或给医疗建议
- 时间：2027官方日程公布后；免费功能；独立站收入未证实

### T006 按本人试绣校准的多色绣线余量工具 (EN)
- 输入：每色针数、试绣长度、布密度、股数、手头余量
- 输出：按色估算购买绣线及不确定性范围
- 本地搜索种子：cross stitch floss calculator; skein estimator; thread shopping list
- 量化：未采集搜索量
- 任务来源：https://www.reddit.com/r/CrossStitch/comments/1ufgq1j/chat_floss_use_estimates/
- 竞品：https://stitchmate.app/thread-inventory-tracker | https://xstitchcalc.com/floss-skein-calculator/ | https://github.com/Kate-nc/cross-stitch
- 差异与风险：已有批量估算和库存扣减；个人校准功能需实际测试对比，不能以公式保证用量
- 决策：WATCH；低至中：CSV输入、可调试绣校准、估算区间
- 时间：全年；免费小工具或专业工具集附加功能
## 首批原型验证标准
T001：5种真实纸板基础结构，输出实寸裁剪、拼页及材料清单；以实际礼物试装和纸板拼装检查，至少10次不同尺寸，避免未经验证的AI图纸。T002：至少5种设备依赖关系、可导出编号及倒序装车清单，检测循环依赖；让5位真实摊主以自己的实际物件试用；不做车辆承载安全建议。T003：以3种特典档位、2场次的实际样例做库存守恒和缺货提示测试；5位真实成年组织者核对分配和标签是否有用，未解决现有工具覆盖问题则停止。以上数量为拟议验收标准，尚未完成。
## 暂缓
- T007 JP 应援扇文字原寸打印：直接免费工具（https://kabosulab.com/uchiwamoji/ja/ | https://nokosanzo.com/uchiwa-letters/）
- T008 JP 痛包徽章排列：已有实寸排列和付费HTML（https://booth.pm/ja/items/8995486）
- T009 JP 娃衣纸样生成：已有尺寸自定义和A4拼页（https://katagami.org/howto-nuisailor.html）
- T010 JP 印量成本及现场找零：现成免费工具及付费HTML套件（https://blueprintlab.tech/use-cases/doujin-events/ | https://katakatalab.com/doujin-calc/）
- T011 TW 场贩离线收银：多款专门App已存在（https://goodsbar.shop/zh/ | https://apps.apple.com/tw/app/boothlog-%E6%93%BA%E6%94%A4%E6%94%B6%E9%8A%80%E8%88%87%E8%A8%98%E5%B8%B3/id6817789507）
- T012 KR/全球 小卡交换匹配：现成跨语种平台及匹配（https://keepop.io/ | https://thefndm.com/en）
- T013 TW 人情红白包账本：已有记录、回礼和导入；隐私边界（https://apps.apple.com/tw/app/kindrop-%E7%A6%AE%E9%87%91%E7%B4%85%E5%8C%85%E8%A8%98%E5%B8%B3%E6%9C%AC/id6828640601）
- T014 TW 礼物交换抽签及愿望单：多款免费在线工具已提供排除规则和私密链接（https://pockez.com/secret-santa | https://snyr.tw/tools/secret-santa）
- T015 FR 轮流照护假期日历：本地校区与节假日已支持；法律和未成年人隐私边界（https://garde-alternee.com/ | https://deuxtoits.fr/vacances-scolaires）
- T016 BR Festa Junina食物数量：节庆专用计算器已有（https://gpsdeeventos.com.br/calculadora-de-festa-junina/）
- T017 MX Tanda轮流储蓄日历：已有计算及平台；金融风险，不经手钱款（https://tandamatic.com/calculadora-tandas | https://mironda.app/）
- T018 EN 麻将轮桌表（非赌博）：8–120人免费轮桌表已存在（https://mahjongleaderboard.com/tools/rotation-chart | https://mjrt.space/）
- T019 EN 曲奇交换配额与报名：邀请、去重、食谱、计算已有；不保证过敏安全（https://www.justchristmas.net/cookie-exchange | https://www.chefamazing.com/cookies/swap）
- T020 EN 种子交换匹配：已有双人匹配及平台，跨境种子规则风险（https://www.toolsforgardeners.com/tools/seed-swap-matcher | https://www.seedshareapp.com/）
- T021 EN 卡套后盒内尺寸计算：有专门计算器和参数化3D内衬；非空白（https://boardfitatlas.com/tools/sleeve-storage-volume-calculator/ | https://cardfitlab.com/）
完整机器可读清单：[CSV](P02-tool-candidates.csv)。不因竞争出现就证明没有需求；但在缺乏可测试差异时不值得复制。

## 后续修订
原MVP_TEST为功能层验证候选，已由[双商业模型重审](P02-business-model-review.md)替代商业优先级；不可据旧清单直接立项。
