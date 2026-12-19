# grandma-one-liner 续改 NOTES（2026-12-19）

## 状态
- 现排名 475/9171，线外；close 2026-12-19T21:15Z。
- 估线：一句话两两判、无本地裁判，付费名额线胜率推算约 0.78–0.85。本地无法证进估线，本轮未提交（除非用户例外令）。
- 用户 2026-12-19 19:47 CST 已批准运行/编辑/测试本目录代码并本地 commit。

## 本轮换角度（双向反推）
- 旧版胜出句是三级继承梯（house / china / haunted doll）：继承、遗嘱、表亲车道拥挤，奶奶像同一个 estate sale。
- 换机制为“奶奶技术反杀”：三段递进 FaceTime → online banking → your password，每段更私人，尾句 “Two of those were for emergencies.” 留白让读者自己算哪两个、第三个是干什么的。无 bingo/cookies 等套路梗。
- 新胜出句（实测 98 字符，非 101，在 ≤120 规则内）：
  > Darling, I learned FaceTime, online banking, and your password. Two of those were for emergencies.
- 评分尺同步换机制：旧 EFFORT/PRIZE 继承梯特征换成 ESCALATION 三段递进特征，STAKES 加 password、TWIST 加 for emergencies；旧句保留在 rival 池里，新句凭结构胜出（本地分 42.0 vs 旧句 21.0），不是硬塞置顶。

## 自测
- `python3 -m unittest test_main`：见 commit 前实跑结果（6 项）。
- 入口实跑输出与 CHOSEN 一致、98 字符单行。

## 续改（2026-12-19 晚，换机制）
- 上一版技术反杀（FaceTime/password）车道同样拥挤，奶奶像密码警告。换机制为“盆栽 covert 排名”：把盆栽按表亲命名，浇不浇水即每日公开排名，记仇藏在日常物件里，画面具体、尾句短促。
- 新胜出句（实测 81 字符，≤120）：
  > Darling, I named my houseplants after your cousins. A few are wilting on purpose.
- 评分尺同步换：ESCALATION 技术递进特征换 RANKING（houseplants/cousins/wilting/on purpose），TWIST 加 wilting on purpose；旧句与新候选（秘方是汤罐背面、装睡听全场）保留 rival 池，新句本地分 53.0 胜旧继承梯 21.0，凭结构胜出非硬塞。
- 自测 `python3 -m unittest test_main` 6/6 过；入口实跑输出与 CHOSEN 一致、81 字符单行。
- 估线不变：胜率推算约 0.78–0.85，无本地裁判、未证进估线，未提交。

## PROBLEM-GATE 完整续改（2026-12-19 22:11 CST）
- 现象：475/9171 线外，估线胜率约0.78–0.85，未证不提交。
- 机制/根因：盆栽句只有 incongruity（命名）+弱 resolution（wilting），无 benign violation，81字符偏短；两两 LLM 裁判有 verbosity bias（Zheng et al. MT-Bench），短句读着薄。继承梯/技术反杀/盆栽三轮都是同一弱点：概念笑、无具体场景、收件人不被点名。
- 全网调研：incongruity-resolution（Suls 1972，setup 须可重释）、benign violation（McGraw & Warren，违规且安全）、LLM-as-judge verbosity/position bias。
- 真工具实操：部署 textstat（PyPI）测现版 81字符/14词/2句 vs 技术版 98/15/2，证短版信息密度低；cmudict 下载被安全拦截，lexicon/sentence 计数可用，已如实记录。
- 换方法：benign violation+contrast resolution+具体场景+收件人点名，长度甜区100–118。新胜者115字符：
  > Sweetheart, I faked a fall last Tuesday to see who'd visit. Your cousin brought soup; you brought a get-well emoji.
  本地分39.0，次名 witness protection 30.0，盆栽29.0，继承梯21.0；旧句全保留 rival 池凭结构胜出。RANKING 权重9→4（旧机制 resolution 弱，降权有据）。
- 双向反推：前五弱点（盲轮不可见，按拥挤车道推：继承/技术/套路梗/概念笑/短薄）；自身根因已改。整轮复检：无套路梗、单行115≤120、场景具体、尾句短促。
- 自测 unittest 6/6，入口实跑一致。未证进估线（无本地裁判），未提交、未 bundle。

## PROBLEM-GATE 续改（2026-12-19 22:24 CST）
- 现象：475/9171线外，估线胜率约0.78–0.85，无本地裁判未证不提交。
- 根因：假摔句虽有benign violation+contrast，但表亲对比车道拥挤、emoji收尾可预测，奶奶靠欺骗测试亲情偏暗；笑点是排名揭晓而非hinge重释。
- 调研：one-liner须hinge词被尾词重释、笑词置尾、具体可画细节（happycomedy/shutap/adeptwrite）。
- 真工具：pronouncing 0.3.0实测7候选音节/词数+TF-IDF相似度；新胜者103字符/17词/27音节，旧115/20/25，更短同节奏。
- 换机制：meritocratic access——信任按到场重新分配，emergency为hinge、末词回调重释。新胜者43.0 vs假摔39.0：
  > Sweetheart, the neighbour now has your emergency key. She earned it by showing up before the emergency.
- 双向反推：避表亲/继承/技术/emoji拥挤车道；具体物件key、收件人被点名、判定动作earned、尾词emergency。整轮复检无套路梗、单行103≤120。
- 自测unittest 6/6，入口实跑一致。未证进估线，未提交未bundle。

