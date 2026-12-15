<!-- Source: stephenturner/skill-deslop (MIT) -->
# rhetoric-repair — 论证框架与修辞格

本技能的对象是句子的**装置**：它用一个什么框架把话说出来（翻案、范围、问答、喻体、标签、类比、能动）。装置拆掉后，事实、数字、主张强度都必须原样留下。

## 拥有 / 不拥有

**拥有**

- 翻案腔全家族：不是…而是 / 并非…而是 / 不在于…而在于 / 与其说…不如说 / 看似…实则 / 表面…实际 / 你以为…其实 / 答案恰恰相反；not just X but Y / the real X is Y / X isn't the problem, Y is / stops being X and starts being Y
- 否定罗列：不是 A。不是 B。是 C。 / Not a bug. Not a feature. A design flaw.
- 假范围：from X to Y 两端不同尺度；从大爆炸到宇宙网
- 设问自答与舞台式提问：The result? Devastating. / 结果呢？惨不忍睹。
- 句内三段式与排比（**偏好，不删**）
- 理想化职业喻体：像一位智慧的导师 / a tireless junior reviewer
- 死喻：同一个喻体在全文反复出现
- 生造概念标签：supervision paradox / 校准鸿沟 / XX 陷阱
- 历史类比堆叠、虚假能动（false agency）：投诉变成了修复 / the data tells us

**不拥有**

| 对象 | 去哪里 |
|---|---|
| 比喻是否贴切、例子是否凑数、对比是否有说服力 | **拒绝**（语义判断，契约 §拒绝判断） |
| 句内句法：从句、名词化、轻动词、被动 | [sentence-syntax-repair.md](sentence-syntax-repair.md) |
| 相邻句同构、句间同头排比 | [sentence-chain-repair.md](sentence-chain-repair.md) |
| **段首零回指** | [paragraph-opening-repair.md](paragraph-opening-repair.md)（不是本技能） |
| 破折号、冒号、分句碎片 | [punctuation-discipline.md](punctuation-discipline.md) |
| 主张强度、hedge、归属 vs 判断 | `claim-calibration` |
| 作者姿态：防御腔、审计腔、聊天腔 | `stance-and-posture-repair` |
| 语体与词汇场 | `register-conversion` |

**两条最容易越界的边界**

- 设问：本技能只拆"提问 + 舞台揭晓"这个框架。真问句、反问、问句小标题不是痕迹（见规则 3），删了更不像人写。
- 破折号：舞台式揭晓常伴随破折号，但字符本身归 [punctuation-discipline.md](punctuation-discipline.md)；两个技能不要对同一处各改一遍。

## 契约

- 先加载 `academic-writing-standards` (`references/text-edit-contract.md`)。白名单、信息守恒、结构冻结、最小改动、不确定则保留、不虚构声音逐条照办。
- 修辞版信息守恒：拆掉装置后，装置承载的两个命题都必须还在。"不是 A 而是 B"拆完只剩 B 时，A 只能作为原文**没有论证过**的伪命题消失；A 若是原文给出的事实，必须保留。
- 只改装置所在的最小跨度（句首框架、问句与答案的句界）。需要重写从句才能拆时，停下交 [sentence-syntax-repair.md](sentence-syntax-repair.md)。
- 同一段落反复出现同一装置时，只改最典型的一处，其余报告；不整段重排。
- 拆装置不得把作者的让步、限定或 hedge 改成断言；强度有变就退回 `claim-calibration`。
- 不评价语义：喻体恰当与否、类比是否成立、例子够不够，一律不判断、不据此改写。

## 规则

### 1. 翻案腔全家族 [validated 3.4×]

**触发**：不是…而是 / 并非…而是 / 不在于…而在于 / 与其说…不如说 / 看似…实则 / 表面…实际 / 不是 A，是 B / 不是 A。而是 B / 你以为…其实 / 回头才发现 / 说到底 / 答案恰恰相反 / A 不重要，重要的是 B；not just X but Y / not X, but Y / X isn't the problem, Y is / The answer isn't X. It's Y / It feels like X. It's actually Y / Not because X. Because Y. / 否定罗列（不是 A。不是 B。是 C。）。

**改法**：直接从正面下判断，先给判断，再给依据。被否定的伪命题若原文从未论证过，删掉它，不替换成新的对立面。

**不改**：文章确实用材料走过了"误解→修正"的过程（有文献或数据支撑的自我修正），且不套固定句式；对话与引文。实测 0.73 / 0.22 每千字。

> ❌ 真正的壁垒不是技术，而是认知。
> ✅ 真正的壁垒是认知。

> ❌ 这不是一个工具的问题，而是一个思维方式的问题。
> ✅ 这是思维方式的问题。

> ❌ It's not just a faster database; it's a different way to query.
> ✅ It is a faster database, and it changes how you query.

### 2. 假范围 [consensus]

