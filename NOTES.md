# grandma-one-liner NOTES

## 状态
- 现排名 475/9171，线外；估付费线胜率约 0.78–0.85，无本地裁判、不能证进估线。
- 用户已批准处理本目录；本轮为入口重写，胜者句不变，未改 README/LICENSE/.makefun。

## 胜者句（106 字符，单行 ≤120）
> Darling, I bought you a memorial bench by the duck pond. You're alive, but strangers keep leaving flowers.

## 机制（premature memorial）
活着就买好纪念长椅，陌生人持续献花：账单直接回他、公开且反复；无到场/房产/车/资格预设。违规（活人纪念）与安全（他活着收短信）同时成立（benign violation, McGraw & Warren），末词 flowers punch、无尾巴。

## 为何淘汰历代机制
继承梯/表亲排名车道拥挤；技术反杀像密码警告；虚构义务中段泄；标签类（lost-and-found、Exhibit A）不花代价；转租/场地/抽奖预设房间、房子、200 买家；祈祷名单/约会 reference 只在别处尴尬无账单；业委会预设房产；群管理员账单只是两人打字；邮件转发可退回；紧急联系人/裁判预设车或周日到场；教堂日历婴儿照账单落在预订的女士们身上。

## 评分尺
`main.py` 保留 rival 池与同口径 yardstick：各 lane 按泄漏原因降权（6.0），仅 bench lane 全权重 14.0×3 标记；voice/stakes/twist 小额加分，cliché 重罚，100–118 字符甜区加分，>120/多行/空直接 -inf。新增 `ranked()`/`explain()` 使胜出边距与逐 lane 得分可核，及两条 late rival（library brick、sponsored duck）压测尺子，胜者仍凭结构胜出非硬塞。

## 自测
- `python3 main.py`（ENTRY_OUTPUT 指 scratch）输出与 CHOSEN 一致。
- `python3 -m unittest test_main`：见 commit 前实跑结果。