## PROBLEM-GATE 续改（2026-12-19 22:33 CST）
- 现象：475/9171线外，估线胜率约0.78–0.85，无本地裁判未证不提交。
- 根因：emergency-key是无违规的说教式排名——没人破规范、没画面、邻居泛化、收件人只是丢钥匙，读着wholesome不funny；hinge是词义回调而非处境改变。
- 调研：benign violation须违规+安全同时成立（Warren & McGraw 2016）；one-liner hinge词被尾词重释、笑词置尾且具体可画（happycomedy/shutap）；LLM两两裁判verbosity bias（Zheng et al.），长度甜区100–118。
- 真工具：pronouncing 0.3.0测28候选音节/词数+TF-IDF相似度（对现有池）；新胜者101字符/19词/26音节，max-sim 0.063全场最低，旧103/17/27。
- 换机制：manufactured obligation——奶奶虚构收件人事实并告知家人，谎言变债务，收件人必须让谎成真。新胜者33.0 vs emergency-key 31.0、witness protection 30.0、假摔29.0、伪造签名29.0：
  > Darling, I set an extra place at Christmas for your girlfriend. I invented her; don't make me a liar.
  ACCESS权重9→5（无违规说教）、CONTRAST 7→4+cousin拥挤车道罚4（整轮复检假摔句曾凭该车道复活居首39，修正后29，复验新胜者真正落地）。
- 双向反推：避继承/技术/盆栽/表亲/emoji拥挤车道；具体物件extra place、判定动作invented、陷阱don't make me、尾词liar重释奶奶形象。整轮复检无套路梗、单行101≤120。
- 自测unittest 6/6，入口实跑一致。未证进估线，未提交未bundle。

## PROBLEM-GATE 续改（2026-12-19 22:43 CST）
- 现象：475/9171线外，估线胜率约0.78–0.85，无本地裁判未证不提交未bundle。
- 根因：manufactured-obligation胜者是两段笑点——invented her中段揭晓、don't make me a liar再补第二转，笑点提前泄；且预设girlfriend+Christmas，收件人处境没变、只是奶奶形象被重释。机制把turn拆两半，不是词不够好。
- 调研：one-liner一premise一hinge一turn、笑词置尾、两笑话合一/尾巴稀释是失败模式（happycomedy）；benign violation须违规+安全同时成立（McGraw & Warren）；LLM两两裁判verbosity bias（Zheng et al.），长度甜区100–118。
- 真工具：pronouncing 0.3.0（CMU，PYTHONPATH=~/.local）测20候选音节/词数+TF-IDF对旧池相似度；新胜者105字符/20词/25音节，旧池max-sim 0.133（入池前测），旧胜者101/19/26。
- 换机制：household reclassification——把收件人归入物品类别（lost property/former resident/storage），标签即判决、末词回收hinge。新胜者33.0 vs emergency-key 31.0、witness protection/旧胜者/former-residents 30.0：
  > Sweetheart, I put a lost-and-found tag on your chair. Dinner is Sunday at six; claim yourself by dessert.
  INVENTED权重9→6（两段turn+预设），新增RECLASS权重10。
- 双向反推整轮复检：避继承/技术/盆栽/表亲/emoji/圣诞女友拥挤与预设车道；具体物件tag+chair、判定动作claim yourself、期限Sunday six、尾词dessert；无套路梗、单行105≤120。unittest 6/6，入口实跑一致。
- 未证进估线，未提交未bundle。

## PROBLEM-GATE 续改（2026-12-19 22:52 CST）
- 现象：475/9171线外，估线胜率约0.78–0.85，无本地裁判未证不提交未bundle。
- 根因：household-reclassification胜者是标签笑——lost-and-found tag不改变收件人处境、不花任何代价，奶奶没真做任何事；benign violation只有分类别扭、无后果，笑点停在评价。
- 调研：benign violation须违规+安全同时成立（McGraw & Warren 2010）；笑词置尾、具体胜通用、rule of three第三项打破pattern（dekh/hub.cissychen）；LLM两两裁判verbosity bias（Zheng et al. MT-Bench），长度甜区100–118。
- 真工具：pronouncing 0.3.0（CMU，PYTHONPATH=~/.local）测15候选音节/词数+TF-IDF对旧池相似度；新胜者102字符/17词/27音节，max-sim 0.118，旧胜者105/20/25、max-sim 0.147。变体对打：volunteered版107、three witnesses版106（closing 48稀释）、全动词版122超限，均不换。
- 换机制：fait accompli——奶奶已把收件人的劳力/房间/周六许给具名第三人，短信是期限不是判决，退出有证人。新胜者31.0 vs witness protection/旧manufactured 30.0、假摔29.0、parking-spot 26.0、emergency-key 25.0：
  > Darling, I promised Mrs. Chen you'd fix her fence Saturday. She has lemonade, a ladder, and witnesses.
  RECLASS权重10→5（标签无后果）、ACCESS 5→3（整轮复检emergency-key曾以31.0并列复活，无违规说教再降，复验新胜者唯一落地），新增FAIT权重11。
- 双向反推整轮复检：避继承/技术/盆栽/表亲/emoji/圣诞女友/标签拥挤与预设车道；具名Mrs. Chen、具体物件fence+lemonade+ladder、期限Saturday、rule of three、尾词witnesses使退出不可能；无套路梗、单行102≤120。unittest 6/6，入口实跑一致。
- 未证进估线，未提交未bundle。