**触发**：from X to Y / 从…到…，两端不在同一尺度或不是同一维度（从大爆炸的奇点到宇宙网、从创新到文化转型）；三连 from A to B to C。

**改法**：若是清单，就按清单写；若确有连续谱，写谱系的两端与中段。只重组原文已有的项，不换项、不补项。

**不改**：真实数值范围（370–1000）；同一尺度的两端（从 0 到 1）；字面空间范围；引文。

> ❌ 本书从大爆炸的奇点一路讲到宇宙网，从恒星的生死讲到暗物质。
> ✅ 本书讲大爆炸的奇点、宇宙网、恒星的一生和暗物质。

### 3. 设问自答与舞台式提问 [preference]

**触发**：问句后紧跟一个短语或短句当答案，且答案可直接并入陈述——The result? Devastating. / The worst part? Nobody saw it coming. / 结果呢？惨不忍睹。 / 最糟的是什么？没人预料到。

**改法**：把问答并成一句陈述，删掉提问这个舞台动作。

**不改（重要）**：中文语料里自问自答 0.13 / 0.13（1.03×，三次测量方向都翻转），正文问句 0.10 / 1.83（0.05×，人类多用 17 倍）。**真问句、反问、问句小标题都不是痕迹，禁止以"像 AI"为由删除**；删掉真问句会让文本更不像人写。英文侧这一条只是可读性偏好，不是判别。

**不改（第二条）**：若问题只是破折号或冒号，交 [punctuation-discipline.md](punctuation-discipline.md)；本技能只处理"提问—揭晓"这个框架。

### 4. 句内三段式与排比 [preference]（0.61× / 0.84×）

**触发**：一句话里三项并列（A、B、C；更 X、更 Y、更 Z），或同头两部分排比。

**改法**：**默认不改。** 句内同构排比实测 0.61×，同头两部分 0.84×——人类用得比模型多。三项并列不是痕迹，删项或合并会删信息。只有用户明确要求"更紧凑"，且三项纯装饰、合并后不丢信息时，才可在该请求范围内合并。

**不改**：清单、法规条目、操作步骤、术语枚举；任何"恰好三项"的内容句；用户没要求紧凑时的装饰性三项。

> ✅ 提升效率，降低成本，优化体验。（原样保留，不因三项而合并）

### 5. 理想化职业喻体 [validated 7.3×]

**触发**："像 / 相当于 + 一个 / 一位 + 职业角色"（导师、秘书、助手、顾问、管家、审查员、实习生、教练），且带褒义修饰（智慧的、全能的、永不疲倦的），或后接"不仅…更…"。带此类修饰时 12.6×。

**改法**：换成它实际做了什么（只用原文已有的机制描述），或改用具体的人当喻体。

**不改**：比喻本身不是痕迹（0.42×，人类用比喻是 AI 的 2.4 倍；比喻独立成段 8 倍）；具体的人当喻体；文学体裁；喻体带来正文没给的理解（删掉会漏信息）则保留。是否贴切不判断。

> ❌ 它就像一位智慧的导师，不仅传授结论，更传授看待世界的多元视角。
> ✅ 它不只给结论，也讲看待问题的不同角度。

### 6. 死喻 [consensus]

**触发**：同一喻体或喻词在全文反复出现（"墙与门"通篇、ecosystem 每个自然段一次、"基座"每节都有）。

**改法**：留最有效的一处，其余换成字面表达；不新增解释，不换一个新喻体。

**不改**：已词汇化的词（"生态""赛道""底层逻辑"是行话不是喻体，其词汇场归 `register-conversion`）；文学体裁的有意复现；中文比喻总量本身不改（0.42×，人类更多）。

### 7. 生造概念标签 [consensus]

**触发**：抽象问题名词粘在领域词后——supervision paradox / acceleration trap / workload creep / calibration divide / autonomy vacuum；中文：XX 悖论、XX 陷阱、XX 赤字、XX 倒挂、XX 真空——且首次出现未定义。

**改法**：首次出现处给定义（用原文已有的说明），或直接写平实描述。同一篇出现三个以上标签时按审查项报告，不逐个删。

**不改**：领域内已有定义、可引用的术语；作者自创但已给定义与操作化的构念（那是术语，不是修辞）；引文。

> ❌ 这构成了所谓的"校准鸿沟"：模型报告的置信度与实际正确率不一致。
> ✅ 模型报告的置信度与实际正确率不一致。

### 8. 历史类比堆叠 [consensus]

**触发**：三个以上"某某也没做 X"的短句连排，或 Take A… Or consider B… C followed… 式例子串，每个例子只有一句、没有分析。

**改法**：选一个例子展开（只用原文已有的分析），其余压成一句并列。每个名字与它的宾语都承担信息、压缩会丢掉对应关系时**不合并**：改为报告"三个浅例连排、无分析"，由作者补分析或决定删哪一个。

