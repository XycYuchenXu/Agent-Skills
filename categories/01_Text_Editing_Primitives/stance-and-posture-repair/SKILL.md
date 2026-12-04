---
name: stance-and-posture-repair
description: 'Remove audit, defensive, self-critical, commentary, developer, and commitment voices while preserving numbers, definitions, null results, and scope conditions. Triggers: 去审计, 审计味, 防御性写作, 自我批评, audit voice, defensive writing.'
description_zh: 作者姿态层，适用于任何文本：去除审计腔、防御性写作、自我批评、评论腔、开发者腔与承诺腔，保留所有数字、定义、可复现事实、强制声明、零结果与设定报告值的范围条件。六种声音：审计腔（locked/frozen/hashed/verified/post hoc、门禁）、防御腔（does not establish/should not be read as/we do not claim/为完整起见）、自我批评（could not be...
license: MIT
tags:
- TextEditing
- Posture
- Voice
- Evidence
---
# stance-and-posture-repair — 作者姿态层

本技能的对象是**作者姿态**：文本把自己放在什么位置——向读者报告，还是向想象中的审稿人辩护、替自己道歉、评判领域、替仓库导航、向未来许诺。

姿态与载体无关。论文、审稿回复、代码注释、报告、博客都会带上同样的六种声音；论文只是最常被审查的一种。同一个姿态缺陷在论文句子、review comment、代码注释或博客里是同一个缺陷。

姿态层在主张层之后、段落与句子层之前运行。改姿态会重写段首与句界，正是后面几层要判断的位置；先做后面等于做两遍。

## 拥有 / 不拥有

**拥有**

- 规则零：编辑时不新增姿态
- 六种声音：审计腔、防御腔、自我批评、评论腔、开发者腔、承诺腔
- 保留清单：哪些句子是承重的（load-bearing）
- 内容位置：论文各部位与其它载体各自该放什么
- 程序（A–G 分类）、三种模式、检测命令、报告四项

**不拥有**（直接加载对应基元）

| 对象 | 归谁 |
|---|---|
| 主张强度、hedge 层次、SOTA/first 式过度声称 | `claim-calibration` |
| 破折号、冒号、粗体等记号 | `punctuation-discipline` |
| 词表、清嗓、起手式、元评论用语、聊天痕迹 | `lexicon-deflation` |
| 句内句法、防御性复合句的拆分 | `sentence-syntax-repair` |
| 段首回指、以局限开段、一点稀释 | `paragraph-opening-repair` |
| 翻案腔、设问自答、假范围 | `rhetoric-repair` |
| 人称、叙述者距离、语域 | `register-conversion` |
| 标题、列表、块结构 | `heading-and-list-hygiene` |
| 编辑边界、信息守恒、结构冻结 | `text-edit-contract`（先读） |

## 契约

先加载 `text-edit-contract`。本技能只补姿态层的边界：

1. **规则零：编辑时不新增。** 多数审计与防御文字是编辑时加上的，不是起草时写的：一次修歧义、回一条合著者或审稿意见、为"保险"补出处。编辑任何文本时：
   - 不加限定、免责或出处说明，除非不加句子就字面为假。
   - 用精确定义修歧义，不用 caveat 修。"标签 A 到 D 表示四种数据机制"胜过一句解释这些标签不应被理解成什么。
   - 小改动就只给小改动：一句话，不要在它周围加一圈保护性段落。
   - 不因为证据还没进稿就提前削弱主张。是否需要限定，等那份证据到了再定。
2. **姿态先于记号。** 顺序：主张层级 → 作者姿态（本技能）→ 段落与段首 → 句法 → 词与标点。主张还在移动时，"多余的免责"与"真实的适用范围"长得一样。
3. **正写必须为真。** "从未在任何层变为正"在一个层有小正均值时就是假的；改成"没有任何层显示可靠增益"是精确，不是防御。
4. **语气不高于证据。** 不为直接牺牲任何数字、区间、n、控制或零结果。姿态一遍删的是重复，不是内容。
5. **载体无关。** 换载体只换"内容该放哪里"，不换判据：论文的结果段、审稿回复的答复、代码注释的说明，都按同一套声音识别。

