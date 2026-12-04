---
name: claim-calibration
description: 'Calibrate claims against actual evidence: single hedging, strong-medium-weak verb ladder, scope qualifiers, attribution, and reporting thin evidence without overclaiming (first/SOTA/solve). Triggers: claim strength, hedge, 主张强度, 过度声称, 强度校准.'
description_zh: 让主张强度等于证据强度：hedge 只留一层、过度声称集合（first / SOTA / solve / comprehensive / extensive）、强中弱动词阶梯、范围限定与局限落点、归属与作者判断之别、对先前工作的公道，以及材料稀薄时报告而非补写。目标是"证据允许的最强"，不是更强也不是更弱。触发词：主张强度, 过度声称, 说得太满, 说得太怂, hedge 叠加, 限定词, 适用范围, 局限, 归属, 研究表明, ...
license: MIT
tags:
- TextEditing
- Claims
- Evidence
- Calibration
- AntiAI
---
# claim-calibration — 主张与证据的关系

本技能只看一件事：这句话的强度，文内给出的证据撑不撑得住。撑不住要降，撑得住却被削弱要升；升降都必须指得出文内依据。

## 拥有 / 不拥有

**拥有**

- 强度装置：hedge 一次为限（叠三层是填充）；过度声称集合 first / SOTA / solve / comprehensive / extensive 与中文对应
- 强 / 中 / 弱动词阶梯（show… / suggest… / may reflect…）
- 范围限定：on this dataset、in this cohort、under these assumptions 的留与删
- 局限：科学性决定去留，落点决定它约束哪一句
- 归属 vs 判断：谁说的，改前改后必须是同一个人
- 材料稀薄：报告，不补
- 对先前工作的公道：不靠贬低他人抬高自己

**不拥有**

| 对象 | 去哪里 |
|---|---|
| 宣传性形容词与夸张词表的**词面**（groundbreaking、卓越） | `lexicon-deflation` |
| 防御腔、过度 caveat 的姿态、以局限开段 | `stance-and-posture-repair` |
| 翻案腔、假范围等框架 | `rhetoric-repair` |
| 名词化、被动、从句 | `sentence-syntax-repair` |
| 数据是否可信、统计是否做对、实验设计 | 数据分析与同行评议，不在本套技能内 |
| 章节语体切换 | `register-conversion`；章节惯例见 `academic-writing-standards` |

**与 lexicon-deflation 的边界（必读）**：它换的是词（groundbreaking → 具体动词），本技能判断的是**这个词背后的主张是否被证据允许**。顺序是先定强度、再换词，同一个 hit 只改一次。本技能不改词表，也不得建议"补一条证据"来保住强词——补证据是作者的事。

## 契约

- 先加载 `text-edit-contract`。本技能是**唯一被允许改变主张强度**的基元：契约要求保留限定词，这条在此让位于"强度必须匹配证据"。但改变必须由文中已有的证据描述支撑，且必须报告，不静默。
- 只动情态词、动词、范围限定与声称范围；不新增数据、引文、实验、机制解释（`academic-writing-standards` 的 never fabricate 同样适用）。
- 不凭外部知识判证据强弱：只看文内给出的设计、样本、对照与统计描述；也不评价数据本身可不可信、统计做得对不对。文内没写的证据按规则 8 处理。
- 一次只调到证据允许的那一档；不确定时保留原强度，并在报告里写明。
- 章节语域先判：Results 陈述观察、Discussion 解释并 hedge、Abstract 是全文缩影；同一强度在不同章节的合法性不同（`[register-dependent]`）。

## 规则

### 1. 强度 = 证据允许的最强，不强也不弱 [consensus]

**触发**：两种反向错法都要抓。(a) 证据只说相关，句子说因果或普遍；(b) 证据是直接测量，句子却用"或许""似乎""可能"层层退让。

**改法**：先定证据档（规则 4），再把主张调到该档。过强降档；过弱升档，升档必须有文内证据，不靠语气。

**不改**：作者明确写出的假设、推测、未来工作（本来就该弱）；引文里的强度。

> ❌ 在这项单队列观察中，X 与 Y 相关，这证明 X 导致 Y。
> ✅ 在这项单队列观察中，X 与 Y 相关，这与 X 导致 Y 一致。

> ❌ 我们直接测量了处理时间，结果似乎可能表明新系统更快。
> ✅ 我们直接测量了处理时间，新系统更快。

### 2. hedge 一次，不叠三层 [consensus]

**触发**：一句里两个以上情态或推测标记叠加——could potentially possibly / may might / 或许可能 / 似乎、可能、大概连用。

