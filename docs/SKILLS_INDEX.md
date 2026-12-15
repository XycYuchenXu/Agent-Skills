# Universal Agent Skills Index (全量通用技能索引表)

> **本电脑统一技能库全景索引** | 涵盖 **63** 个高精度专业 Agent 技能（**10 个核心领域** × 62 项 + **1 项独立元技能** `meta/`）。
> 这里列出仓库手写源。客户端发现路径与适配证据见 [挂载记录](MOUNTS.md)。

## 目录速查

- [01_Text_Editing_Primitives (6)](#01-text-editing-primitives)
- [02_Manuscript_and_LaTeX (6)](#02-manuscript-and-latex)
- [03_Review_and_Rebuttal (4)](#03-review-and-rebuttal)
- [04_Literature_and_Research_Design (9)](#04-literature-and-research-design)
- [05_Statistics_and_Math_Theory (5)](#05-statistics-and-math-theory)
- [06_Econometrics_and_Causal_Inference (4)](#06-econometrics-and-causal-inference)
- [07_Statistical_Computing_and_ML (8)](#07-statistical-computing-and-ml)
- [08_Grants_and_Proposals (5)](#08-grants-and-proposals)
- [09_Figures_Slides_and_Documents (9)](#09-figures-slides-and-documents)
- [10_Code_and_Workflow_Discipline (6)](#10-code-and-workflow-discipline)
- [meta — 独立元技能 (1)](#meta)

---

### <a id="01-text-editing-primitives"></a>01_Text_Editing_Primitives (共 6 项)

| 技能名称 | 功能与触发范围描述 |
|---|---|
| **`academic-writing-standards`** | 论文撰写 论文修改 文稿评价 论文润色 学术写作规范 批改论文 审阅文稿 措辞优化 降重改写 论文降重 论文评估 评审意见修改... |
| **`claim-calibration`** | 让主张强度等于证据强度：hedge 只留一层、过度声称集合（first / SOTA / solve / comprehensive / extensive）、强中弱动词阶梯、范围限定与局限落点、归属与作者判断之别、对先前工作的公道，以及材料稀薄时报告而非补写。目标是"证据允许的... |
| **`de-ai-tone`** | 去 AI 味的编排层与证据库：判断命中哪个文本基元、按什么顺序执行、如何验收。持有 629 篇 / 283 万字中文对照语料、逐字白名单、三个计量脚本与能力边界；不承诺任何 AIGC 检测分数。规则本身分散在十个基元技能里，本技能只做路由、编排与证据。触发词：去AI味, 降AI率... |
| **`register-conversion`** | 语体转换：把同一份内容改成目标语体，事实不动。覆盖八种中文语体（口语、知乎、小红书、公众号、学术、文学、微博、长篇叙事）与三种英文语域（学术、技术、博客）的读者、人称、段形、句长、词汇、标点与禁忌，以及转语体的失败模式。触发词：语体转换, 换语体, 小红书, 知乎体, 公众号, ... |
| **`stance-and-posture-repair`** | 作者姿态层，适用于任何文本：去除审计腔、防御性写作、自我批评、评论腔、开发者腔与承诺腔，保留所有数字、定义、可复现事实、强制声明、零结果与设定报告值的范围条件。六种声音：审计腔（locked/frozen/hashed/verified/post hoc、门禁）、防御腔（does... |
| **`write-scientific-manuscript`** | 修复稿件行文的清晰度与逻辑（不限期刊）：先确定作者意图，面向广泛科学读者写作，把逻辑放在最前，使用最简单准确的语言，不随意发明术语，按证据校准主张强度，分轮次修改，按章节适配，并按要求的输出形式交付。附带语言指南与章节逻辑参考。适用于技术正确但难以跟读的段落——主题句被埋没、缺少... |

### <a id="02-manuscript-and-latex"></a>02_Manuscript_and_LaTeX (共 6 项)

| 技能名称 | 功能与触发范围描述 |
|---|---|
| **`intro-drafter`** | 引言撰写 引言架构 论文第一节起草 导师级引言指导... |
| **`latex-source-editing`** | 排版 修改 编写 报错 编译错误 交叉引用 论文排版 宏包... |
| **`manuscript-optimizer`** | 稿件结构与论证的审计与重构：科学问题、主张层级、证据链、章节逻辑、图表、术语、行文是否清晰或彼此脱节。用于句级润色之前。适用于论证不稳定、主张与证据不匹配、章节顺序混乱、术语漂移。触发词：稿件优化, 论证结构, 主张层级, 证据链, 章节逻辑, 术语漂移, 结构审计, 论文重构.... |
| **`ml-paper-writing`** | 机器学习论文写作 顶会 消融实验设计... |
| **`paper-spine`** | 论文骨架 证据锚定 论文立论基石 严密论文架构... |
| **`theory-paper-writing`** | 理论论文写作 理论推导 泛化误差界 收敛性证明 样本复杂度 极小极大下界... |

### <a id="03-review-and-rebuttal"></a>03_Review_and_Rebuttal (共 4 项)

| 技能名称 | 功能与触发范围描述 |
|---|---|
| **`academic-paper-reviewer`** | 主稿能影响项目推进时，主 Agent 选择对抗评审或客观评审，核实并筛选影响下一步的意见。正式同行评审可模拟主编、三位领域审稿人和魔鬼代言人，形成编辑决定与修改路线图。评审标准与严重程度沿用 peer-review。... |
| **`peer-review`** | 同行评议与稿件系统评审：依据 CONSORT/STROBE 等学术标准，对论文方法学、统计有效性与证据链条进行严格评估。 适用场景与触发词：同行评议, 论文审稿, 稿件评审, 审稿意见, 方法学评估, CONSORT, STROBE。... |
| **`pre-submission-reviewer`** | 投稿前预审 论文提交前全面审查 投递前自查... |
| **`rebuttal-response`** | 分析、起草、修改或审计科学同行评审回复信与逐条答辩：审稿意见、回复信、rebuttal、修改说明、引用的稿件改动，以及回复必须与稿件一致的情形。附带分诊与立场、回复模式、最终审计参考。触发词：审稿意见回复, 逐条答辩, rebuttal, 回复审稿人, 修改说明, 返修信, 审稿... |

### <a id="04-literature-and-research-design"></a>04_Literature_and_Research_Design (共 9 项)

| 技能名称 | 功能与触发范围描述 |
|---|---|
| **`citation-management`** | 参考文献 引文格式 补全文献 整理文献 格式 文献引用... |
| **`claim-source-verification`** | 核对稿件中的主张与其所引来源是否相符，在文献检索结果进入草稿前先行验证，并检查代理或合作者提议但缺乏依据的参考文献。附带对抗性验证协议与拒稿分类参考。适用于防止引用幻觉与来源误引。触发词：主张核验, 来源核对, 引用真实性, 文献核验, 防止幻觉引用, 证据对应, 引文支撑.... |
| **`deep-research`** | 研究 深度研究 文獻回顧 文献综述 系统性文献综述 元分析 事实查核 引导研究 梳理前沿... |
| **`idea-evaluator`** | 课题评估 点子把关 导师级评估 研究可行性评估... |
| **`literature-review`** | 系统性学术文献综述：跨多个核心数据库执行文献收集、证据综合、研究脉络梳理与空白分析。 适用场景与触发词：文献综述, 系统性文献回顾, 研究现状梳理, 文献脉络分析, 领域进展综述。... |
| **`nature-reader`** | 双语论文精读 论文对照阅读 全文翻译、中英文对照、论文精读... |
| **`paper-lookup`** | 论文元数据与全文多源快速检索：根据 DOI、arXiv ID 或标题秒级定位论文信息与下载渠道。 适用场景与触发词：论文快速查找, doi查询, 获取论文全文, 论文下载链接, 论文元数据。... |
| **`pyzotero`** | 文献库 导入 条目 文献同步... |
| **`scientific-critical-thinking`** | 批判性思维 科学质疑 论证严谨性 实验设计把关 识别偏倚... |

### <a id="05-statistics-and-math-theory"></a>05_Statistics_and_Math_Theory (共 5 项)

| 技能名称 | 功能与触发范围描述 |
|---|---|
| **`identification-proofs`** | 识别证明 因果识别证明 点识别与边界推导... |
| **`proof-architect`** | 证明结构规划 引理分解 定理证明架构... |
| **`statistical-analysis`** | 向导式统计检验方法选择与规范报告：针对数据分布特征选择正确检验方法，并生成符合 APA 标准的报告。 适用场景与触发词：统计检验选型, 假设检验指南, 差异显著性检验, apa统计报告, 统计选型建议。... |
| **`statistical-methodology-study`** | 统计方法论全流程研究：问题形式化（DGP/目标参数）、估计量与算法设计、渐近理论分析（一致性/渐近正态/极小极大）及结果链条校验。... |
| **`sympy`** | Python 符号代数与符号数学计算库：支持精确微积分、矩阵代数、符号方程求解、泰勒级数展开及定理公式验证。 适用场景与触发词：sympy, 符号计算, 符号代数, 符号微积分, 符号求导, 方程求解, 矩阵化简, 理论推导计算。... |

### <a id="06-econometrics-and-causal-inference"></a>06_Econometrics_and_Causal_Inference (共 4 项)

| 技能名称 | 功能与触发范围描述 |
|---|---|
| **`aer-replication`** | 可重复性 实证代码复现 计量复现检验... |
| **`causal-inference-mixtape`** | 因果推断 潜在结果框架 因果图 混杂控制... |
| **`empirical-analysis-workflows`** | R 与 Python 端到端实证计量与因果机器学习分析全流程（数据清洗、描述统计、多模型回归表、稳健性检验）。... |
| **`p-hacking-immunization`** | 显著性钓鱼 值操纵防范 多元宇宙分析 稳健性曲线... |

### <a id="07-statistical-computing-and-ml"></a>07_Statistical_Computing_and_ML (共 8 项)

| 技能名称 | 功能与触发范围描述 |
|---|---|
| **`aeon`** | 时间序列机器学习与深度学习工具箱：专为时间序列分类、聚类、异常检测及早熟预测算法实现而设计。 适用场景与触发词：aeon, 时间序列机器学习, 时序分类, 时序聚类, 序列异常检测。... |
| **`parallel-computing`** | 多核 CPU 与集群多进程并行计算加速：利用 multiprocessing、joblib 与 MPI 实现任务的高效并行加速。 适用场景与触发词：并行计算, 多进程加速, joblib多核, 批量任务并行, 计算吞吐优化。... |
| **`pymc`** | 现代贝叶斯统计建模与概率编程：构建层次贝叶斯模型、执行 NUTS MCMC 采样与模型比较 (WAIC/LOO)。 适用场景与触发词：pymc, 贝叶斯建模, mcmc采样, 层次模型, 概率编程, 后验分布分析。... |
| **`pytorch-lightning`** | 结构化 PyTorch 深度学习开发范式：将模型解耦为 LightningModule 与 Trainer，一键开启多卡 DDP 与混合精度。 适用场景与触发词：pytorch lightning, 深度学习工程化, 多卡ddp训练, 混合精度训练, 训练流水线。... |
| **`scikit-learn`** | Python 经典机器学习核心算法库：监督与无监督学习、分类、回归、聚类、交叉验证及特征降维流水线。 适用场景与触发词：scikit-learn, 机器学习基础库, 随机森林, 交叉验证, 特征工程管道, 聚类回归。... |
| **`statsmodels`** | 经典统计与计量经济学推断建模：提供详尽的 OLS 回归诊断、GLM 广义线性模型、ARIMA 时间序列分析与参数检验表。 适用场景与触发词：statsmodels, 经典统计建模, ols线性回归, 计量经济学回归, 时间序列arima, 回归诊断。... |
| **`timesfm-forecasting`** | Google TimesFM 零样本时间序列预测大模型：无需训练微调，直接对销售、传感器、能耗等单变量时序进行高精度外推。 适用场景与触发词：timesfm, 零样本时序预测, 时序大模型, 趋势外推, 销量传感器预测。... |
| **`torch-geometric`** | PyTorch Geometric (PyG) 工业级图神经网络库：构建节点分类、边预测、图分类及大规模分子拓扑网络深度模型。 适用场景与触发词：torch-geometric, pyg, 图神经网络, gnn模型开发, 图卷积网络, 拓扑图深度学习。... |

### <a id="08-grants-and-proposals"></a>08_Grants_and_Proposals (共 5 项)

| 技能名称 | 功能与触发范围描述 |
|---|---|
| **`grant-proposal-craft`** | 基金与人才类项目申报书通用工序与类型路由：申报前判断与赛道布局、评分表反推、三层读者与阅读成本、主张溯源与不自评、摘要结构、成果叙事、未来工作与会评答辩门禁。... |
| **`nature-proposal-writer`** | 学位论文开题报告、研究计划书与证据优先提案撰写。... |
| **`nsfc-write`** | 国家自然科学基金项目类档案（青年/面上/重点/区域联合）：官方提纲结构约束、合规与限项核查、写作范式及专项章节路由。... |
| **`talent-program-application`** | 人才项目类型档案（海外优青、优青/青B、杰青/青A、长江学者、万人/青拔）：评分构成、字段口径、代表作选择、附件清单与答辩要点。... |
| **`write-grant-proposal`** | 非 NSFC 重大专项、省市基金、重点研发与揭榜挂帅申报书撰写总控。... |

### <a id="09-figures-slides-and-documents"></a>09_Figures_Slides_and_Documents (共 9 项)

| 技能名称 | 功能与触发范围描述 |
|---|---|
| **`ai-visual-assets`** | 生成 示意图 概念图 配图... |
| **`diagrams-as-code`** | 用文本定义图表：Mermaid/Graphviz 的语法、主题、拆分与导出。触发词：mermaid, graphviz, 流程图, 架构图, 时序图.... |
| **`document-to-markdown`** | 任意格式转结构化 Markdown：格式覆盖、表格保真、OCR 回退、有损时拒绝。触发词：转Markdown, PDF转MD, 文档解析.... |
| **`figure-pipeline`** | 从数据与参考图到可复现成图的管线：清单、渲染、目检验收。触发词：论文配图, 科研配图, 多面板主图, 参考图复刻.... |
| **`latex-posters`** | 学术海报 会议海报 海报排版 展板... |
| **`office-documents`** | Office 与 PDF 交付件全生命周期读写与审计：Word (.docx)、Excel (.xlsx)、PowerPoint (.pptx) 与 PDF。... |
| **`paper-to-deck`** | 论文→中文组会 deck 管线：论文类型识别、弧线、术语账本、成稿审计。触发词：论文转PPT, 组会PPT, 文献汇报.... |
| **`plot-specs`** | 期刊配图规格、配色、字号、多面板、绘图库配方。触发词：科学可视化, 论文配图, 统计图表, 多面板.... |
| **`talk-decks`** | 学术汇报 答辩 组会 幻灯片 会议报告... |

### <a id="10-code-and-workflow-discipline"></a>10_Code_and_Workflow_Discipline (共 6 项)

| 技能名称 | 功能与触发范围描述 |
|---|---|
| **`code-review`** | 资深工程师级代码审查与架构重构建议：针对代码可读性、边界异常处理、内存泄漏与安全漏洞提供落地改进方案。 适用场景与触发词：代码审查, code review, 代码异味排查, 架构设计评审, 潜在bug审查。... |
| **`planning-with-files`** | 任务规划 项目计划 制定计划 分解任务 多步骤规划 进度跟踪 文件规划 帮我规划 拆解项目... |
| **`project-organization`** | 决定项目里各内容的位置——从第一次提交起就适用：新建项目或新研究方向时、决定是否需要新文件/目录/模块/顶层目录时、新增第二个实验或第二种语言时、目录已经开始走样时、或布局与项目实际形态不再匹配时。涵盖默认形态、区分"归档习惯"与"有依赖的结构"、让每个东西停在其内容所描述的层级... |
| **`repomix`** | 整库代码与上下文 AI 极速打包器：将整个代码仓库或多级目录打包为 AI 友好的单个 Markdown/XML 结构文件。 适用场景与触发词：repomix, 代码库打包, 仓库上下文导出, 单文件代码dump, 全库投喂ai。... |
| **`safe-destructive-changes`** | 在执行任何规模化、破坏性或难以回退的操作之前（批量删除、移动、改名、覆盖、就地重写、依赖或语言迁移、跨多文件批改）：先取基线、先定回滚方案、每条删除都要能用一句话证明其安全。适用于一次改动触及大量路径、即将覆盖或删除内容、或"反正能回退"正在代替论证的场景。不用于决定事后重新验证... |
| **`verification-discipline`** | 工程与研究验证纪律：运行前一致性检查、依赖范围界定、增量验证与诚实报告可信度边界。... |

### <a id="meta"></a>meta — 独立元技能 (共 1 项)

> 独立于全部领域分类之外，专用于治理技能库自身文档（`SKILL.md`、`references/`、分类、索引与软链）。

| 技能名称 | 功能与触发范围描述 |
|---|---|
| **`skill-library-architecture`** | 独立于全部领域分类的技能库元技能，专用于处理技能相关文档（SKILL.md、references/、分类体系、索引、许可矩阵与跨端软链）：作用对象正交切分、原子化拆分重组（功能并集守恒）、客户端注入预算与仓库 CI 治理。... |