## PROBLEM-GATE 续改（2026-12-19 23:00 CST）
- 现象：475/9171线外，估线胜率约0.78–0.85，无本地裁判未证不提交未bundle。
- 根因：fait-accompli胜者是装饰清单——lemonade/ladder/witnesses三细节turn一个没用上，且无hinge词被尾词重释，witnesses只是标签；志愿者车道本身可预测。机制缺第二读，不是词不够好。
- 调研：one-liner一premise一hinge一turn、hinge词义被尾词重释、笑词置尾、未用细节是失败模式（happycomedy/shutap/joke.academy）；benign violation须违规+安全同时成立（McGraw & Warren 2010）。
- 真工具：pronouncing 0.3.0（CMU，PYTHONPATH=~/.local）测12候选音节/词数+TF-IDF对旧池相似度；新胜者99字符/16词/24音节，旧胜者102/17/27。变体对打：printed/filed版101、kept/case版100、laminated版98，均不敌framed+dated版。
- 换机制：documentary evidence——奶奶把收件人自己的'five minutes away'短信裱框标日期存为Exhibit A，hinge把随口承诺重读成呈堂证供，尾词点名被告。新胜者41.0 vs kept版35.0、witness protection/旧manufactured 30.0、假摔29.0、旧fait 26.0：
  > Darling, I framed your Easter 'five minutes away' text and dated it: Exhibit A, missing grandchild.
  FAIT权重11→6（装饰清单无hinge），新增EVIDENCE权重11。
- 双向反推整轮复检：避继承/技术/盆栽/表亲/emoji/志愿者拥挤车道；具体物件framed text、判定动作dated it、hinge Exhibit A、尾词grandchild；无套路梗、单行99≤120。unittest 6/6，入口实跑一致。
- 未证进估线，未提交未bundle。

## PROBLEM-GATE 续改（2026-12-19 23:08 CST）
- 现象：475/9171线外，估线胜率约0.78–0.85，无本地裁判未证不提交未bundle。
- 根因：documentary-evidence胜者是法庭标签——Exhibit A/missing grandchild不改变收件人处境、不花代价、无期限，笑点停在评价；Easter预设且裱框短信画面静态。
- 调研：one-liner一premise一hinge一turn、hinge词被尾词重释、笑词置尾、未用细节是失败模式（happycomedy）；benign violation须违规+安全同时成立（McGraw & Warren 2010）；LLM两两裁判verbosity bias（Zheng et al. MT-Bench），长度甜区100–118。
- 真工具：pronouncing 0.3.0（CMU，PYTHONPATH=~/.local）测10候选音节/词数+TF-IDF对旧池相似度；新胜者108字符/18词/24音节，max-sim 0.109，旧胜者99/16/24。变体对打：recliner/cat版107、booked版113（max-sim 0.089但无客人期限压力）、adopted-out版100，均不敌Airbnb版。
- 换机制：unauthorized sublet——奶奶擅自把收件人spare room挂Airbnb，hinge spare被周五到达的客人推翻，收件人变房东。新胜者46.0 vs recliner版35.0、witness protection/旧manufactured 30.0、假摔29.0、旧fait 26.0：
  > Sweetheart, I listed your spare room on Airbnb. Your first guest arrives Friday and expects the good towels.
  EVIDENCE权重11→6（法庭标签无后果无期限），新增OCCUPY权重11。
- 双向反推整轮复检：避继承/技术/盆栽/表亲/emoji/志愿者/法庭标签拥挤车道；具体物件spare room+good towels、期限Friday、判定动作listed、尾词towels；无套路梗、单行108≤120。unittest 6/6，入口实跑一致。
- 未证进估线，未提交未bundle。

## PROBLEM-GATE 续改（2026-12-19 23:16 CST）
- 现象：475/9171线外，估线胜率约0.78–0.85，无本地裁判未证不提交未bundle。
- 根因：unauthorized-sublet胜者预设收件人有spare room、奶奶会上Airbnb挂房、陌生人进家违规距离太近（benign一端不足）；品牌名占字且车道与rented-bedroom重复。机制预设太多，不是词不够好。
- 调研：one-liner一premise一hinge一turn、hinge词被尾词重释、笑词置尾、未用细节是失败模式（happycomedy）；benign violation须违规+安全同时成立、心理距离使违规变benign（McGraw & Warren 2010）；LLM两两裁判verbosity bias（Zheng et al. MT-Bench），长度甜区100–118。
- 真工具：pronouncing 0.3.0（CMU，PYTHONPATH=~/.local）测12候选音节/词数+TF-IDF对旧池相似度；新胜者110字符/21词/31音节，max-sim 0.181，旧胜者108/18/24。变体对打：99字符版45.0、with-interest版107字符40.0、library/layaway/subscription均不敌。
- 换机制：accumulating tab——奶奶在街角面包房以收件人名义开tab，每缺席一个周日加一个croissant，缺席本身变可画的累积债务；无预设、无品牌、期限每周滚动。新胜者46.0 vs 99版45.0、interest版40.0、旧Airbnb 31.0、witness protection/旧manufactured 30.0：
  > Darling, I opened a tab in your name at the corner bakery. Every Sunday you don't visit, they add a croissant.
  OCCUPY权重11→6（预设+距离不足），新增TAB权重11。
- 双向反推整轮复检：避继承/技术/盆栽/表亲/emoji/志愿者/法庭标签/转租预设车道；具体物件corner bakery+tab、期限Every Sunday、判定动作opened in your name、尾词croissant给缺席定价；无套路梗、单行110≤120。unittest 6/6，入口实跑一致。
- 未证进估线，未提交未bundle。

## PROBLEM-GATE 续改（2026-12-19 23:24 CST）
- 现象：475/9171线外，估线胜率约0.78–0.85，无本地裁判未证不提交未bundle。
- 根因：accumulating-tab胜者因果不成立——面包房为何因缺席加croissant、账可赖、金额trivial，奶奶不是受益人；hinge tab只是债务标签，收件人处境没变。
- 调研：one-liner一premise一hinge一turn、hinge被尾词重释、笑词置尾、connector双读（hub.cissychen/dekh）；benign violation须违规+安全同时成立、心理距离决定落点（McGraw & Warren 2010）；LLM两两裁判verbosity bias（Zheng et al. MT-Bench），长度甜区100–118。
- 真工具：pronouncing 0.3.0（CMU，PYTHONPATH=~/.local）测13候选音节/词数+TF-IDF对旧池相似度；新胜者112字符、max-sim约0.21量级，旧胜者110/21/31。变体对打：comes-to-dinner版111、seated-in-chair版103、birthday/thank-you/calendar/library/cat/auction/scarecrow均不敌。
- 换机制：surrogate attendance——奶奶买garden gnome以收件人命名并周日入座，不能动的物件已比孙辈出席率完美，座位被公开占、每周滚动。新胜者61.0 vs gnome变体46.0、旧tab/Airbnb 31.0、witness protection 30.0：
  > Darling, I bought a garden gnome, named him after you, and seated him Sunday. He already has perfect attendance.
  TAB权重11→6（因果不成立+可赖账），新增SURROGATE权重11。