**改法**：留信息量最大的那一个（通常是第一个），其余删掉，句子其余部分不动。

**不改（关键）**：携带**范围**的 hedge 不许删——"在 2019 年之前收集的样本中""在该假设下""就本队列而言"不是语气，是适用条件；删了就是把有界结论变成全局结论（契约的信息守恒）。中文语料未单列 hedge 倍率，本条是编辑共识加契约条款，不是实测。

> ❌ 该政策可能会对结果产生一定影响，或许存在某种关联。
> ✅ 该政策可能与结果相关。

### 3. 过度声称集合 [consensus]

**触发**：first（未经核对的首次）、state-of-the-art / SOTA（无基准、无条件）、solve（解决）、comprehensive / extensive（全面 / 广泛）、best / superior / unprecedented；中文：首次、唯一、最优、全面、充分、碾压。

**改法**：三选一。(a) 有文内依据就**限定**到依据上（"在两个基准上""在本队列中"）；(b) 无依据就删掉该声称，或换成不超出证据的表述（improve on / perform competitively / address）；(c) 判断不了就保留原句并报告。

**不改**：有对照、有基准、有 scope 的 SOTA 是正确用法；"to our knowledge, the first" 只在作者确认查过时使用——编辑不能替作者确认。

> ❌ 我们进行了全面的实验，充分验证了方法的有效性。
> ✅ 我们进行了实验，验证了方法的有效性。

> ❌ This is the first system to solve the problem.
> ✅ This system addresses the problem.

### 4. 强 / 中 / 弱动词阶梯 [consensus]

**触发**：动词与设计不匹配。强：show / demonstrate / establish / reveal / identify（表明、证实、确立、揭示）；中：suggest / indicate / be consistent with / point to（提示、说明、与……一致、指向）；弱：may reflect / appears to / could arise from（可能反映、似乎、或源于）。

**改法**：按文内设计选档——随机对照、重复、大效应 → 强；观察、一致但非识别 → 中；单队列、机制假设 → 弱。上移一档必须有文内证据，下移一档必须有文内局限。

**不改**：术语动词（identify 在识别策略里是技术含义）；引文原动词；博客、评论语域可按语体放宽（`[register-dependent]`）。

> ❌ 在这项观察性研究中，结果证明 X 与 Y 相关。
> ✅ 在这项观察性研究中，结果提示 X 与 Y 相关。

### 5. 范围与限定：该留的留、该删的删 [consensus]

**触发**：范围标记——on this dataset / in this cohort / under these assumptions / for the studied range / 在……条件下 / 就本文数据而言；以及把有界结论写成全局结论的句子。

**改法**：删掉范围标记后，主张是否越出证据覆盖的范围？越出→保留（必要时挪到主张旁边）；不越出、纯套话→可删（"现实更复杂""不能保证所有情况"）。

**不改**：改变识别、统计假设或推断效力的限定（契约的不改清单）；作者写下的样本、条件、前提。

> ❌ 我们在中文和英文语料上验证了该结论；该结论适用于所有语言。
> ✅ 我们在中文和英文语料上验证了该结论。

### 6. 局限：科学性决定去留，落点决定它约束谁 [consensus]

**触发**：(a) 局限被写成对整篇的否定（"样本量小，因此结果没有意义"）；(b) 同一个局限在每节重复；(c) 局限与它约束的主张隔了好几段。

**改法**：把局限缩到它真正影响的那一面（外推、识别、推断），用"结论的可推广性受限于……"这类写法；放在它约束的那句主张旁边；不重复。

**不改**：真正改变范围、识别或推断效力的局限必须留（契约）。**以局限开段、道歉式自我批评**是姿态问题，归 `stance-and-posture-repair`，不在本技能。

> ❌ 本研究的样本量较小，因此结果没有任何意义。
> ✅ 本研究的样本量较小，结论的可推广性受限。

### 7. 归属 vs 判断：谁说的，别改错人 [consensus]

**触发**：(a) 把"研究表明 / Zhang et al. 发现"改写成"笔者认为 / 我们认为"；(b) 反过来，把作者自己的判断包装成"研究表明"；(c) 没有出处的"研究表明"（词面归 `lexicon-deflation`，归属判断归本技能）。

**改法**：保持归属不变。归属方在文内被点名 → 保留名字；只在文献表里 → 保留"已有研究"并报告缺引；作者自己的判断 → 就写成作者判断，不借他人之口。

**不改**：综述段里合法的"多项研究一致表明"（后文确实列了这几项）；引文内的第一人称。

> ❌ 笔者认为，Zhang et al. (2023) 发现该方法更稳。（编辑把归属改掉了）
> ✅ Zhang et al. (2023) 发现该方法更稳。

