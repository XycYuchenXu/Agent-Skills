<!-- Source: stephenturner/skill-deslop (MIT) -->
# heading-and-list-hygiene — 标题、列表与块结构层

本技能的对象是**块结构**：小标题、列表、以及承载它们的段落形态。这里的改动会改变读者看到的骨架，所以它是全套基元里最保守的一层。只有**块形态本身就是缺陷**时才动；内容、顺序、层级一律不动。

## 拥有 / 不拥有

**拥有**

- 序数小标题（3.1×，连续 ≥3）
- 问句小标题（不是痕迹，0.75×）
- 内联标题竖列表（inline-header vertical list）
- 列表外套（listicle in a trench coat）：散文里的"第一点/第二点/第三点"
- 只宣布列表、没有内容的空转句（删句保列表）
- 粗体首词列表（bold-first bullets）
- 标题复述自身
- 列表嵌套深度
- 列表项语法平行
- 承担指代功能的编号（必须保留）

**不拥有**（直接加载对应基元）

| 对象 | 归谁 |
|---|---|
| 冒号字符、粗体记号、引号、空格、破折号 | [punctuation-discipline.md](punctuation-discipline.md) |
| 列表项里的词与搭配 | [lexicon-deflation.md](lexicon-deflation.md) |
| 列表项内部的句内句法 | [sentence-syntax-repair.md](sentence-syntax-repair.md) |
| 相邻句结构同款 | [sentence-chain-repair.md](sentence-chain-repair.md) |
| 段首回指、一点稀释 | [paragraph-opening-repair.md](paragraph-opening-repair.md) |
| 章节顺序重排、标题层级调整 | 结构变更，需用户明确要求（`academic-writing-standards` (`references/text-edit-contract.md`)） |
| 标题措辞的学术准确性 | `manuscript-optimizer` |
| 表格、图表内部结构 | 不在本技能 |

## 契约

先加载 `academic-writing-standards` (`references/text-edit-contract.md`)。本技能只补块结构层的边界：

1. **结构冻结优先。** 只在块形态本身是缺陷时动；章节顺序、条目顺序、标题层级、列表边界都不改。
2. **改形态，不改内容。** 删编号、删粗体、删空转句时，条目文字逐字保留，一字不增。
3. **删句必须可删。** 删空转句前确认信息量为零；删后读一遍，列表要能直接接上文。
4. **指代功能优先。** 一旦编号被正文引用（"见第三条"），它是结构信息，不是装饰，不删。
5. **不确定则保留。** 拿不准是"列表"还是"散文"时，保留原形态。
6. **语域判定。** 问句小标题、内联标题列表在技术文档、参考手册、术语表里是 `[register-dependent]` 的合法形态；先判语域再决定。

## 规则

### H1 序数小标题 [validated 3.1×]

- **触发**：小标题（`#` 开头，或独立成行的粗体行）以「一、二、三」或「第一、第二」编号，且连续三个以上。中文 AI 0.19/千字 对 人类 0.06（3.1×）。
- **改法**：删编号，小标题文字逐字保留；层级与顺序不动。
- **不改**：正文里的"首先……其次……最后"（不是小标题，实测无差异）；Markdown 有序列表 `1.`；只有一两个编号；编号承担指代功能；按步骤/时间/法规条目组织的文；`## 3.1 Method` 这类数字章节号（论文常规，不是本条触发）。
- **证据**：3.1×。

### H2 问句小标题 [do-not-touch；0.75×]

- **触发**：小标题以问句形式出现（`为什么要预算？` / `What breaks first?`）。
- **改法**：不改。不得改写成陈述句，不得删问号（问号属标题文本，归本技能）。
- **不改**：全部保留。0.75×，方向是 AI 更少；正文问句 0.05×，人类多 17 倍。
- **证据**：`[do-not-touch]`；分母陷阱见 `de-ai-tone/references/research-method.md`。

### H3 内联标题竖列表 [consensus / register-dependent]