## 六种声音

线索是候选，不是判决。先按 ## 流程 的 A–G 分类，再动文字。

### 1. 审计腔：项目过程漏进文本

- **线索**：locked / frozen / hashed / scored once / fixed in advance / verified rather than assumed / sanity check / leakage-safe / post hoc / gate / PASS / FAIL / numerical check / historical locked recomputation；中文：已锁定 / 已冻结 / 事前固定 / 已验证 / 事后补充 / 门禁 / 数值校验 / 历史锁定重算。
- **改法**：设计事实只陈述一次，作为事实，放在读者需要它的位置；可复现细节移到方法或补充材料；治理语言直接删。
- **例**：`配置已冻结、事前哈希，锁定划分只打分一次。` → `评价划分在模型选择之前就已留出。`
- **不改**：设计事实本身（划分、匹配、种子、软件版本）是承重的；方法部分读起来像流程是正确的。

### 2. 防御腔：写给不在场的审稿人

- **线索**：does not establish / does not imply / is not a / should not be read as / we do not claim / this is not to say / not intended to / for completeness / to be clear / it should be noted / rather than（非论证所需的对比）/ 中文：并不主张 / 不应被解读为 / 本文不声称 / 为完整起见 / 需要说明的是 / 而非。
- **改法**：说对象是什么、结果显示了什么（positive scope）。若某限制改变了一个报告值或报告决定，保留一次，放在它起作用的地方，用正写。
- **例**：`这些排序受限于所测表征集、解码器与种子；它们不是通用的排序稳定性检验。` → `这些排序因此只对所测表征集、解码器与种子成立。`
- **不改**：真正限定适用范围的条件（换成正写后含义不变）；引用他人原文。
- **边界**：把一层主张与所有例外、控制焊在一起的复合防御句要拆开；拆句归 `sentence-syntax-repair`。

### 3. 自我批评：文本替自己打分或道歉

- **线索**：could not be identified / not exposed / not identifiable / not directly comparable / only a small fraction / remains at null / failed to / unfortunately / we acknowledge / no record exists；中文：无法识别 / 不可直接比较 / 仅占一小部分 / 未能 / 遗憾的是 / 我们承认。
- **改法**：中性报告事实，读者不需要就删；描述用了什么，不描述没用什么；把被辩护的选择写成设计决定；证据支持时，把被辩护的弱点转成发现；真正的局限收进一段收尾的范围陈述。
- **表格**：Qualification / Status 这类逐行打分的列删掉——区间已经说了同一件事；只保留读行所需的 Note 列（"三次运行合并""n 是条件数"）。
- **例**：`两个未覆盖全 panel 的集合在各自子集上打分，与其余不可直接比较。` → `两个未覆盖全 panel 的集合在各自子集上打分。`（决定可比性的事实留下，评判走）
- **不改**：零结果、阴性或矛盾结果，必须以发现的形式保留；预设规则未达成要直说。
- **边界**：主张强度与 hedge 层次归 `claim-calibration`；以局限开段归 `paragraph-opening-repair`。

### 4. 评论腔：评判领域、读者或修辞

- **线索**：rather than the variation the task is usually framed around / headline performance / the real task / this is not an edge case / the aggregate score reports none of this / 连串反问；中文：真正的任务 / 标题性能 / 这不是边缘情况。
- **改法**：把修辞换回它代表的事实陈述，并检查这句话字面为真。
- **例**：`在这个基准里，headline 性能由加性成分主导，而不是任务通常被框定的样本级变异。` → `在这个基准里，总体性能由加性成分主导。`
- **不改**：真正的反问句（人类用得不比 AI 少，删掉更不像人写）；承担论证的领域判断。
- **边界**：设问自答、"不是 A 而是 B" 的框架归 `rhetoric-repair`。

### 5. 开发者腔：仓库漏进文本

