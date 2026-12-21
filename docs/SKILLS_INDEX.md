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
| **`academic-writing-standards`** | 论文润色/论文降重/改写边界 Manuscript drafting, tone, editing contract, academic writing · 编辑契约/最小改写/信息守恒/证据分级 · 论文撰写 论文修改 文稿评价 论文润色 学术写作规范 批改论文 审阅文稿 措辞优化 降重改写 论文降重 论文评估 评审意见修改 |
| **`claim-calibration`** | 主张强度/说得太满/防夸大/过度声称 Claim strength, verb ladder, hedging, evidence · 说得太怂/限定词/动词阶梯 · 让主张强度等于证据强度：hedge 只留一层、过度声称集合（first / SOTA / solve / comprehensive / extensive）、强中弱动词阶梯、范围限定与局限落点、归属与作者判断之别、对先前工作的公道，以及材料稀薄时报告而非补写。目标是"证据允许的最强"，不是更强也不是更弱。触发词：主张强度, 过度声称, 说得太满, 说得太怂, hedge 叠加, 限定词, 适用范围, 局限, 归属, 研究表明, ... |
| **`de-ai-tone`** | 去AI味/降AI率/白名单 Remove AI flavor, 7 primitives prose, diction, syntax, punctuation · AI痕迹评分/句链/标题与列表/段首/翻译腔/名词化/AIGC/标点滥用/空洞套话 · 去 AI 味的编排层与证据库：判断命中哪个文本基元、按什么顺序执行、如何验收。持有 629 篇 / 283 万字中文对照语料、逐字白名单、三个计量脚本与能力边界；不承诺任何 AIGC 检测分数。规则本身分散在十个基元技能里，本技能只做路由、编排与证据。触发词：去AI味, 降AI率, 降低AIGC, 降AIGC, 去除AI痕迹, 改成人话, 去机器味, AI味, 模板感, 翻译腔, 翻案腔, 破折号滥用, 冒号滥用, 句句同构, 段... |
| **`register-conversion`** | 语体转换/微博/小红书/知乎/公众号 Switch registers, preserve facts · 口语/长篇叙事/学术转科普 · 语体转换：把同一份内容改成目标语体，事实不动。覆盖八种中文语体（口语、知乎、小红书、公众号、学术、文学、微博、长篇叙事）与三种英文语域（学术、技术、博客）的读者、人称、段形、句长、词汇、标点与禁忌，以及转语体的失败模式。触发词：语体转换, 换语体, 小红书, 知乎体, 公众号, 微博体, 文学化, register. |
| **`stance-and-posture-repair`** | 去审计味/评论腔/防御写作 Remove defensive, audit, commentary voices · 承诺腔/自我批评 · 作者姿态层，适用于任何文本：去除审计腔、防御性写作、自我批评、评论腔、开发者腔与承诺腔，保留所有数字、定义、可复现事实、强制声明、零结果与设定报告值的范围条件。六种声音：审计腔（locked/frozen/hashed/verified/post hoc、门禁）、防御腔（does not establish/should not be read as/we do not claim/为完整起见）、自我批评（could not be... |
| **`write-scientific-manuscript`** | 论文逻辑清晰度/作者意图/段落衔接 Scientific clarity, topic sentences · 章节逻辑 · 修复稿件行文的清晰度与逻辑（不限期刊）：先确定作者意图，面向广泛科学读者写作，把逻辑放在最前，使用最简单准确的语言，不随意发明术语，按证据校准主张强度，分轮次修改，按章节适配，并按要求的输出形式交付。附带语言指南与章节逻辑参考。适用于技术正确但难以跟读的段落——主题句被埋没、缺少逻辑衔接、指代含混、抽象名词堆砌。触发词：行文逻辑, 段落难读, 主题句, 逻辑衔接, 指代不清, 术语一致, 语言简化, 分轮修改. |