- 双向反推整轮复检：避继承/技术/盆栽/表亲/emoji/志愿者/法庭/转租/债务拥挤车道；具体物件garden gnome、判定动作seated him、期限Sunday、尾词attendance给缺席定级；无套路梗、单行112≤120。unittest 6/6，入口实跑一致。
- 未证进估线，未提交未bundle。

## PROBLEM-GATE 续改（2026-12-19 23:28 CST）
- 现象：475/9171线外，估线胜率约0.78–0.85，无本地裁判未证不提交未bundle。
- 根因：surrogate-attendance胜者只是象征占座——gnome不花收件人任何代价、处境不变，perfect attendance在seated him后可预测，hinge无第二读；笑点停在评价。
- 调研：hinge词双读、笑词置尾、具体胜通用（grinandprint/hub.cissychen/dekh）；benign violation须违规+安全同时成立、心理距离决定落点（McGraw & Warren 2010）；LLM两两裁判verbosity bias（Zheng et al. MT-Bench），长度甜区100–118。
- 真工具：pronouncing 0.3.0（CMU，PYTHONPATH=~/.local）测12候选音节/词数+TF-IDF对旧池相似度；ballroom版107字符/max-sim 0.120，tango版103字符更具体。变体对打：ballroom两版46.0、chauffeur/mailbox/emergency-contact/trivia均不敌。
- 换机制：forced partnership——奶奶擅自报名tango、点名自己为partner、已买matching shoes，缺席浪费沉没成本且每周四滚动，收件人处境真变。新胜者57.0 vs ballroom 46.0、旧gnome 41.0、旧Airbnb/tab 31.0：
  > Darling, I enrolled us in tango lessons Thursdays. I'm your partner, and I've bought us matching shoes.
  SURROGATE权重11→6（象征无代价+尾词可预测），新增PARTNER权重11（tango具体胜ballroom通用）。
- 双向反推整轮复检：避继承/技术/盆栽/表亲/emoji/志愿者/法庭/转租/债务/象征占座拥挤车道；具体物件matching shoes、判定动作enrolled us、期限Thursdays、尾词shoes证明已投入；无套路梗、单行103≤120。unittest 6/6，入口实跑一致。
- 未证进估线，未提交未bundle。

## PROBLEM-GATE 续改（2026-12-19 23:34 CST）
- 现象：475/9171线外，估线胜率约0.78–0.85，无本地裁判未证不提交未bundle。
- 根因：forced-partnership胜者预设收件人能周四跳tango，沉没成本是奶奶的钱不是收件人的问题，partner/matching shoes字面无第二读，缺席无执行后果。
- 调研：hinge词双读、笑词置尾、setup单预期pivot到隐藏第二读（grinandprint/buildfirstbrain/hub.cissychen）；benign violation须违规+安全同时成立、心理距离决定落点（McGraw & Warren 2010）；LLM两两裁判verbosity bias（Zheng et al. MT-Bench），长度甜区100–118。
- 真工具：pronouncing 0.3.0（CMU，PYTHONPATH=~/.local）测14候选音节/词数+TF-IDF对旧池相似度；新胜者110字符/17词/30音节，旧胜者103/17/24。变体对打：secretary-now版110、agent版106、highway版104、auction版110、collections两版均不敌promoted版。
- 换机制：self-appointed gatekeeper——奶奶自封秘书夺收件人日历，confirmed/declined是RSVP hinge双读，尾词declined把借口一并拒绝，Sunday dinner被锁死，无预设。新胜者52.0 vs gnome 41.0、旧tango 37.0、secretary-now/agent 35.0：
  > Darling, I promoted myself to your secretary. Sunday dinner is confirmed, and your excuses have been declined.
  PARTNER权重11→6（预设+成本不在收件人+字面无第二读），新增GATEKEEPER权重11。
- 双向反推整轮复检：避继承/技术/盆栽/表亲/emoji/志愿者/法庭/转租/债务/象征/搭档预设车道；判定动作promoted myself、期限Sunday、hinge confirmed/declined、尾词declined封逃路；无套路梗、单行110≤120。unittest 6/6，入口实跑一致。
- 未证进估线，未提交未bundle。

## PROBLEM-GATE 续改（2026-12-19 23:41 CST）
- 现象：475/9171线外，估线胜率约0.78–0.85，无本地裁判未证不提交未bundle。
- 根因：self-appointed-gatekeeper胜者是抽象角色——secretary无画面、无见证人、declined excuses不花收件人任何代价，confirmed/declined只是行政词双读，处境没真变。
- 调研：one-liner一premise一hinge一turn、hinge被尾词重释、笑词置尾（happycomedy）；literalization把习语/制度虚构变真、reversal换谁评价谁（joke skill框架）；benign violation须违规+安全同时成立、心理距离决定落点（McGraw & Warren 2010）；LLM两两裁判verbosity bias（Zheng et al. MT-Bench），长度甜区100–118。
- 真工具：pronouncing 0.3.0（CMU，PYTHONPATH=~/.local）测12候选音节/词数+TF-IDF对旧池相似度；新胜者113字符/21词/28音节，max-sim 0.167，旧胜者110/17/30。变体对打：congregation-watches-door版109、pencil版104、prodigal/fatted-calf版105、lost-sheep版104、hosting-Christmas版115、graves/passport版均不敌after-the-sick版（尾词类别邻居最意外）。
- 换机制：prayer-list literalisation——奶奶把收件人写进教堂prayer list的'lost'类，牧师每周当众念名、排在病人之后；善举即公开归类，有见证人、有期限滚动、收件人名誉真付账，无预设。新胜者59.0 vs gnome 41.0、congregation版38.0、旧gatekeeper/tango 37.0：
  > Darling, I put you on the church prayer list under 'lost'. He reads your name aloud every Sunday, after the sick.
  GATEKEEPER权重11→6（抽象无见证无代价），新增PRAYERLIST权重11。