- **线索**：文件夹与仓库布局（`source_data/`、`results/`、`scripts/`）、文件名与格式作为对象（`Reactome_2022.gmt`、`scores.csv`、"以 CSV 提供"）、工作簿与 index sheet、"可编辑的 LaTeX 表"、"由脚本生成"、manifest / launcher / loader / run configuration / artifact / cache、内部臂标签（M0/M1）与命令行旗标；中文：文件夹、文件名、工作簿、加载器、清单、脚本生成。
- **改法**：用读者术语命名科学对象，或删。`Reactome 2022 基因集包含 1,818 个条目`，不是文件名；`每个化合物恰好选了 k 个物理板`，不是"固定 manifest 选择"；`训练用了种子 3407、42、2025`，不是"launcher 固定"。
- **例**：`固定的 Reactome_2022.gmt 集合包含 1,818 个条目。` → `Reactome 2022 基因集包含 1,818 个条目。`
- **不改**：面向读者的标识符——accession、公开 URL、代码可用性声明里的仓库、软件名与版本、种子、补充数据文件名称。`\texttt` 只是排版，不是许可证：放进 `\texttt` 的路径仍是路径。
- **边界**：代码注释里的路径、函数名、命令行参数是**读者需要的**，不是开发者腔；判据是"读者能否据此行动"。

### 6. 承诺腔：许诺还不存在的东西

- **线索**：will be released / will be made available / will be deposited / a public release is planned before acceptance / upon publication / upon acceptance / access can be arranged through the corresponding author / we intend to / a future version will / will be addressed in future work；中文：将公开 / 将提供 / 计划在接收前 / 录用后 / 可通过通讯作者获取 / 未来版本将。
- **改法**：只陈述现在存在的东西——仓库、accession、访问路径；删掉承诺。若现状不满足政策（私有仓库、编辑与审稿人没有路径），这是作者必须在上交前修好的事实：报告它，不要用承诺盖住。
- **例**：`代码存于私有仓库；编辑评估与同行评审的访问可通过通讯作者安排，计划在接收前发布带版本的公开版本。` → `代码存于 GitHub 仓库（URL）。`（后一句删除，不重写）
- **不改**：关于"未来研究应检验什么"的句子不是承诺（"跨站点验证对判断迁移很重要"），可留在收尾范围段；关于"作者将做什么"的句子是承诺。
- **边界**：代码里的 TODO /"以后重构"同属承诺，按同一条处理：写出现在能保证的约束，或删。

### 保留清单

一句话是承重的、应改写而非删除，当它做以下任一件事：

- **定义或复现工作**：构造、留出设计、防泄漏（一次、作为事实）、控制匹配、cluster bootstrap、匹配规则、种子、软件版本。方法可以读起来像流程，那是它的职责。
- **满足报告要求**：重复单位与 n、不做 P 值或多重校正、盲法、排除、预设。
- **设定一个报告值或报告决定**：例如某比值在一种分布偏移下不报告，因为只有少数留出化合物支持它——保留这个数量一次，放在做决定的地方。
- **给出估计量的假设**，读者需要它来解释结果。
- **报告零结果、阴性或矛盾结果**：平实陈述为发现（"预设的主要成功规则未达成"）。**绝不为了语气删结果。**
- **声明预设规则**：保留一次，并检查它管辖的每个结果都在文中报告；若缺一个，报告给作者，不要删规则来掩盖缺口。
- **一次性交代决定解释的构造**："这些构造刻意富集跨上下文差异，是压力测试，不是代表性面板。"

判断是否承重看它陈述什么，不看它是谁加的。同一遍里可能既有承重事实（"n 是五个种子"），也有审计腔（"经查公共记录中不存在"）。

两条附加约束：正写必须字面为真；语气不高于证据——不为直接牺牲任何数字、区间、n、控制或零结果。

### 内容位置

**当载体是论文与补充材料**