### 8. 材料稀薄：报告，不补 [consensus]

**触发**：主张需要的证据在文内不存在——无数据、无对照、无引文、无方法描述，或只有形容词级别的支撑（"效果显著"）。

**改法**：不写数据、不造引文、不补实验。能删的声称按规则 3 删；删完论证会塌的，保留原句，在交付文本后附一行报告："此处缺 X，需作者补"。强度默认降到文内证据允许的档（通常只能到"提出 / 描述"）。

**不改**：作者已声明为推测或未来工作的句子；政策、立场文本里不需要证据的价值判断。

### 9. 对先前工作的公道 [consensus]

**触发**：no one has studied / completely unknown / previous methods all fail / 已有方法全部失败 / 鲜有人研究——把他人写成稻草人来抬高自己。

**改法**：把"他们失败"改成"他们没处理哪一件具体的事"；用"Although previous studies showed X, their performance under Y remains unclear"的结构，X 与 Y 都取自原文。

**不改**：有引文支撑的具体局限陈述；确实无人研究的空白（要有检索依据，编辑不替作者断言"无人"）。

> ❌ 以往研究全部失败，未能处理跨域迁移。
> ✅ 以往研究未处理跨域迁移。

## 流程

1. 读 `text-edit-contract`，锁定结构。
2. 判章节与语域（Results / Discussion / Abstract / 博客），定该章的强度基线。
3. 找主张句：每个可检验的判断，配它同段或引文里的证据句；配不上的标"稀薄"。
4. 定档：强 / 中 / 弱 / 无（规则 4 的判据）。
5. 调四件东西：动词、情态、范围、声称范围；只调到匹配档，一次到位，并查归属：这句话是谁的判断，改前改后必须同一个人。
6. 材料稀薄 → 规则 8，报告不补。
7. 过自检，输出全文，并附"强度变更清单"（哪一句、从哪档到哪档、依据是文中哪句证据）。这是本技能唯一必须解释 diff 的场合。

## 自检

- [ ] 每处强度改动能否指出文内依据句？指不出就退回原强度并报告；且只改了强度，没有新增数据、引文、机制。
- [ ] hedge 是否只剩一层？留下的这层是否携带范围（携带就不能删）？
- [ ] 有没有把直接测量的结果改成"可能 / 似乎"（underclaim）？
- [ ] first / SOTA / solve / comprehensive / extensive 是否限定到依据上，或删掉？
- [ ] 归属是否原样保留？有没有把"研究表明"改成"笔者认为"或反过来？
- [ ] 局限是否缩到它真正影响的那一面，并放在约束的主张旁边？
- [ ] 强度变更清单是否写全（哪句、哪档、依据）？

## 相邻技能

- 先读 `text-edit-contract`；任务级编排与证据在 `de-ai-tone`。
- 词面：`lexicon-deflation`——它换词，本技能定强度；先强度，后换词。
- 姿态：`stance-and-posture-repair`——防御腔、过度 caveat、以局限开段。
- 框架与句法：`rhetoric-repair`（翻案腔常伴随强度翻转）、`sentence-syntax-repair`（名词化掩盖施动者与强度）。
- 语域与章节惯例：`register-conversion`、`academic-writing-standards`。
- 上游：`pre-submission-reviewer`（overclaim 清单）、`academic-writing-standards`（非防御写作）。

## 来源

- 强度校准、never fabricate、忠于作者原意、对先前工作公道：`paper-polish/SKILL.md` 的 §Calibration、§Never fabricate content、§Be fair to prior work；强 / 中 / 弱动词阶梯与局限、差距的措辞：`paper-polish/references/academic-phrasebank.md`（两者 CC-BY-NC-SA-4.0）。
- inflated-claim wordlist 的**语义半**（该不该软化、往哪软化）：`paper-polish/references/ai-tone-guardrails.md`（CC-BY-NC-SA-4.0）；词面清单在 `lexicon-deflation`。
- 不过度声称、不系统性弱化、caveat 的保留判据、局限的位置：`academic-writing-standards/SKILL.md` §Scientific Claims and Non-Defensive Writing（本库文件，未标单独 licence）。
- overclaim 模式（SOTA / comprehensive / extensive / solve / first）：`pre-submission-reviewer/references/forbidden-patterns.md` §4（CC-BY-4.0）。
- 边界、信息守恒与不改清单：`text-edit-contract`（MIT）。
- 中文侧：629 篇语料未单列 hedge 倍率，本技能不引用中文倍率。
- 正文重新撰写；例子为说明性构造，未复制来源段落。