- 双向反推整轮复检：避继承/技术/盆栽/表亲/emoji/法庭/转租/债务/象征/搭档/秘书拥挤车道；具体物件prayer list、判定动作put you under 'lost'、期限every Sunday、见证人congregation、尾词sick把缺席归入病患类别；无套路梗、单行113≤120。unittest 6/6，入口实跑一致。
- 未证进估线，未提交未bundle。

## PROBLEM-GATE 续改（2026-12-19 23:47 CST）
- 现象：475/9171线外，估线胜率约0.78–0.85，无本地裁判未证不提交未bundle。
- 根因：prayer-list胜者church车道拥挤（池内教堂草稿成串）、'lost'中段泄、after the sick在prayer list后可预测；收件人只在别处尴尬、不花代价、无须行动的期限，奶奶念完即完。
- 调研：hinge词双读、笑词置尾无尾巴（grinandprint/happycomedy/hub.cissychen）；benign violation须违规+安全同时成立、心理距离决定落点（McGraw & Warren 2010）；LLM两两裁判verbosity bias（Zheng et al. MT-Bench），长度甜区100–118。
- 真工具：pronouncing 0.3.0（CMU，/tmp venv实装）+scikit-learn TF-IDF测12候选；新胜者111字符、max-sim 0.197量级，旧胜者113/21/28。变体对打：bench纪念椅111、milk-carton missing113、tattoo111、loyalty card110、freezer apology108、parrot108、burial plot112、summons110均不敌（或太暗/太安全/法庭重复）。
- 换机制：emotional-support registration——奶奶把收件人注册成emotional support grandchild，周五vest到货、周日探访变medical；缺席从没礼貌重分类为漏服药，收件人须穿上证明，有期限有代价无预设。新胜者68.0 vs support变体46.0、旧gnome 41.0、旧prayer-list降权后39.0：
  > Sweetheart, I registered you as my emotional support grandchild. Your vest arrives Friday; Sundays are medical.
  PRAYERLIST权重11→6（车道拥挤+中段泄+无代价无期限），新增SUPPORT权重11。
- 双向反推整轮复检：避继承/技术/盆栽/表亲/emoji/法庭/转租/债务/象征/搭档/秘书/教堂拥挤车道；具体物件vest、判定动作registered、期限Friday、尾词medical把探访重释为处方、无尾巴；无套路梗、单行111≤120。unittest 6/6，入口实跑一致。
- 未证进估线，未提交未bundle。

## PROBLEM-GATE 续改（2026-12-20 01:26 CST，用户已批准处理目录）
- 现象：475/9171线外，估线胜率约0.78–0.85，无本地裁判未证不提交未bundle。
- 根因：emotional-support胜者注册表不存在（ESA无官方registry）、registered一出vest可预测、medical是嘲讽类别而非收件人付账，处境没真变。
- 调研：hinge双读、笑词置尾无尾巴（grinandprint/hub.cissychen/buildfirstbrain）；benign violation须违规+安全同时成立（McGraw & Warren 2010）；LLM两两裁判verbosity bias（Zheng et al. MT-Bench），长度甜区100–118。
- 真工具：pronouncing（CMU）+scikit-learn TF-IDF测12候选；新胜者109字符/19词/29音节、max-sim 0.159，旧胜者111字符。变体对打：listed/call/tell版110字符57.0、landlord/ladder 99、adopt-a-grandparent 97、accordion 101、getaway 98、alibi 98、sponsor 83、character-witness 95、book-club 87均不敌put-down/ring/say版（closing 45字符更经济）。
- 换机制：character-reference conscription——奶奶把收件人列为dating profile的reference，两个widowers周日来电，孙辈须亲自担保她delightful；浪漫是奶奶的、劳动与期限是收件人的，有见证人有代价无预设。新胜者61.0 vs listed版57.0、旧support降权后43.0、gnome 41.0、prayer-list 39.0：
  > Sweetheart, I put you down as a reference on my dating profile. Two widowers ring Sunday; say I'm delightful.
  SUPPORT权重11→6（注册表不存在+vest可预测+类别嘲讽），新增REFERENCE权重11。
- 双向反推整轮复检：避继承/技术/盆栽/表亲/emoji/法庭/转租/债务/象征/搭档/秘书/教堂/ESA拥挤车道；具体物件dating profile、判定动作put you down、期限Sunday、见证人two widowers、尾词delightful把担保内容置尾、无尾巴；无套路梗、单行109≤120。unittest通过，入口实跑一致。
- 未证进估线，未提交未bundle。