| 部位 | 保留 | 删除或搬走 |
|---|---|---|
| 摘要 | 主要发现、效应量 | 检验统计量、出处、非必要 caveat（除非删了主张就为假） |
| 引言 | 问题、缺口、方法、发现 | 设计控制、领域评论、反问 |
| 结果 | 问题、一句话设置、结果、解释、下一个问题 | 设置与防护的重复、caveat、控制、例外链；出处限定；实现校验 |
| 图注 | 画了什么、n、误差棒、统计量 | 解释性防御、"未被…选中"、"为完整起见列出" |
| 表注与表列 | 每列/符号/粗体的含义、n、统计量 | 评判列、"非显著性"免责、容差与门禁语言 |
| 主图 | 回答科学问题的面板 | 兼容性、接口或资格矩阵：移补充表或一句方法 |
| 讨论 | 结果意味着什么；一段收尾范围 | 逐条自我批评、从结果段重复来的局限 |
| 方法 | 定义与每一条可复现事实 | 解释段、重复的辩护、敏感性结果与实现校验（移补充） |
| 补充与数据/代码声明 | 实验记录（同样用正写）；现在存在的仓库或 accession、它含什么、用了什么 | 自我批评、审计评论、未使用条目、对读者的操作指令、构建与格式说明、承诺发布与安排访问 |

**当载体是其它文本**

- **审稿回复**：保留审稿人问了什么、改了什么、证据在何处；删掉对未提问题的预先辩护与"将在后续版本…"的承诺。
- **代码注释**：保留约束、副作用、不变量、为什么这样做；删掉过程台账（已验证/已锁定）、仓库导览式说明、对评审者的防御。翻案腔（"不是 bug，而是设计"）归 `rhetoric-repair`。
- **报告/备忘录**：保留结论、口径、数据来源与范围；删掉审计式过程台账、对读者的操作指令、对不存在结论的承诺。
- **博客/长文**：保留立场与具体材料；删掉自我贬低、与想象批评者的辩论、开发者口吻的仓库导览。

## 流程

1. **先定主张。** 在 `claim-calibration` / manuscript-optimizer 之后运行。主张还在移动时，多余的免责与真实的适用范围长得一样。
2. **检测。** 逐段读，并对源文件跑下方检测命令；覆盖补充材料、图注、表注、表格列、尾注与数据声明，也覆盖审稿回复、代码注释与报告。
3. **分类每一处命中。**
   - A 理解实验所必需：自然陈述一次，放在起作用处。
   - B 可复现所需：移到方法或补充材料，一句平实的话。
   - C 针对可能批评的安抚：删。
   - D 项目内部、治理或仓库语言：换成读者术语，或删。
   - E 自我批评：改成中性事实、设计决定、发现，或删。
   - F 零结果或矛盾结果：作为发现保留，用中性词。
   - G 承诺：陈述现状，或删并把缺口报告给作者。
4. **正写**，并逐句检查字面为真。
5. **重搭段落**：先给主张，一段一职。
6. **在源头改。** 由脚本生成并粘贴进正文的图注、表格与表注，要改生成器再重新生成；只改粘贴副本会在下次重建时被覆盖。脚本化编辑时保持编码与行尾，检查 diff 只碰目标行。
7. **重建并跑闸门**（交叉引用、术语、图表）；重读改动过的段落。核对正文对面板位置的引用（"左"、"图 3a 下部"）与当前图是否一致——构建抓不到图在标签未变时被重画。

### 三种模式

- **Edit（默认）**：执行流程并报告。
- **Proposal（"先不动，只给方案"）**：不改。逐处给位置、引文、声音、动作（删/移/改写）与建议措辞。
- **Light touch（"微调""就改一句"）**：只改点名的那一句，不在周围加任何东西。

### 检测命令

候选而已；动手前先分类。LaTeX 源里忽略注释，但 `\texttt{...}` 要扫：accession 属于它，开发者腔要找的路径与文件名也属于它。纯文本、Markdown、代码注释同样适用，把 `F` 指到对应文件。