### <a id="02-manuscript-and-latex"></a>02_Manuscript_and_LaTeX (共 6 项)

| 技能名称 | 功能与触发范围描述 |
|---|---|
| **`intro-drafter`** | 引言撰写/论文第一节 Draft or restructure introductions, six paragraphs · 引言范例/贡献段/贯穿示例 · 引言撰写 引言架构 论文第一节起草 导师级引言指导 |
| **`latex-source-editing`** | LaTeX排版/编译错误/交叉引用/公式表格 .tex debugging, math, booktabs · 数学符号/向量粗体/三线表 · 排版 修改 编写 报错 编译错误 交叉引用 论文排版 宏包 |
| **`manuscript-optimizer`** | 论文重构/证据链/草稿标记 Draft markers, structure, claims, figures · 批量改稿/TODO · 稿件结构与论证的审计与重构：科学问题、主张层级、证据链、章节逻辑、图表、术语、行文是否清晰或彼此脱节。用于句级润色之前。适用于论证不稳定、主张与证据不匹配、章节顺序混乱、术语漂移。触发词：稿件优化, 论证结构, 主张层级, 证据链, 章节逻辑, 术语漂移, 结构审计, 论文重构. |
| **`ml-paper-writing`** | 顶会论文/消融实验 ML papers, baselines, NeurIPS/ICML/ICLR · 投稿清单/ACL/OpenReview/AAAI/EMNLP · 机器学习论文写作 顶会 消融实验设计 |
| **`paper-spine`** | 论文骨架/证据锚定 Ground thesis in verified files and runs · 范文风格学习/转投/证据台账/图文映射/译稿交付/期刊风格 · 论文骨架 证据锚定 论文立论基石 严密论文架构 |
| **`theory-paper-writing`** | 理论论文/样本复杂度/收敛性 ML/stats theorems, bounds, COLT/Annals · 泛化误差界/极小极大下界 · 理论论文写作 理论推导 泛化误差界 收敛性证明 样本复杂度 极小极大下界 |

### <a id="03-review-and-rebuttal"></a>03_Review_and_Rebuttal (共 4 项)

| 技能名称 | 功能与触发范围描述 |
|---|---|
| **`academic-paper-reviewer`** | 科研推进/论文审稿/魔鬼代言人 Adversarial/objective review, panel simulation · 复审/审稿校准/Sprint Contract/编辑决定 · 主稿能影响项目推进时，主 Agent 选择对抗评审或客观评审，核实并筛选影响下一步的意见。正式同行评审可模拟主编、三位领域审稿人和魔鬼代言人，形成编辑决定与修改路线图。评审标准与严重程度沿用 peer-review。 |
| **`peer-review`** | 同行评议/审稿意见 Referee reports, CONSORT/STROBE, major/minor · 报告评审/PRISMA/SPIRIT/ARRIVE/CARE · 同行评议与稿件系统评审：依据 CONSORT/STROBE 等学术标准，对论文方法学、统计有效性与证据链条进行严格评估。 适用场景与触发词：同行评议, 论文审稿, 稿件评审, 审稿意见, 方法学评估, CONSORT, STROBE。 |
| **`pre-submission-reviewer`** | 投稿前预审/投递前自查 Check narrative, prose, evidence, math, LaTeX · 破折号滥用 · 投稿前预审 论文提交前全面审查 投递前自查 |
| **`rebuttal-response`** | 审稿回复/修改说明/返修 Rebuttal strategy, letters, resubmission audit · 审稿人心态/意见分类/回复信模板 · 分析、起草、修改或审计科学同行评审回复信与逐条答辩：审稿意见、回复信、rebuttal、修改说明、引用的稿件改动，以及回复必须与稿件一致的情形。附带分诊与立场、回复模式、最终审计参考。触发词：审稿意见回复, 逐条答辩, rebuttal, 回复审稿人, 修改说明, 返修信, 审稿回复一致性. |

