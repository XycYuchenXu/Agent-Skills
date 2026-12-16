---
name: de-ai-tone
description: '去AI味/降AI率/白名单 Remove AI flavor, 7 primitives prose, diction, syntax, punctuation · AI痕迹评分/句链/标题与列表/段首/翻译腔/名词化/AIGC/标点滥用/空洞套话'
license: MIT
tags:
- TextEditing
- AntiAI
- Composition
- Evidence
- Corpus
---
# de-ai-tone — 去 AI 味的编排与证据

**适用范围** 去 AI 味的编排层与证据库：判断命中哪个文本基元、按什么顺序执行、如何验收。持有 629 篇 / 283 万字中文对照语料、逐字白名单、三个计量脚本与能力边界；不承诺任何 AIGC 检测分数。规则本身分散在十个基元技能里，本技能只做路由、编排与证据。触发词：去AI味, 降AI率, 降低AIGC, 降AIGC, 去除AI痕迹, 改成人话, 去机器味, AI味, 模板感, 翻译腔, 翻案腔, 破折号滥用, 冒号滥用, 句句同构, 段...

细分任务按需选读（下文的适用条件优先）　[AI痕迹评分/AIGC](references/detection-scoring-zh.md) · [标题与列表](references/primitives/heading-and-list-hygiene.md) · [段首](references/primitives/paragraph-opening-repair.md) · [句链](references/primitives/sentence-chain-repair.md) · [名词化](references/primitives/sentence-syntax-repair.md) · [翻译腔](references/rules-zh.md) · [标点滥用](references/primitives/punctuation-discipline.md) · [空洞套话](references/primitives/lexicon-deflation.md)

本技能不定义改写规则。规则按**文本对象**拆在十个基元技能里；本技能负责四件事：**判断该调用哪些基元、以什么顺序、怎样验收、证据是什么**。

## 拥有 / 不拥有

**拥有**
- 任务级入口：当用户说"去 AI 味""降 AI 率""这段像机器写的"时，决定调用哪些基元
- 中文白名单正文 `references/rules-zh.md`（上游逐字，语料证据的锚点）
- 研究方法、倍率、六次测量失误、局限（`references/research-method.md`、`references/RESEARCH.md`）
- 审查层（`references/detection-scoring-zh.md`）与计量脚本（`scripts/`）
- 能力边界：不承诺检测分数，不提供绕过检测的方法

**不拥有**（直接加载对应基元）
| 对象 | 基元 |
|---|---|
| 词、搭配 | [references/primitives/lexicon-deflation.md](references/primitives/lexicon-deflation.md) |
| 句式框架、修辞格 | [references/primitives/rhetoric-repair.md](references/primitives/rhetoric-repair.md) |
| 句内句法 | [references/primitives/sentence-syntax-repair.md](references/primitives/sentence-syntax-repair.md) |
| 相邻句关系 | [references/primitives/sentence-chain-repair.md](references/primitives/sentence-chain-repair.md) |
| 标点、排版记号 | [references/primitives/punctuation-discipline.md](references/primitives/punctuation-discipline.md) |
| 段首、段落单位 | [references/primitives/paragraph-opening-repair.md](references/primitives/paragraph-opening-repair.md) |
| 标题、列表 | [references/primitives/heading-and-list-hygiene.md](references/primitives/heading-and-list-hygiene.md) |
| 作者姿态 | `stance-and-posture-repair` |
| 主张与证据 | `claim-calibration` |
| 语域转换 | `register-conversion` |

## 契约

先遵循 `academic-writing-standards` 中的编辑契约（白名单、信息守恒、结构冻结、最小改动、不确定则保留、不虚构声音）。**去 AI 味不是重写，是在白名单内做最小修正。**

## 三种模式

| 模式 | 用户说 | 输出 |
|---|---|---|
| **rewrite**（默认） | 去AI味 / 降AI率 / 改成人话 | 完整改写文本 + 未改清单（可选） |
| **audit** | 看看有没有 AI 味 / 检查 / 打个分 | 命中清单（规则 + 位置），**不改文字** |
| **measure** | 统计频次 / 复现研究 / 语料对比 | 脚本输出 + 读法说明 |

## 组合：症状 → 基元

按用户指出的症状（或你自己诊断出的症状）选基元。一次只处理命中的对象，不整篇过一遍所有规则。

| 症状 | 基元 | 该基元做什么 |
|---|---|---|
| 词不对：AI 词、宣传形容词、空洞宏大词、模糊归因、清嗓、起手式 | `de-ai-tone` | 换成信息量相当的中性表达，或点名来源 |
| 框架不对："不是 A 而是 B"、假范围、设问自答、理想化喻体、生造概念 | `de-ai-tone` | 直接给判断，去掉舞台装置 |
| 句子别扭：过长定语、"当…时"、话题壳、名词化、轻动词、被动 | `de-ai-tone` | 还原动词、拆前置修饰、按语域决定被动 |
| 句子连读像填表：连续同构、同头排比、句长过匀 | `de-ai-tone` | 打散其中一句的骨架（句长本身不改） |
| 标点扎眼：破折号、提示性冒号、顿号三连、分号拼接、粗体 | `de-ai-tone` | 换成句号、逗号、括号或分句 |
| 段首突兀：没有回指、连接词起段、一点稀释 | `de-ai-tone` | 补"这/那/其"，直接陈述，拆掉重复 |
| 标题列表像模板：一、二、三、内联标题、列表外套、空转句 | `de-ai-tone` | 删编号，把列表还原成散文 |
| 语气不对：审计腔、防御腔、自我批评、开发者腔、承诺腔 | `stance-and-posture-repair` | 直接推进主张，保留必要限定 |
| 话说太满或太怂：SOTA、first、solve、hedge 叠三层 | `claim-calibration` | 让主张强度等于证据强度 |
| 语体不对：要改成小红书/知乎/学术/文学 | `register-conversion` | 换语域，不换事实 |