```bash
F=text.tex   # 补充材料、审稿回复、注释文件同理
# 审计腔
grep -n -i -E "locked|frozen|hash|scored once|fixed in advance|verif|sanity|leak|post[- ]hoc|original (design|evaluation)|recomputation|\bgate\b|\bPASS\b|\bFAIL\b|numerical check|predeclared|historical|legacy" "$F"
# 防御腔
grep -n -i -E "does not (establish|imply|mean|test|estimate|prove|relabel)|do not (claim|imply)|should not be (read|interpreted|taken)|is not an? |are not an? |not intended|rather than|instead of|for completeness|to be clear|should be noted|worth noting|visible rather than|so (that )?a reader|had .* been|specific to .*; it does not|without claiming|not (statistical )?significance" "$F"
# 自我批评（含表格评判列）
grep -n -i -E "could not be (identified|determined|recovered)|not (exposed|identifiable|directly comparable)|unstable|\bonly (about |around )?[0-9]|remains? at null|failed to|unfortunately|we acknowledge|limitation|shortcoming|caveat|exploratory|qualification|within tolerance|interval crosses zero|positive interval" "$F"
# 评论腔
grep -n -i -E "headline|usually framed|none of this|edge case|the real task|\?\s*$" "$F"
# 开发者腔
grep -n -i -E '\\texttt\{|[A-Za-z0-9_\\]+/[ }.,;)]|\.(csv|tsv|xlsx?|json|ya?ml|py|ipynb|gmt|h5ad|parquet|npz|pkl)\b|manifest|launcher|loader|run configuration|artifact|workbook|index sheet|editable latex|latex source|regenerat|\bscript\b|pipeline' "$F"
# 承诺腔
grep -n -i -E "will be (made |publicly )?(available|released|deposited|provided|shared)|(is|are) planned|planned (before|for|to)|can be arranged|upon (acceptance|publication)|after acceptance|we (plan|intend) to|future (release|version)|forthcoming" "$F"
```

## 自检

报告四项清单：

1. 删掉或搬走了什么、为什么（按声音与分类）。
2. 每一条保留的限制，以及它为何承重。
3. 每一个零结果或矛盾结果，确认它仍被陈述。
4. 每一处需要作者而非编辑的缺口（尚不存在的访问路径、预设但无处报告的结果、过期的面板引用）。

另查：

- 规则零是否被违反：有没有加限定、免责或出处说明，而句子本可字面为真？
- 有没有为直接牺牲数字、区间、n、控制或零结果？
- 正写后是否字面为真（尤其"从未""从不""没有任何"）？
- 预设规则是否保留一次，且它管辖的结果都报告了？
- 承诺是否已换成现状；现状不满足政策时是否报告而非掩盖？
- 评判列是否删掉，而读行所需的事实是否留下？
- 开发者腔是否只删到"读者不能据此行动"为止，面向读者的标识符是否保留？
- 生成器产出的文本是否回改源头？
- 模式是否被尊重（proposal 不动文字，light touch 只改一句）？
- 构建与闸门重跑了吗？没跑就如实报告没跑。

## 相邻技能

- 主张强度、hedge、过度声称 → `claim-calibration`
- 标点与记号（破折号、冒号、粗体） → `punctuation-discipline`
- 词表、清嗓、起手式、元评论用语、聊天痕迹 → `lexicon-deflation`
- 句内句法、防御性复合句拆分 → `sentence-syntax-repair`
- 段首回指、以局限开段、一点稀释 → `paragraph-opening-repair`
- 翻案腔、设问自答、假范围 → `rhetoric-repair`
- 人称、叙述者距离、语域转换 → `register-conversion`
- 标题、列表、块结构 → `heading-and-list-hygiene`
- 编辑边界与顺序 → `text-edit-contract`；完整编排 → `de-ai-tone`

## 来源

- 改编自 Kiterlin/anti-defensive-writing（MIT，https://github.com/Kiterlin/anti-defensive-writing）。核心规则（直接推进主张、保留必要限制、优先正写）与 `references/worked-examples.md` 中标注 upstream 的三组例子来自上游。示例文件另有 3 处信息守恒修正（补回被删的“not directly comparable”“private / access route”“no primary publication”），使示例不再示范删事实。
- 本地部分：2026-09-30 依本库的稿件修订历史重写正文，同日加入开发者腔与承诺腔；规则零、六种声音、保留清单、位置表、A–G 分类、三种模式、检测命令与其余例子为本地内容。
- 2026-10-19 重定范围：由"稿件"扩展到"任何文本"（审稿回复、代码注释、报告、博客）；论文部位表保留，新增其它载体的位置说明；指针改指本库的原子基元。未新增规则，未新增任何比例数字。
- `references/worked-examples.md` 复制自原技能并做了 3 处信息守恒修正（见上），其余未改动；其末节 "Upstream examples" 标出上游三例。