- **触发**：每个列表项都是 `**术语：** 一句说明`，粗体术语充当条目标题。
- **改法**：写成完整句子；或改成真正的列表（每项是同一语法形式的完整陈述，不用粗体引导）。
- **不改**：参考手册、API 文档、术语表、release notes 的字段式条目；术语首次定义的粗体；条目本身就是键值对时。
- **证据**：`[consensus]`（原英文目录 §5.3）。

### H4 列表外套 [consensus]

- **触发**：散文里连续出现"第一点是……第二点是……第三点是……"或 `The first wall is… The second… The third…`，且没有排成列表。
- **改法**：本来就是列表 → 排成列表；本来是散文 → 去掉序数词，用内容词承接（"壁垒之一是……另一处是……"），顺序与内容不变。
- **不改**：真实过程与时序（先……然后……最后）是叙事推进；只有两个条目；作者风格文档里的编号习惯；法规条款的编号。
- **证据**：`[consensus]`（原英文目录 §4.10）。

### H5 只宣布列表的空转句 [validated 9.4×]

- **触发**：正文一行以冒号收尾，紧跟列表或编号，该行删掉后信息不减（"我见过的几种典型场景：" / "一套基础检查通常包括："）。AI 0.29/千字 对 0.03（9.4×）。
- **改法**：删掉这句，让列表直接接上文；或把它写成有内容的判断（"这几种场景我都见过。"）。列表项一条不动。
- **边界**：行内有提示语（"一句话总结""原因如下"）时，删除词面属 [punctuation-discipline.md](punctuation-discipline.md) 的 R3/R4；本技能管"整句只起宣布作用"的句子。同句两处命中时，先删提示语，再看剩下的句子是否仍为空转。
- **不改**：句子本身承载内容时（"检查分三类，第三类最容易漏："有信息，保留）；引出人物原话；小标题冒号。
- **证据**：9.4×（空转句引出列表的实测倍率）；句子层修复由本条负责。

### H6 粗体首词列表 [consensus]

- **触发**：每个 bullet 都以 `**词**` 开头，而粗体词不是术语定义。
- **改法**：去掉粗体，保留文字；要强调就用句子结构，不靠粗体。
- **不改**：术语首次定义（只加粗一次）；真正的字段名；数学粗体；代码与公式里的粗体。
- **证据**：`[consensus]`（原英文目录 §5.3）。**边界**：正文内散落的粗体强调 → [punctuation-discipline.md](punctuation-discipline.md) R10。

### H7 标题复述自身 [consensus]

- **触发**：小节第一句逐字重复标题（`## 数据质量` 下面写"数据质量很重要。"）；"本节将说明……"式预告与结尾复述并存（fractal summary 的块级形态）。
- **改法**：删掉复述句，正文直接从内容开始；**不删标题**——标题文字属结构，除 H1 的编号外不动。
- **不改**：标题与首句是"提问—回答"关系；引言/摘要里的路线图句子（有导航功能，不属本条）；标题下真正的定义句（不是复述）。
- **证据**：`[consensus]`（原英文目录 §5.3）。**边界**：段落层面的"一点稀释" → [paragraph-opening-repair.md](paragraph-opening-repair.md)。

### H8 列表嵌套深度 [preference]

- **触发**：嵌套超过两层；某一层只有一个子项；子弹里再套子弹再套子弹。
- **改法**：压平到两层；单子项并回父项；更深的内容改成小标题或散文。
- **不改**：层级本身编码包含关系（分类学、证明分支、配置树、法律条款层级）；较短的两层嵌套；并列的检查项。
- **证据**：`[preference]`：可读性，不是 AI 判别，不作为删改的唯一依据。

### H9 列表项语法平行 [consensus / preference]

- **触发**：同一列表内条目在"动词短语 / 名词短语 / 完整句"之间切换；首项带冒号展开、其余不带。
- **改法**：统一为一种语法形式（尽量统一动词开头或统一名词开头），只动词形，不动术语与内容。
- **不改**：故意混排（步骤 vs 注意事项）；条目长度不等本身不是问题（不为"整齐"增删字）；引文列表；代码清单。
- **证据**：`[consensus]` / `[preference]`。