### <a id="04-literature-and-research-design"></a>04_Literature_and_Research_Design (共 9 项)

| 技能名称 | 功能与触发范围描述 |
|---|---|
| **`citation-management`** | 参考文献/补全文献 Verify BibTeX, APA/IEEE/ACM/Nature citations · PubMed检索/谷歌学术/MeSH/PMID/PMCID/DataCite · 参考文献 引文格式 补全文献 整理文献 格式 文献引用 |
| **`claim-source-verification`** | 引文核验/强主张溯源/合作者引文 Check claims against sources, grant locators · 对抗核验/BibTeX工具链/CNKI · 核对稿件中的主张与其所引来源是否相符，在文献检索结果进入草稿前先行验证，并检查代理或合作者提议但缺乏依据的参考文献。附带对抗性验证协议与拒稿分类参考。适用于防止引用幻觉与来源误引。触发词：主张核验, 来源核对, 引用真实性, 文献核验, 防止幻觉引用, 证据对应, 引文支撑. |
| **`deep-research`** | 深度研究/元分析/事实查核 Systematic research, evidence checks · IRB/伦理审批/预注册/文献监测/苏格拉底式追问/GRADE/ROBINS-I/PROSPERO/FINER/文献矩阵/PICOS/PRISMA-P · 研究 深度研究 文獻回顧 文献综述 系统性文献综述 元分析 事实查核 引导研究 梳理前沿 |
| **`idea-evaluator`** | 课题评估/点子把关/研究可行性 Stress-test ideas, fatal flaws, Hamming, lifecycle · 课题评分示例/范式突破案例/汉明问题清单/第一性原理/技术周期/房间里的大象 · 课题评估 点子把关 导师级评估 研究可行性评估 |
| **`literature-review`** | 文献综述/空白分析 Systematic multi-database review, synthesis · 数据库检索式/PICO · 系统性学术文献综述：跨多个核心数据库执行文献收集、证据综合、研究脉络梳理与空白分析。 适用场景与触发词：文献综述, 系统性文献回顾, 研究现状梳理, 文献脉络分析, 领域进展综述。 |
| **`nature-reader`** | 双语论文精读/全文翻译 Source-grounded bilingual paper reading · 图表裁切/公式转录/扫描版论文/OCR/IMRaD · 双语论文精读 论文对照阅读 全文翻译、中英文对照、论文精读 |
| **`paper-lookup`** | 论文查询/下载渠道 API接入 DOI, arXiv, OpenAlex, Crossref, S2, Unpaywall · uv环境/文献API密钥/bioRxiv/medRxiv/PMC/Semantic Scholar/CORE/PubMed · 论文元数据与全文多源快速检索：根据 DOI、arXiv ID 或标题秒级定位论文信息与下载渠道。 适用场景与触发词：论文快速查找, doi查询, 获取论文全文, 论文下载链接, 论文元数据。 |
| **`pyzotero`** | Zotero文献库/文献同步 Manage items, tags, PDFs, notes via API · 保存的搜索/附件同步/CSL-JSON · 文献库 导入 条目 文献同步 |
| **`scientific-critical-thinking`** | 批判性思维/识别偏倚/假说 Audit validity, confounders, competing hypotheses · 逻辑谬误/证据等级/HARKing · 批判性思维 科学质疑 论证严谨性 实验设计把关 识别偏倚 |

### <a id="05-statistics-and-math-theory"></a>05_Statistics_and_Math_Theory (共 5 项)

