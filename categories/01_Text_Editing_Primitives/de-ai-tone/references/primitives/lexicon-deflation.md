<!-- Source: stephenturner/skill-deslop (MIT) -->
# lexicon-deflation — 词、固定搭配、词组的去膨胀

本技能只改**词面**：一个词、一个固定搭配、一个模板短语。句子结构、句式框架、论证方式、主张强度都不在它的改动范围内。

## 拥有 / 不拥有

**拥有**

- AI 词表：delve / tapestry / underscore / testament / leverage / intricate / pivotal；赋能 / 闭环 / 抓手 / 沉淀 / 迭代
- 宣传性形容词与借来的声望：vibrant / breathtaking / groundbreaking / 卓越 / 遥遥领先 / 颠覆性
- 空洞宏大词与模板句式：随着…不断发展 / in today's landscape / 作为…重要组成部分 / plays a crucial role in
- 模糊归因的"点名或删除"决策：Experts believe / 观察者指出 / 业内普遍认为
- 填充语与清嗓：It is important to note that / It is worth noting / 值得注意的是
- 起手式：说白了 / 说穿了 / 先说结论
- 回避系动词（copula avoidance）：serves as → is；刻意换词（elegant variation）：同一对象三个名字
- 禁用词表：innovation / performance 夸张词、inflated-claim 词表——**只取词面**
- 空转式收尾：The future looks bright / exciting times lie ahead / 未来可期

**不拥有**

| 对象 | 去哪里 |
|---|---|
| 句式框架、修辞格（不是…而是、假范围、喻体） | [rhetoric-repair.md](rhetoric-repair.md) |
| 句内句法（名词化、轻动词、被动、翻译腔五种） | [sentence-syntax-repair.md](sentence-syntax-repair.md) |
| 相邻句同构、同头排比 | [sentence-chain-repair.md](sentence-chain-repair.md) |
| 冒号、破折号、粗体等字符层 | [punctuation-discipline.md](punctuation-discipline.md) |
| 段首零回指（含段首的"值得注意的是"） | [paragraph-opening-repair.md](paragraph-opening-repair.md) |
| 主张强度：first / SOTA / proves 是否成立、hedge 叠几层 | `claim-calibration` |
| 聊天痕迹、防御腔、自我批评 | `stance-and-posture-repair` |
| 语体与词汇场 | `register-conversion` |

**两条最容易越界的边界**

- 模糊归因：删掉"专家认为"或点名来源，是词面决策；点名之后这句话的主张撑不撑得住，归 `claim-calibration`。
- 禁用词表：词在不在表上是本技能的事；把 "proves" 降成 "suggests" 会改变主张强度，降不降由 `claim-calibration` 定，本技能不擅自降级。

## 契约

- 先加载 `academic-writing-standards` (`references/text-edit-contract.md`)。白名单、信息守恒、结构冻结、最小改动、不确定则保留、不虚构声音这六条逐条照办。
- 只替换词与最小搭配，不动语序、句界、主被动、从句结构。需要动结构时停下，交 [sentence-syntax-repair.md](sentence-syntax-repair.md)。
- 删形容词不补事实：删掉"卓越的"之后，不得顺手补一句具体成绩或数字。
- 词是否合法先看语域：术语、法规固定表达、引文、文学体裁里的同一个词可能不改（`[register-dependent]`）。
- 一处命中只改该词；同句有多个候选词时逐条处理，不合并成一次"整体润色"。

## 规则

### 1. AI 词表 [consensus]

**触发**：delve / tapestry / underscore / testament / leverage / intricate / pivotal / showcase / robust / streamline / harness / paradigm / synergy；中文：赋能、闭环、抓手、沉淀、迭代、打通、对齐、反哺。判断标准是**扎堆**与"更平实的词说同一件事"，不是单词一出现就改。

**改法**：换成意思相同的日常词；同段出现三个以上同类词时，先处理最空的那个（delve → look at，utilize / leverage / harness → use，robust / streamline → strong / simplify，nuanced → complex）。

**不改**：术语性用法（robust estimator、ecosystem 作生态学概念）；作者自己的行话且已在文中定义。中文黑话未进 629 篇语料计量，只作检查项，不按倍率执行。

### 2. 宣传性形容词与借来的声望 [consensus]

**触发**：vibrant / breathtaking / groundbreaking（比喻义）/ renowned / nestled / in the heart of / boasts；中文：卓越、遥遥领先、颠覆性、极致、完美。借来的声望指堆一排媒体名、粉丝数、头衔，却不给一个可核对的判断。

**改法**：删评价性修饰，留下名词与动词。声望清单只去掉"权威""大量"这类评价词；要把不含任何可核对信息的整句删掉，属于删事实，先报告、由作者确认。

**不改**：引文里他人的原话；地名与机构名里的固定修饰；文学体裁。

> ❌ 我们提出了一种卓越的、颠覆性的方法。
> ✅ 我们提出了一种方法。