**组合原则**
1. 先判语言与语域（契约的适用性表），再选基元。
2. 同一处命中多条时，按"对象从大到小"处理：姿态 → 段落 → 句子 → 词 → 标点。改完不叠加。
3. 基元之间不互相调用；编排只在本技能这一层发生。
4. 语体转换不在此列：先按本技能去 AI 味，再转语体，最后复查（转语体会把破折号、提示性冒号、翻案腔带回来）。

## 中文白名单基线

`references/rules-zh.md` 是上游 `lieflat-less-ai-tone` 的 `SKILL.md` 正文，逐字保留（仅顶部来源注释：一行注释加一个空行）。它同时是三样东西：

1. **证据记录**：11 条有效规则 + 15 条被推翻的常识，每条都有倍率与豁免条件。
2. **触发标记的权威措辞**：基元技能里的中文触发范围以它为准；有歧义时回到这里。
3. **"不作为改写理由"硬约束**：那份负面清单与规则正文同等效力。

执行仍由基元技能完成。不要在基元之外另造规则；不要把本文件当作"照单全改"的清单。

## 英文适用

英文规则已按对象分到各基元，标签为 `[consensus]`（文献共识）或 `[preference]`（可读性偏好）。**中文倍率不得迁移到英文**：那套数字只描述中文语料。英文里破折号预算、一句一意等属于可读性，不是 AI 判别。

## 证据与局限

- 语料：629 篇 / 2,826,972 汉字 / 95,551 句 / 45,721 段；300 篇由 5 个模型各 60 篇受控生成，329 篇人类公开文章。
- 倍率方向：AI ÷ 人类；≥2.0 收录，<0.8 反向亦不可删。
- 语料因版权不入库，**数字不可第三方核验**；可复算的是切分、分母、阈值与正则（`scripts/`）。
- 正则近似形态而非语义；语义判断（比喻是否贴切、例子是否凑数、问句是否必要）本套技能**拒绝**写成规则。
- 数字有时效：模型持续向人类文风收敛。

所以：频率描述的是语料，**不能判定单篇**。不要用本技能推断"这篇是不是 AI 写的"。

## 流程（rewrite）

1. 加载 `academic-writing-standards`，锁定结构。
2. 判语言、语域、是否有风格参考（有则先读，冲突时风格文档优先）。
3. 诊断：只找**可定位的触发标记**，列成清单（哪一句、哪个对象）。
4. 按"对象从大到小"调用基元，逐条最小改动。
5. 用 `references/detection-scoring-zh.md` 复查触发标记（只用标记层，不用统计层）。
6. 跑契约的自检；返回全文。

## 审查模式

不改文字，只输出清单：

```
命中 3 处：
1. 翻案腔 — 「不是技术，而是对场景的理解」（rhetoric-repair）
2. 破折号 — 「留住用户——其实用户只在乎」（punctuation-discipline）
3. 段首零回指 — 「值得注意的是，留存曲线……」（paragraph-opening-repair）
未命中但常被误判：句长参差、被动句、设问句（见契约的不改清单）
```

审查的价值之一是**能说出哪些不用改**。不要输出 0–100 分，不要把它当概率。

## 计量模式

```bash
python3 scripts/compare-human-ai.py --human <dir...> --ai <dir...>
python3 scripts/check-structure.py   --human <dir...> --ai <dir...>
python3 scripts/check-translationese.py <dir...>
```

脚本约定、编号差异与 0/0 假象见 `scripts/README.md`；比率方向见 `references/research-method.md` §9。

## 验收

- 每处改动能否指到某个基元的一条触发标记？
- 是否只改了最小范围，未命中句是否逐字保留？
- 结构、限定词、主张强度是否未变？
- 输出里每个实词能否在原文指出出处？
- 有没有把"不改清单"里的特征当作问题改掉？
- 是否没有承诺任何检测分数？

## 相邻技能

- 契约：`academic-writing-standards`
- 基元：见上表
- 学术润色与忠实度：`academic-writing-standards`
- 投稿前审查：`pre-submission-reviewer`

## 来源

规则与脚本来自 [lieflat-less-ai-tone](https://github.com/larashero3-dotcom/lieflat-less-ai-tone)（MIT）；正文逐字保留于 `references/rules-zh.md`。英文目录合并自本库原 `writing-anti-ai`（Wikipedia *Signs of AI writing* CC BY-SA、skill-deslop、stop-slop、tropes.fyi）与 `humanize-chinese`（MIT Non-Commercial，见 `NOTICE.md`）。本版把原 `anti-ai-tone` 的单体拆为"基元 + 编排"，规则内容未删减，只改变了归属。