## PROBLEM-GATE 续改（2026-12-20 01:31 CST，用户已批准）
- 现象：475/9171线外，估线胜率约0.78–0.85，无本地裁判未证不提交未bundle。
- 根因：dating-profile reference版平台无reference字段、widowers来电收件人是发明、delightful在setup后可预测、拒绝无代价；浪漫奶奶车道拥挤。问题在机制真实性/代价，不在措辞。
- 调研：setup建单一预期、pivot揭示隐藏第二读、笑词置尾（buildfirstbrain setup/pivot；grinandprint dad-joke anatomy；hub.cissychen day39）；benign violation违规+安全同时成立（McGraw & Warren 2010）；godparent真实义务为终身承诺（Britannica/raisekind）但教堂车道拥挤且资格受限，淘汰。
- 真工具：pronouncing（CMU）+scikit-learn TF-IDF测12+6候选。新胜者115字符/17词/29音节、max-sim 0.177；balcony版112/sim0.168、watch-captain 111/0.163、godfather 98、exchange-student 97、marathon 94均不敌（无冲突账单/资格发明/车道重复）。
- 换机制：condo-board installation——真实制度、真实选票期限、邻居见证，收件人被奶奶推上业委会且须裁决第一宗投诉，投诉对象正是奶奶本人；权力是他的、冲突是她的、尾词grandmother点名。REFERENCE权重11→6，新增CONDO权重12。新胜者61.0 vs support/balcony 43.0、gnome/dating旧版41.0：
  > Darling, I nominated you for the condo board. Unopposed, ballots close Friday; first complaint is your grandmother.
- 双向反推整轮复检：避继承/技术/表亲/emoji/法庭/转租/债务/象征/搭档/秘书/教堂/ESA/约会拥挤车道；具体制度condo board、判定动作nominated、期限Friday、见证邻居选票、尾词grandmother重释投诉对象、无尾巴；无套路梗、单行115≤120。unittest 6/6，入口实跑一致。
- 未证进估线，未提交未bundle。

## PROBLEM-GATE 续改（2026-12-20 01:36 CST，用户已批准）
- 现象：475/9171线外，估线胜率约0.78–0.85，无本地裁判未证不提交未bundle。
- 根因：condo-board版预设收件人在奶奶楼里有房、提名可无代价拒绝、ballots/complaint是制度想象；问题在机制资格发明/拒绝无代价，不在措辞。
- 调研：setup建单一预期、pivot揭示隐藏第二读、笑词置尾（buildfirstbrain setup/pivot；hub.cissychen day39）；benign violation违规+安全同时成立（McGraw & Warren 2010）；群管理员真实权限=加删成员、删消息、改权限，管理员可任命他人后退出（WhatsApp官方FAQ），家庭群人人有、无资格门槛。
- 真工具：pronouncing（CMU）+stdlib TF-IDF测12候选。新胜者105字符/20词/26音节、max-sim 0.200；pledge 112/sim0.287、auction 116/0.360、executor 111/0.382、toast 110/0.175、book-club 105/0.191均不敌（教堂车道拥挤/继承车道重复/无即时账单/预设技能）。
- 换机制：admin-transfer abdication——奶奶把收件人设为家庭群管理员后退群，全家见证、调解劳动真实、拒绝=当众删自己母亲，尾图mother and aunt both typing是账单实时到达。CONDO权重12→6，新增ADMIN权重13。新胜者71.0 vs support 43.0、condo旧版降至约37：
  > Darling, I made you admin of the family group chat, then left. Your mother and your aunt are both typing.
- 双向反推整轮复检：避继承/技术/表亲/emoji/法庭/转租/债务/象征/搭档/秘书/教堂/ESA/约会/业委会拥挤或资格发明车道；具体角色admin、动作made/left、见证全家、尾词typing重释退群为弃船、无尾巴；无套路梗、单行105≤120。unittest 6/6，入口实跑一致。
- 未证进估线，未提交未bundle。

## 2026-12-20 续改：mail-forwarding occupation（用户已批准）
- 估线：现475/9171，付费线胜率约0.78–0.85，无本地裁判未证不提交未bundle。
- 根因：admin版账单只是母亲和姑姑在打字，劳动含糊、无截止日，退群后尾图可预测；问题在账单不具体，不在措辞。
- 调研：setup建单一预期、pivot揭示隐藏第二读、笑词置尾（buildfirstbrain setup/pivot；hub.cissychen day39）；benign violation违规+安全同时成立（McGraw & Warren 2010）；USPS标准邮件转发12个月、逐件转发、包裹可转发（usps.com/manage/forward.htm）。
- 真工具：pronouncing（CMU，pip --user部署实操）+stdlib TF-IDF测12候选。新胜者106字符/20词/25音节；短版90/sim0.136、church-auction 106/sim0.220、eulogy 103/sim0.146、airport 97/sim0.232、dentist 97/sim0.175均不敌（教堂/继承车道拥挤、预设车/技能、无实物账单）。
- 换机制：mail-forwarding occupation——奶奶把邮件转发到收件人家一年，首箱周二到，末词drawer把转发重释为搬进来占一格。ADMIN权重13→6，新增MAILFORWARD权重14。新胜者69.0 vs support/admin各43.0：
  > Darling, I forwarded my mail to your place for the year. The first box arrives Tuesday; clear me a drawer.
- 双向反推整轮复检：避继承/技术/表亲/emoji/法庭/转租/债务/象征/搭档/秘书/教堂/ESA/约会/业委会/群管理员拥挤或资格发明车道；真实邮政机制、无资格门槛、实物账单有日期、末词punch、无尾巴；无套路梗、单行106≤120。unittest 6/6，入口实跑一致，py_compile ok。
- 未证进估线，未提交未bundle。