### 3. 空洞宏大词与模板句式 [consensus]

**触发**：随着…的不断发展 / 在当今数字化时代 / 作为…的重要组成部分 / 发挥着重要作用 / 具有十分重要的意义；in today's fast-paced world / plays a crucial role in / is an integral part of / marks a pivotal moment / reflects a broader trend / setting the stage for。

**改法**：删掉模板壳，从主语和动词直接开始。"发挥重要作用"若后文已说明作用就删；后文没说就保留——删了会丢信息。

**不改**：公文、政策文本里承担体例功能的固定表述（"现将…通知如下"）；原文确实交代时代背景且后文据此论证。

> ❌ 随着人工智能技术的不断发展，教育领域正经历深刻变革。
> ✅ 人工智能技术正在改变教育。

### 4. 模糊归因 [consensus]

**触发**：Experts believe / researchers have shown / observers have cited / industry reports suggest / 专家认为 / 研究表明 / 观察者指出 / 业内普遍认为，且没有点名。

**改法**：二选一——点名（作者、年份、机构、报告名），或删掉归因从句、只留可核实的内容。点名所需信息原文没有时，删归因框架，不补来源。

**不改**：真引文（有出处、有引号）；常识性事实。这条不因语域放宽：在学术稿件里它是引用缺陷，不是风格问题。

### 5. 填充语与清嗓 [consensus]

**触发**：It is important to note that / It is worth noting / Notably / In order to / Due to the fact that / At its core；中文：值得注意的是、需要指出的是、众所周知、毋庸置疑。

**改法**：删提示语，把内容直接写成主句；in order to → to；due to the fact that → because；it is important to note that → 删，直接给发现。

**边界**：段首的"值得注意的是"若同时缺回指，归 [paragraph-opening-repair.md](paragraph-opening-repair.md)（那里补"这"）；本技能只删句中或句首**不丢信息**的纯填充语。两处只做一次。

**不改**：引文与公文套语里的同类表达；句首连接词作路标的问题归 [sentence-syntax-repair.md](sentence-syntax-repair.md)，本技能不处理。

### 6. 起手式 [validated 3.2×]

**触发**：说白了 / 说穿了 / 先说结论 / 直说吧 / 讲真 / 老实说；英文对应 Here's the thing / Let me be clear / The truth is。

**改法**：删掉起手式，直接给判断。实测 0.025 / 0.008 每千字，3.2 倍，人类侧稳定偏低。

**不改**：对话、访谈、口述稿里的口语（那里是声音，不是痕迹）；引文。

> ❌ 说白了，这个项目没有足够的预算。
> ✅ 这个项目预算不足。

### 7. 回避系动词与刻意换词 [consensus]

**触发（英文）**：serves as / stands as / marks / represents / boasts / features / offers，而意思是 is / has。
**触发（中文）**：同一对象在同一段里被叫成三个名字（模型→框架→方案→体系），或为了不重复而换同义词。

**改法**：serves as → is；features / boasts / offers → has。只有某物真的在"充当某种功能"时才留 serves as。中文选一个名字，重复它——语料里人类重复全称更多（0.50×），换词不是"更自然"，是增加歧义。

**不改**：中文"扮演…角色"（0.02/千字，低于收录门槛，`[do-not-touch]`）；术语的必要变体（首次全称、后文缩写）；文学体裁的避复。

> ❌ Gallery 825 serves as LAAA's exhibition space; it features four spaces and boasts over 3,000 square feet.
> ✅ Gallery 825 is LAAA's exhibition space; it has four separate spaces and over 3,000 square feet.

### 8. 禁用词表：夸张与过度声称的词面 [consensus]

两个来源合一，只取词表本身：

- innovation / performance 夸张：innovative, pioneering, revolutionary, transformative; superior, surpass, excel, remarkable, unprecedented, SOTA, breakthrough；中文：卓越、首次、唯一、最高、完美、碾压、遥遥领先、颠覆性、最优。
- 高频虚高词：encompass, differentiate, reveal, underscore, exhibit superior capability, exceed, pave the way for, highlight the potential of; notably, yet, yielding, at its essence; profound challenges, stems from; rigid, impede。

**改法**：先停下核实词所指的事实在不在文中。在，就换成等强度的具体动词（propose / introduce / design / present / show / demonstrate / report / observe）；不在，删词，不补事实。

**不改**：数据确实支持的强词（有对照、有 scope 的 SOTA 是正确用法）；proves → suggests、first → "to our knowledge, the first" 属于强度变更，交 `claim-calibration`。

**边界**：同一词命中三次以上按审查项报告（该阈值来自投稿前审查），不是"见词就删"。

### 9. 概括词盖住已有具体值 [validated 2.8× 反向]

**触发**：显著提升 / 大幅增长 / 明显改善 / 效率的提升 / 大量 / 众多 / 若干，而同段或相邻段已经写着对应的数字、时间或对象。数字密度 6.34 / 17.92，人类多 2.8 倍——这是反向差异：材料稀薄是整篇底色，但补材料不允许。