### H10 承担指代功能的编号（保留） [do-not-touch]

- **触发**：正文出现"见第 3 条""步骤 2""算法 1""式 (3)""§3.2"等交叉指代。
- **改法**：保留编号与层级，不得因 H1 删编号；若确需去编号，必须先改所有引用点——那是结构变更，需用户明确要求。
- **不改**：法规/标准/合同的条款号、实验步骤号、题目编号、图表编号、章节号、参考文献序号。
- **证据**：`[do-not-touch]`；来自 rules-zh 规则 6 的豁免与 `academic-writing-standards` (`references/text-edit-contract.md`) 的结构冻结。

## 流程

1. **冻结结构**：记下标题层级、列表边界、条目顺序，全程不动。
2. **判语言与语域**：技术文档的内联标题竖列表可留；学术正文的问句小标题、数字章节号不改。
3. **定位 H1–H10**：空转句先确认可直接删，删后读一遍衔接。
4. **改形态、留文字**：删编号/粗体/空转句时逐字保留条目内容。
5. **反向核对 H10**：被引用过的编号都还在。
6. **输出**：完整文本；可选命中清单（规则号 + 位置）。

## 自检

- 序数小标题：是 ≥3 连续吗？是 一、/第一、 还是 3.1 数字章节号（后者不改）？
- 有没有为了"去模板感"改掉小标题措辞或顺序？
- 问句小标题是否被动过？（0.75×，不是痕迹）
- 内联标题列表：改的是形态，还是把条目内容也重写了？
- 空转句：删后列表还能接上文吗？有没有顺手删条目？
- 粗体首词：是不是连术语首次定义也去粗了？
- 标题复述：删的是复述句，不是标题？
- 嵌套：压平后有没有丢层级信息？
- 平行：有没有为"整齐"改术语或补字？
- 被引用的编号（见第 N 条 / 式 (3) / 步骤 2）是否都保留？

## 相邻技能

- 冒号、粗体记号、引号、空格、破折号 → [punctuation-discipline.md](punctuation-discipline.md)
- 列表项里的词与搭配 → [lexicon-deflation.md](lexicon-deflation.md)
- 句内句法 → [sentence-syntax-repair.md](sentence-syntax-repair.md)；相邻句同构 → [sentence-chain-repair.md](sentence-chain-repair.md)
- 段首回指、一点稀释 → [paragraph-opening-repair.md](paragraph-opening-repair.md)
- 编辑边界与结构冻结 → `academic-writing-standards` (`references/text-edit-contract.md`)；完整编排 → `de-ai-tone`
- 期刊章节编号与版式体例 → `academic-writing-standards` / `latex-source-editing`

## 来源

- `de-ai-tone/references/rules-zh.md`（上游 lieflat-less-ai-tone，MIT）：规则 6 序数小标题的触发范围与四条豁免；问句小标题与正文问句的倍率来自同库 `de-ai-tone/references/research-method.md`。
- `原 writing-anti-ai 英文目录（已按对象拆分；许可见 de-ai-tone/NOTICE.md §2）` §4.10、§5.3：列表外套、粗体首词、内联标题、预告与复述。英文素材合并自 writing-anti-ai：Wikipedia "Signs of AI writing"（CC BY-SA 4.0）、skill-deslop（MIT）、stop-slop、tropes.fyi；完整 NOTICE 见 `de-ai-tone/NOTICE.md`。
- `pre-submission-reviewer/references/forbidden-patterns.md`（CC-BY-4.0）：块级结构缺陷按 MINOR/MAJOR 记，不进 CRITICAL。
- `academic-writing-standards` (`references/text-edit-contract.md`) 与 `academic-writing-standards`：结构冻结、编号承担指代功能的边界。
- 倍率：`de-ai-tone/references/research-method.md`（629 篇 / 2,826,972 字 / 95,551 句 / 45,721 段）。