| 技能名称 | 功能与触发范围描述 |
|---|---|
| **`identification-proofs`** | 识别证明/点识别 Causal/econometric identification, bounds, rank, exclusion · 部分识别/正则条件/LATE/BLP/ATT · 识别证明 因果识别证明 点识别与边界推导 |
| **`proof-architect`** | 数学证明/引理分解/推导 Proof DAG, theorems, stepwise algebra · 逐步代数 · 证明结构规划 引理分解 定理证明架构 |
| **`statistical-analysis`** | 假设检验/数据分布/统计报告 Test choice, power, effect size, APA · 功效分析/样本量/方差齐性/ANOVA/ROPE/HDI/McNemar · 向导式统计检验方法选择与规范报告：针对数据分布特征选择正确检验方法，并生成符合 APA 标准的报告。 适用场景与触发词：统计检验选型, 假设检验指南, 差异显著性检验, apa统计报告, 统计选型建议。 |
| **`statistical-methodology-study`** | 统计方法/仿真/渐近正态 DGP, estimands, asymptotics, Monte Carlo benchmarks · 仿真结果核验 · 统计方法论全流程研究：问题形式化（DGP/目标参数）、估计量与算法设计、渐近理论分析（一致性/渐近正态/极小极大）及结果链条校验。 |
| **`sympy`** | 符号计算/泰勒级数 Python exact algebra, calculus, matrices, solve · 力学/lambdify/SVD/奇异值分解 · Python 符号代数与符号数学计算库：支持精确微积分、矩阵代数、符号方程求解、泰勒级数展开及定理公式验证。 适用场景与触发词：sympy, 符号计算, 符号代数, 符号微积分, 符号求导, 方程求解, 矩阵化简, 理论推导计算。 |

### <a id="06-econometrics-and-causal-inference"></a>06_Econometrics_and_Causal_Inference (共 4 项)

| 技能名称 | 功能与触发范围描述 |
|---|---|
| **`aer-replication`** | AER复现包/计量复现 Assemble or audit AEA replication packages · 数据可用性声明/openICPSR · 可重复性 实证代码复现 计量复现检验 |
| **`causal-inference-mixtape`** | 因果推断/潜在结果 DAG, matching, DID, event study, panel, IV, RDD, SCM · 交错DID/TWFE/Callaway/双重差分/合成控制/断点回归/工具变量/事件研究/McCrary/PSM/2SLS/倾向得分匹配/HonestDiD/GMM/DDD/三重差分/DIDmultiplegt/SDID/合成双重差分 · 因果推断 潜在结果框架 因果图 混杂控制 |
| **`empirical-analysis-workflows`** | 实证分析/多模型回归表 R/Python econometrics, causal ML workflows · 双重机器学习/DML/流行病学/稳健性检验/描述统计/Table 1/CATE/TMLE/IPW/MICE/多重插补/异质性分析 · R 与 Python 端到端实证计量与因果机器学习分析全流程（数据清洗、描述统计、多模型回归表、稳健性检验）。 |
| **`p-hacking-immunization`** | 防p-hacking/多元宇宙 Pre-analysis cards, specification curves, Romano-Wolf · 稳健性曲线/多重检验 · 显著性钓鱼 值操纵防范 多元宇宙分析 稳健性曲线 |

### <a id="07-statistical-computing-and-ml"></a>07_Statistical_Computing_and_ML (共 8 项)