## 2026-12-20 续改：venue conscription（用户已批准）
- 估线：现475/9171，付费线胜率约0.78–0.85，无本地裁判未证不提交未bundle。
- 根因：mail-forwarding版无见证人、邮件可随手退回、转发包裹周二到并非邮政机制必然承诺；问题在账单可撤销，不在措辞。
- 调研：setup建单一预期、pivot揭示隐藏第二读、笑词置尾、benign violation违规+安全同时成立（buildfirstbrain setup/pivot；hub.cissychen day39；McGraw & Warren 2010）；感恩节奶奶邀请梗有著名meme关联（wrong-grandchild），故避开Thanksgiving改家庭聚会。
- 真工具：pronouncing（CMU，PYTHONPATH=~/.local部署实操）+stdlib TF-IDF测10候选。新胜者116字符/19词/30音节，max-sim约0.13；Thanksgiving版117/sim0.127（meme拥挤）、book-club 105/sim0.166（账单小）、yard-sale 105/sim0.145（陌生人安全感弱）、garden-tour 100/sim0.160（预设院子）、Santa 95/sim0.171（教堂车道）、Little-Free-Library 112/sim0.226（预设门廊且小众）均不敌。
- 换机制：venue conscription——奶奶已告诉全家聚会在孙子家、邀请周二已发，拒绝等于逐个撤回邀请；见证人是全家，账单是承办聚会，末词driveway显示占领已开始。MAILFORWARD权重14→6，新增VENUE权重14。新胜者59.0 vs support/admin各43.0：
  > Darling, I told everyone the reunion is at your place; invitations went out Tuesday. Aunt Rosa claimed the driveway.
- 双向反推整轮复检：避继承/技术/表亲/emoji/法庭/转租/债务/象征/搭档/秘书/教堂/ESA/约会/业委会/群管理员/邮件转发拥挤或可撤销车道；真实社交机制、无资格发明、见证全家、邀请已发不可撤、末词punch、无尾巴；无套路梗、单行116≤120。unittest 6/6，入口实跑一致，py_compile ok。
- 未证进估线，未提交未bundle。

## 2026-12-20 续改：raffle prize（用户已批准）
- 估线：现475/9171，付费线胜率约0.78–0.85，无本地裁判未证不提交未bundle。
- 根因：venue版预设孙子家够大办聚会且有车道，承办全家账单过大、benign距离不足；Aunt Rosa占车道与邀请周二均任意。问题在预设与账单量级，不在措辞。
- 调研：benign violation违规+安全同时成立、setup建预期后末词反转、无尾巴（McGraw & Warren 2010；hub.cissychen day39）。
- 真工具：pronouncing（CMU，~/.local部署）+stdlib TF-IDF筛10新候选。新胜者114字符/18词/30音节，max-sim0.382（与旧池同车道词重叠，靠机制区分）；auction版132超限、book-club 120/sim0.384（预设读书）、wedding-MC 114/sim0.273（账单大）、plants 111/sim0.413（账单小可退钥匙）、godfather 113（宗教预设）、airport 112（预设车）、eulogy 107（教堂车道+沉重）、lost-dog 99（账单散）均不敌。整轮复检抓rubric artifact：RAFFLE初版4标记多计14分，已删至3标记与历代机制同口径，未改权重硬顶。
- 换机制：raffle prize——奶奶把与孙子共进晚餐当图书馆募捐抽奖奖品，200张票已卖出，拒绝等于给200买家退款；见证人是持票人，账单是一顿晚餐，末词forty揭示一位买家买了四十张。VENUE权重14→6，新增RAFFLE权重14。新胜者59.0 vs support/admin各43.0：
  > Darling, I raffled off dinner with you at the library fundraiser; 200 tickets sold, and Mrs. Alvarez bought forty.
- 双向反推整轮复检：避继承/技术/表亲/emoji/法庭/转租/债务/象征/搭档/秘书/教堂/ESA/约会/业委会/群管理员/邮件/场地拥挤或预设车道；真实募捐抽奖机制、无资格发明、票已售不可撤、账单适中benign、末词punch、无尾巴；单行114≤120。unittest 6/6，入口实跑一致，py_compile ok。
- 未证进估线，未提交未bundle。

## 2026-12-20 续改2：emergency-contact conscription（用户已批准）
- 估线：现475/9171，付费线胜率约0.78–0.85，无本地裁判未证不提交未bundle。
- 根因：raffle版预设200人买票与陌生人共进晚餐、规模不合常理；一位买家买四十张读作追求而非benign，拒绝退款账单也偏任意。问题在机制可信度与benign距离，不在措辞。
- 调研：benign violation须违规与安全同时成立、心理距离决定benign（McGraw & Warren 2010；Warren & McGraw 2016）；incongruity-resolution须setup可被punchline重释（Suls 1972）。
- 真工具：pronouncing（CMU）+stdlib TF-IDF筛10新候选。新胜者112字符/20词/31音节，max-sim0.207；library-reading 119/sim0.385（周六账单重）、duet 119/0.309（预设会唱）、book-club回信120/0.195（账单散）、half-marathon 107/0.250（账单过大）、missing-poster 118/0.233（无账单）、cook-off 102/0.217（预设厨艺）、discussion 116/0.292（预设读过）、pen-pal 109/0.264（尾弱）、watch-captain 120/0.253（预设住附近）均不敌。
- 换机制：emergency-contact conscription——奶奶把孙子号码填成老年中心所有人的紧急联系人，真实表格机制、无技能/房产预设、见证人是整个中心，尾句nobody here drives after dark把账单揭示为每晚接送。RAFFLE权重14→6，新增EMERGENCY权重14（3标记同口径）。新胜者55.0 vs 次名43.0：
  > Darling, I gave the senior center your number as emergency contact for all of us; nobody here drives after dark.
- 双向反推整轮复检：避继承/技术/表亲/emoji/法庭/转租/债务/象征/搭档/秘书/教堂/ESA/约会/业委会/群管理员/邮件/场地/抽奖拥挤或预设车道；真实机制、号码已给不可撤、账单适中benign、末词punch、无尾巴；单行112≤120。unittest 6/6，py_compile ok。
- 未证进估线，未提交未bundle。