**改法**：把**原文已有**的具体值提到概括词的位置。原文没有具体值，只恢复动词，不编数字。

**不改**：原文确实只有概括、没有材料时（不能补，也不能因"太抽象"删句）；"完成了对…的优化"这类名词化壳归 [sentence-syntax-repair.md](sentence-syntax-repair.md)，本技能只管概括词本身。

> ❌ 新系统实现了效率的提升。处理时间从两小时缩短到四十分钟。
> ✅ 新系统把处理时间从两小时缩短到四十分钟。

### 10. 空转式收尾 [consensus]

**触发**：The future looks bright / exciting times lie ahead / a major step in the right direction；中文：未来可期、前景广阔、大有可为、必将发挥更大作用。

**改法**：删掉收尾，让上一句的具体事实结束全文；删后若没有结尾，保留原文（不确定则保留）。

**不改**：最后一句本身是具体计划或结论（"明年再开两家店"）；政策文本里承担体例功能的展望段。

> ❌ 该项目已完成三期试验，未来可期。
> ✅ 该项目已完成三期试验。

## 流程

1. 判语言、语域、有无风格参考（契约的适用性表）。术语、引文、文学体裁先划出去。
2. 只扫词面：按规则 1–10 的清单找**可定位的词或短语**，记下位置与候选规则。
3. 三选一：删 / 换 / 点名。依据是删掉后信息是否减少（外延测试），不是"读起来是否更高级"。
4. 只改词与最小搭配，句法原样；改完该句的主张强度不得变化，变了就回退。
5. 跨对象命中（框架、句法、主张、姿态）记下来交给对应基元，不在本技能里顺手改。
6. 过自检，返回全文，不叙述 diff。

## 自检

- [ ] 每处改动能指到规则 1–10 中的某一条？指不到的撤销。
- [ ] 删掉的形容词是否带走了信息（数字、范围、限定、对象）？
- [ ] 换上的词是否改变了主张强度？改变了就退回 `claim-calibration`。
- [ ] 有没有顺手改语序、句界、主被动、从句？
- [ ] 术语、法规固定表达、引文、文学体裁是否被当宣传词删了？
- [ ] 是否因为"像 AI"删了清单外的词（白名单）？
- [ ] 原文已有的具体数字是否还被"显著提升"盖着（规则 9）？
- [ ] 有没有为了"更像人"补口语词、虚词或细节？
- [ ] 段首的"值得注意的是"是否与 [paragraph-opening-repair.md](paragraph-opening-repair.md) 重复处理？

## 相邻技能

- 先读 `academic-writing-standards` (`references/text-edit-contract.md`)；任务级编排与证据在 `de-ai-tone`。
- 框架与修辞：[rhetoric-repair.md](rhetoric-repair.md)；句内句法：[sentence-syntax-repair.md](sentence-syntax-repair.md)；相邻句：[sentence-chain-repair.md](sentence-chain-repair.md)。
- 标点：[punctuation-discipline.md](punctuation-discipline.md)；段首：[paragraph-opening-repair.md](paragraph-opening-repair.md)；标题与列表：[heading-and-list-hygiene.md](heading-and-list-hygiene.md)。
- 主张强度：`claim-calibration`；姿态：`stance-and-posture-repair`；语体：`register-conversion`。
- 词表的上游：`pre-submission-reviewer`（投稿前审查）、`academic-writing-standards`（润色）。

## 来源

- 中文倍率与触发措辞：`de-ai-tone/references/rules-zh.md`（上游 lieflat-less-ai-tone，MIT；629 篇 / 283 万字语料）。起手式 3.2×、概括词 2.8× 反向、重复全称 0.50×、"扮演…角色" 0.02/千字均出自同一份语料研究（`de-ai-tone/references/research-method.md`）。
- 英文词表与短语清单：`原 writing-anti-ai 英文目录（已按对象拆分；许可见 de-ai-tone/NOTICE.md §2）` §2、§3、§7。该文件合并自已归档的 `writing-anti-ai`，其英文材料来自 Wikipedia《Signs of AI writing》（CC BY-SA 4.0）、skill-deslop（MIT）、stop-slop、tropes.fyi（署名）；衍生文本沿用 CC BY-SA 4.0。
- 夸张词表：`pre-submission-reviewer/references/forbidden-patterns.md` §2（CC-BY-4.0）；`paper-polish/references/ai-tone-guardrails.md` 的 inflated-claim wordlist 词面部分（CC-BY-NC-SA-4.0）。只取词表，未取这两份文件的改写规则。
- 并行条款、不改清单与拒绝判断：`academic-writing-standards` (`references/text-edit-contract.md`)（MIT）。
- 正文为重新撰写；例子沿用 `de-ai-tone/references/rules-zh.md` 的示范或按其形态改写，未逐字复制来源段落。