| 技能名称 | 功能与触发范围描述 |
|---|---|
| **`aeon`** | 时序机器学习/异常检测 Time series classification, regression, clustering · DTW/时序分割/相似序列搜索/时间序列预测/ROCKET/UCR · 时间序列机器学习与深度学习工具箱：专为时间序列分类、聚类、异常检测及早熟预测算法实现而设计。 适用场景与触发词：aeon, 时间序列机器学习, 时序分类, 时序聚类, 序列异常检测。 |
| **`parallel-computing`** | 并行/GPU加速 R/Python/C++, RNG, joblib, MPI, CUDA/CuPy/PyTorch · cuDF/cuML/cuGraph/Numba/cuCIM/cuSpatial/cuVS/cuxfilter/KvikIO/RAFT/Warp/RAPIDS · 多核 CPU 与集群多进程并行计算加速：利用 multiprocessing、joblib 与 MPI 实现任务的高效并行加速。 适用场景与触发词：并行计算, 多进程加速, joblib多核, 批量任务并行, 计算吞吐优化。 |
| **`pymc`** | 贝叶斯建模/后验分布 Hierarchical models, NUTS MCMC, VI, LOO/WAIC · 采样发散/R-hat/先验分布/ADVI/ESS · 现代贝叶斯统计建模与概率编程：构建层次贝叶斯模型、执行 NUTS MCMC 采样与模型比较 (WAIC/LOO)。 适用场景与触发词：pymc, 贝叶斯建模, mcmc采样, 层次模型, 概率编程, 后验分布分析。 |
| **`pytorch-lightning`** | 深度学习/混合精度 PyTorch Trainer, LightningModule, DDP/FSDP · EarlyStopping/ModelCheckpoint/LightningDataModule/DeepSpeed/SLURM/TensorBoard/WandbLogger · 结构化 PyTorch 深度学习开发范式：将模型解耦为 LightningModule 与 Trainer，一键开启多卡 DDP 与混合精度。 适用场景与触发词：pytorch lightning, 深度学习工程化, 多卡ddp训练, 混合精度训练, 训练流水线。 |
| **`scikit-learn`** | 经典机器学习/交叉验证 Python pipelines, CV, clustering, PCA, tuning · 标准化/独热编码/随机森林/SVM/KMeans/DBSCAN/OneHotEncoder/ColumnTransformer/GridSearchCV/ROC/AUC/HDBSCAN · Python 经典机器学习核心算法库：监督与无监督学习、分类、回归、聚类、交叉验证及特征降维流水线。 适用场景与触发词：scikit-learn, 机器学习基础库, 随机森林, 交叉验证, 特征工程管道, 聚类回归。 |
| **`statsmodels`** | 统计建模/回归诊断 OLS, GLM, mixed effects, ARIMA/VAR in Python · Logit/Probit/异方差/VIF/HAC/SARIMAX/AIC/GLS/WLS · 经典统计与计量经济学推断建模：提供详尽的 OLS 回归诊断、GLM 广义线性模型、ARIMA 时间序列分析与参数检验表。 适用场景与触发词：statsmodels, 经典统计建模, ols线性回归, 计量经济学回归, 时间序列arima, 回归诊断。 |
| **`timesfm-forecasting`** | 零样本时序预测/能耗 Zero-shot univariate forecasting with TimesFM · 时序缺失值/XReg/OOM · Google TimesFM 零样本时间序列预测大模型：无需训练微调，直接对销售、传感器、能耗等单变量时序进行高精度外推。 适用场景与触发词：timesfm, 零样本时序预测, 时序大模型, 趋势外推, 销量传感器预测。 |
| **`torch-geometric`** | 图神经网络/节点分类 PyG message passing, GCN/GAT/GraphSAGE · 异构图/GNNExplainer/链接预测/HeteroData/NeighborLoader · PyTorch Geometric (PyG) 工业级图神经网络库：构建节点分类、边预测、图分类及大规模分子拓扑网络深度模型。 适用场景与触发词：torch-geometric, pyg, 图神经网络, gnn模型开发, 图卷积网络, 拓扑图深度学习。 |

### <a id="08-grants-and-proposals"></a>08_Grants_and_Proposals (共 5 项)