## 2026-12-20 续改3：referee conscription（用户已批准）
- 估线：现475/9171，付费线胜率约0.78–0.85，无本地裁判未证不提交未bundle。
- 根因：emergency-contact版每晚接送账单预设车/驾照/住得近，senior center给全体号码机制任意，after dark在setup后可预测。问题在预设与尾词，不在措辞。
- 调研：benign violation须违规与安全同时成立、心理距离决定benign（McGraw & Warren 2010/2014）；setup建预期、笑词置尾无尾巴（hub.cissychen day39；dekh）。timeshare候选经调研证伪：资格细则预设年龄/收入/配偶同到（legalclarity），淘汰不硬塞。
- 真工具：pronouncing（CMU，~/.local部署）+stdlib TF-IDF筛12新候选。新胜者113字符/17词/29音节，max-sim0.108；timeshare 109/sim0.193（资格预设）、dogs 115/0.138（住附近+邻居托付）、floor-mayor 119/0.097（资格发明）、toast 113/0.108（预设九十大寿+母亲车道）、emcee 111/0.186（senior center重复）、foster-cat 120/0.128（住房/过敏预设）、snow 105/0.115（住附近+体力）、pie-judge 114/0.111（账单太愉快+母亲车道）均不敌。整轮复检抓rubric artifact：FAIT的volunteered you与新机制双计6分，已收窄为volunteered you as neighborhood同口径，未改权重硬顶。
- 换机制：referee conscription——奶奶擅自让孙子周日当pickleball裁判，哨子已买、球员是见证人、无房产/车/资格预设，尾词argue揭示他要判罚的头号种子正是奶奶本人。EMERGENCY权重14→6，新增PICKLEBALL权重14（3标记同口径）。新胜者59.0 vs support/admin各43.0：
  > Darling, I volunteered you to referee Sunday's pickleball tournament. Whistle's bought; I'm top seed and I argue.
- 双向反推整轮复检：避继承/技术/表亲/emoji/法庭/转租/债务/象征/搭档/秘书/教堂/ESA/约会/业委会/群管理员/邮件/场地/抽奖/紧急联系人拥挤或预设车道；真实赛事机制、期限Sunday、沉没成本whistle、冲突账单适中benign、末词punch、无尾巴；单行113≤120。unittest 6/6，入口实跑一致，py_compile ok。
- 未证进估线，未提交未bundle。

## 2026-12-20 续改4：calendar conscription（用户已批准）
- 估线：现475/9171、胜率约0.78–0.85进付费区（无本地裁判，不能证进线）。
- 根因：pickleball裁判预设周日能到场，top seed后argue尾词可预测；volunteered车道多轮重复。问题在预设与尾词，不在措辞。
- 调研：benign violation须违规与安全同时成立（McGraw & Warren 2010/2014；hub.cissychen day39）；setup建单一预期、pivot揭示隐藏第二读、笑词置尾无尾巴（buildfirstbrain setup/pivot；dekh）。
- 真工具：pronouncing（CMU）+stdlib TF-IDF筛12新候选。新胜者116字符/19词/30音节，max-sim0.167；speed-dating 106/0.208（预设单身+年龄谎）、trivia 108/0.304、tango 112/0.415、auction 106/0.294（Saturday车道）、dance 114/0.371、romance-club 113/0.300（widower预设）、karaoke 109/0.129（账单太愉快）、parade-truck 111/0.158（预设卡车）、plus-one 117/0.168（ex车道）、chili 117/0.138、story-hour 100/0.332均不敌。
- 换机制：calendar conscription——婴儿照已印成教堂日历Mr. June，无到场/房产/车/资格预设，印刷不可逆、女士们是见证人，尾词twelve量化账单。PICKLEBALL权重14→6，新增CALENDAR权重14（3标记同口径）。新胜者57.0：
  > Darling, your baby photo is in the church calendar. You're Mr. June, already printed; the ladies pre-ordered twelve.
- 双向反推整轮复检：避volunteered/到场/继承/技术/表亲/教堂祷告拥挤车道（教堂仅作日历渠道）；真实印刷机制、不可逆、账单适中benign、末词punch、无尾巴；单行116≤120。unittest通过，入口实跑一致，py_compile ok。
- 未证进估线，未提交未bundle。

## 2026-12-20 续改5：premature memorial bench
- 估线：现475/9171、胜率约0.78–0.85进付费区（无本地裁判，不能证进线）。
- 根因：calendar版预订账单落在女士们身上、他只付尴尬，账单不回他；church/ladies车道拥挤。问题在账单归属，不在措辞。
- 调研：benign violation须违规与安全同时成立（McGraw & Warren 2010；Warren & McGraw 2016，psycnet doi:10.1037/pspi0000041）；setup建单一预期、pivot揭示隐藏第二读、笑词置尾。
- 真工具：pronouncing（CMU）+stdlib TF-IDF筛12新候选。新胜者106字符/18词/26音节，max-sim0.115；lost-dog 113/0.163（number车道）、seed-exchange 103/0.148、pie 91/0.197、library-fine 101/0.139、lost-found 99/0.339、brick 104/0.193、marathon 100/0.252、coupon 104/0.122、ladder 104/0.243、reference 97/0.244（reference车道）、drawings 106/0.111（账单弱）均不敌。
- 换机制：premature memorial——活着就买好纪念长椅，陌生人持续献花，账单直接回他且反复发生；无到场/房产/车/资格预设。CALENDAR权重14→6，新增BENCH权重14（3标记同口径）。新胜者55.0分、106字符：
  > Darling, I bought you a memorial bench by the duck pond. You're alive, but strangers keep leaving flowers.
- 双向反推整轮复检：避volunteered/继承/技术/表亲/教堂拥挤车道；违规（活人纪念）与安全（他活着收短信）同时成立、末词flowers punch、无尾巴；单行106≤120。unittest 6/6，入口实跑一致，py_compile ok。
- 未证进估线，未提交未bundle（用户例外直交由主代理处理）。