**不改**：单个例子；例子之间确有时间或因果推进的叙事；原文只有一个例子且已展开。

> ❌ 苹果没做 Uber。Facebook 没做 Spotify。Google 没做 Airbnb。三次都一样。
> ✅ 三次都一样：苹果没做 Uber，Facebook 没做 Spotify，Google 没做 Airbnb。
>
> 上式只是重排，不是修法。真正的修法是让其中一个例子展开，其余保留为一句并列；压缩必须以不丢对应关系为前提。

### 9. 虚假能动 [consensus]

**触发**：无生命物做人类动词——投诉变成了修复 / 数据告诉我们 / 决策浮现出来 / 文化转向了 / 市场奖励了；the data tells us / the decision emerges / the culture shifts / a bet lives or dies。

**改法**：点名施动的人或机构（原文已有时）；原文没有施动者时，写成"没有人…"或保留原句，并报告"施动者缺失"，不替作者指定一个人。

**不改**：制度性、术语化的表达（"法律要求""市场出清""系统重试"）；拟人作为文学手法；契约不改清单里的"抽象名词配具体动词"（0.70×，`[do-not-touch]`）。

> ❌ 团队看了留存曲线，数据告诉他们用户在流失。
> ✅ 团队看了留存曲线，从里面看出用户在流失。

## 流程

1. 判语言与语域；引文、对话、文学体裁先划出去。
2. 只找**装置**：句首否定框架、范围框架、问句加揭晓、喻体标记、标签构词、例子串、无生命主语加人类动词。记位置。
3. 对每处问三问：装置拆掉后命题还在吗？会删事实吗？拆完是否变成断言（强度变了）？任一为否，不动。
4. 只改该处的最小跨度；同段同款装置只改一处，其余报告。
5. 连带出的句法问题（从句、名词化）不在此修，转 [sentence-syntax-repair.md](sentence-syntax-repair.md)；连带出的字符问题转 [punctuation-discipline.md](punctuation-discipline.md)。
6. 过自检，返回全文，不叙述 diff。

## 自检

- [ ] 每处改动能指到规则 1–9 中的某一条？指不到的撤销。
- [ ] 拆掉框架后，A 与 B 两个命题是否都还在（或 A 确为原文未论证的伪命题）？
- [ ] 是否把否定改成肯定时顺手加重了主张？→ 退回 `claim-calibration`。
- [ ] 有没有评价"这个比喻不贴切""这个例子是凑数"？有就撤销。
- [ ] 三项并列是否因"三段式"被删项或合并？有就恢复。
- [ ] 真问句、反问、问句小标题是否被当舞台装置删了？
- [ ] 破折号、冒号是否被当成本技能的对象改了？
- [ ] 文学体裁与引文是否被按规则改了？
- [ ] 改后每个实词能否在原文指出出处？

## 相邻技能

- 先读 `academic-writing-standards` (`references/text-edit-contract.md`)；任务级编排与证据在 `de-ai-tone`。
- 框架里的词面（空转词、夸张词）：[lexicon-deflation.md](lexicon-deflation.md)；句内句法：[sentence-syntax-repair.md](sentence-syntax-repair.md)；句间同构：[sentence-chain-repair.md](sentence-chain-repair.md)。
- 段首：[paragraph-opening-repair.md](paragraph-opening-repair.md)；标题与列表：[heading-and-list-hygiene.md](heading-and-list-hygiene.md)；字符层：[punctuation-discipline.md](punctuation-discipline.md)。
- 主张强度：`claim-calibration`；姿态：`stance-and-posture-repair`；语体：`register-conversion`。

## 来源

- 翻案腔、理想化喻体、句内三段式、设问自答的倍率与触发措辞：`de-ai-tone/references/rules-zh.md` 规则 1、7 与「不作为改写理由」；倍率见 `de-ai-tone/references/research-method.md`（3.4×、7.3×、0.61× / 0.84×、1.03×、0.05×）。上游 lieflat-less-ai-tone，MIT。
- 英文框架清单：`原 writing-anti-ai 英文目录（已按对象拆分；许可见 de-ai-tone/NOTICE.md §2）` §4.1、§4.2、§4.3、§4.4、§4.7、§4.11、§4.12、§4.13、§5.2。该文件合并自已归档的 `writing-anti-ai`，英文材料来自 Wikipedia《Signs of AI writing》（CC BY-SA 4.0）、skill-deslop（MIT）、stop-slop、tropes.fyi（署名）；衍生文本沿用 CC BY-SA 4.0。
- 并行条款、拒绝判断清单与不改清单：`academic-writing-standards` (`references/text-edit-contract.md`)（MIT）。
- 正文为重新撰写；中文例子沿用 `de-ai-tone/references/rules-zh.md` 的示范（MIT）或按其形态改写，未逐字复制来源段落。