| 技能名称 | 功能与触发范围描述 |
|---|---|
| **`grant-proposal-craft`** | 申报书通用工序/评分表 Grant triage, locators, rubric, evidence, narrative · 模板映射/大纲冻结 · 基金与人才类项目申报书通用工序与类型路由：申报前判断与赛道布局、评分表反推、三层读者与阅读成本、主张溯源与不自评、摘要结构、成果叙事、未来工作与会评答辩门禁。 |
| **`nature-proposal-writer`** | 开题报告/研究计划 Evidence-based research and thesis proposals, opening reports · 引文重编号/降承诺/开题评分 · 学位论文开题报告、研究计划书与证据优先提案撰写。 |
| **`nsfc-write`** | 国自然标书/限项/青年/面上/重点 NSFC grant outline, sections, figures · 立项依据/关键科学问题/技术路线/创新点/技术路线图/科学假设/研究基础/JCR/期刊分级 · 国家自然科学基金项目类档案（青年/面上/重点/区域联合）：官方提纲结构约束、合规与限项核查、写作范式及专项章节路由。 |
| **`talent-program-application`** | 人才项目申报/代表作/海优/优青/杰青/长江 Talent grants, rubrics, papers, defence · 青A/青B/青拔/万人 · 人才项目类型档案（海外优青、优青/青B、杰青/青A、长江学者、万人/青拔）：评分构成、字段口径、代表作选择、附件清单与答辩要点。 |
| **`write-grant-proposal`** | 重点研发计划/省基金/揭榜挂帅 Non-NSFC grants, provincial funds · 验收指标/进度安排/需求分析 · 非 NSFC 重大专项、省市基金、重点研发与揭榜挂帅申报书撰写总控。 |

### <a id="09-figures-slides-and-documents"></a>09_Figures_Slides_and_Documents (共 9 项)

| 技能名称 | 功能与触发范围描述 |
|---|---|
| **`ai-visual-assets`** | 科研示意图/概念图 Scientific concept schematics, non-data illustrations, style locks · 海报视觉元素 · 生成 示意图 概念图 配图 |
| **`diagrams-as-code`** | 流程图/架构图 Mermaid, Graphviz, sequence and ER diagrams · 象限图/XY图/饼图/Git分支图/时间线/ZenUML/块图/数据包图/需求图/桑基图/Sankey/甘特图/Gantt/思维导图/时序图/雷达图/看板/C4/矩形树图/状态图/类图/用户旅程/ADR · 用文本定义图表：Mermaid/Graphviz 的语法、主题、拆分与导出。触发词：mermaid, graphviz, 流程图, 架构图, 时序图. |
| **`document-to-markdown`** | 文档转Markdown/表格保真 PDF/DOCX/PPTX/XLSX/HTML/OCR/audio · MarkItDown/EPUB/YouTube · 任意格式转结构化 Markdown：格式覆盖、表格保真、OCR 回退、有损时拒绝。触发词：转Markdown, PDF转MD, 文档解析. |
| **`figure-pipeline`** | 论文配图/规划/多面板主图 Plot panels, sync claims and legends · 参考图复刻/图件目检/多面板布局 · 从数据与参考图到可复现成图的管线：清单、渲染、目检验收。触发词：论文配图, 科研配图, 多面板主图, 参考图复刻. |
| **`latex-posters`** | 学术海报/展板 LaTeX conference posters, beamerposter, baposter, tikzposter · 海报分栏/海报内容精简/海报验收/无障碍配色 · 学术海报 会议海报 海报排版 展板 |
| **`office-documents`** | Office交付件 Word/docx, Excel/xlsx, PowerPoint/pptx, PDF editing, QA · 工作簿/修订痕迹/公式重算/水印/PDF拆分/演讲者备注/AcroForm/批注 · Office 与 PDF 交付件全生命周期读写与审计：Word (.docx)、Excel (.xlsx)、PowerPoint (.pptx) 与 PDF。 |
| **`paper-to-deck`** | 论文转组会PPT/术语账本 Paper or notes to editable Chinese seminar slides · 组会原图提取/临床论文汇报 · 论文→中文组会 deck 管线：论文类型识别、弧线、术语账本、成稿审计。触发词：论文转PPT, 组会PPT, 文献汇报. |
| **`plot-specs`** | 期刊配图规范/字号 Figure widths, DPI, vector, colorblind palettes · 色盲友好配色/Matplotlib/TIFF/CMYK/rcParams · 期刊配图规格、配色、字号、多面板、绘图库配方。触发词：科学可视化, 论文配图, 统计图表, 多面板. |
| **`talk-decks`** | 学术汇报/会议报告/答辩PPT Talks, talent defence, Beamer, slide budget, Q&A · 演讲节奏/幻灯片布局/报告类型/幻灯片图表/放映目检/时间分配/排练超时/PowerPoint设计 · 学术汇报 答辩 组会 幻灯片 会议报告 |

### <a id="10-code-and-workflow-discipline"></a>10_Code_and_Workflow_Discipline (共 6 项)

| 技能名称 | 功能与触发范围描述 |
|---|---|
| **`code-review`** | 代码审查/极简代码/内存泄漏 PR/diff bugs, edge cases, Karpathy minimal edits · 过度工程/越界错误/useEffect · 资深工程师级代码审查与架构重构建议：针对代码可读性、边界异常处理、内存泄漏与安全漏洞提供落地改进方案。 适用场景与触发词：代码审查, code review, 代码异味排查, 架构设计评审, 潜在bug审查。 |
| **`planning-with-files`** | 文件化规划/进度跟踪 Multi-step task_plan, findings, progress files · 拆解项目/多步骤规划/上下文工程/阶段跟踪 · 任务规划 项目计划 制定计划 分解任务 多步骤规划 进度跟踪 文件规划 帮我规划 拆解项目 |
| **`project-organization`** | 目录组织/新建项目/整合/收尾 Repo layout, consolidate docs/code · 任务收尾/证据交接/目录瘦身/文档合并 · 决定项目里各内容的位置——从第一次提交起就适用：新建项目或新研究方向时、决定是否需要新文件/目录/模块/顶层目录时、新增第二个实验或第二种语言时、目录已经开始走样时、或布局与项目实际形态不再匹配时。涵盖默认形态、区分"归档习惯"与"有依赖的结构"、让每个东西停在其内容所描述的层级，以及修复已积累会话/轮次/阶段杂物的目录树。整理、清理及开发成果并入现有结构时均执行下列规则，合并和收尾细节见对应指南。 |
| **`repomix`** | 代码仓库打包 Pack repo into one AI-friendly Markdown/XML file · 整库上下文/打包目录 · 整库代码与上下文 AI 极速打包器：将整个代码仓库或多级目录打包为 AI 友好的单个 Markdown/XML 结构文件。 适用场景与触发词：repomix, 代码库打包, 仓库上下文导出, 单文件代码dump, 全库投喂ai。 |
| **`safe-destructive-changes`** | 批量删除/危险操作回滚 Rename, migrate, baseline, rollback · 路径核对/批量改名 · 在执行任何规模化、破坏性或难以回退的操作之前（批量删除、移动、改名、覆盖、就地重写、依赖或语言迁移、跨多文件批改）：先取基线、先定回滚方案、每条删除都要能用一句话证明其安全。适用于一次改动触及大量路径、即将覆盖或删除内容、或"反正能回退"正在代替论证的场景。不用于决定事后重新验证的范围。 |
| **`verification-discipline`** | 运行前/增量验证 Preflight checks, verification scope, check reliability · 依赖分类/如实报告 · 工程与研究验证纪律：运行前一致性检查、依赖范围界定、增量验证与诚实报告可信度边界。 |

### <a id="meta"></a>meta — 独立元技能 (共 1 项)

> 独立于全部领域分类之外，专用于治理技能库自身文档（`SKILL.md`、`references/`、分类、索引与软链）。

| 技能名称 | 功能与触发范围描述 |
|---|---|
| **`skill-library-architecture`** | 技能库重构/软链/触发词 Skill discovery, orthogonality, split/merge, budget, CI · 原子化拆分/跨端挂载/渐进披露 · 独立于全部领域分类的技能库元技能，专用于处理技能相关文档（SKILL.md、references/、分类体系、索引、许可矩阵与跨端软链）：作用对象正交切分、原子化拆分重组（功能并集守恒）、客户端注入预算与仓库 CI 治理。 |

