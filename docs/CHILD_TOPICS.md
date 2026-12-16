# 子文档主题与入口对照

覆盖 57 个技能的 625 份 Markdown 子文档，含 226 条经校验的直达路径。排除技能入口和生成的本地目录。由 `python3 scripts/child_topics.py --write` 更新。

主题取自前两个有内容的标题，缺失时用文件名。直达词同时出现在父描述与正文链接中。末列是按标题加权筛选、父描述未包含的缩写或混合大小写专名，按频次初筛，最多列三项。候选可能只是案例用词或内部标志，不自动加入提示词。空白不代表没有其他同义表达。

## academic-writing-standards

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [references/text-edit-contract.md](../categories/01_Text_Editing_Primitives/academic-writing-standards/references/text-edit-contract.md) | text-edit-contract — 编辑行为本身的契约 · 这个技能负责什么 | 编辑契约/最小改写/信息守恒/证据分级 |  |

## de-ai-tone

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [NOTICE.md](../categories/01_Text_Editing_Primitives/de-ai-tone/NOTICE.md) | Third-party notice · Rule set and measurement code — MIT |  |  |
| [examples/chinese.md](../categories/01_Text_Editing_Primitives/de-ai-tone/examples/chinese.md) | 中文示例 — 改写前后 · 示例 1：非虚构段落的完整白名单改写 |  |  |
| [examples/english.md](../categories/01_Text_Editing_Primitives/de-ai-tone/examples/english.md) | English Examples — Before and After · Example 1: A source that is almost all puffery |  | FluSight |
| [references/RESEARCH.md](../categories/01_Text_Editing_Primitives/de-ai-tone/references/RESEARCH.md) | AI 中文写作特征实测 · 方法 |  | GPT, DeepSeek |
| [references/detection-scoring-zh.md](../categories/01_Text_Editing_Primitives/de-ai-tone/references/detection-scoring-zh.md) | 中文 AI 味检测与自检评分 · 两层信号，不能混用 | AI痕迹评分/AIGC |  |
| [references/primitives/heading-and-list-hygiene.md](../categories/01_Text_Editing_Primitives/de-ai-tone/references/primitives/heading-and-list-hygiene.md) | heading-and-list-hygiene — 标题、列表与块结构层 · 拥有 / 不拥有 | 标题与列表 |  |
| [references/primitives/lexicon-deflation.md](../categories/01_Text_Editing_Primitives/de-ai-tone/references/primitives/lexicon-deflation.md) | lexicon-deflation — 词、固定搭配、词组的去膨胀 · 拥有 / 不拥有 | 空洞套话 |  |
| [references/primitives/paragraph-opening-repair.md](../categories/01_Text_Editing_Primitives/de-ai-tone/references/primitives/paragraph-opening-repair.md) | paragraph-opening-repair — 段首与段落单位 · 拥有 / 不拥有 | 段首 |  |
| [references/primitives/punctuation-discipline.md](../categories/01_Text_Editing_Primitives/de-ai-tone/references/primitives/punctuation-discipline.md) | punctuation-discipline — 标点与排版记号层 · 拥有 / 不拥有 | 标点滥用 |  |
| [references/primitives/rhetoric-repair.md](../categories/01_Text_Editing_Primitives/de-ai-tone/references/primitives/rhetoric-repair.md) | rhetoric-repair — 论证框架与修辞格 · 拥有 / 不拥有 |  |  |
| [references/primitives/sentence-chain-repair.md](../categories/01_Text_Editing_Primitives/de-ai-tone/references/primitives/sentence-chain-repair.md) | sentence-chain-repair — 句间关系：相邻句之间怎么排 · 拥有 / 不拥有 | 句链 | AWS |
| [references/primitives/sentence-syntax-repair.md](../categories/01_Text_Editing_Primitives/de-ai-tone/references/primitives/sentence-syntax-repair.md) | sentence-syntax-repair — 句内句法：从句结构与动词还原 · 拥有 / 不拥有 | 名词化 |  |
| [references/research-method.md](../categories/01_Text_Editing_Primitives/de-ai-tone/references/research-method.md) | Evidence, method, and its limits · Design |  | GPT |
| [references/rules-zh.md](../categories/01_Text_Editing_Primitives/de-ai-tone/references/rules-zh.md) | 去AI味 · 有风格参考时先读它 | 翻译腔 | AWS |
| [scripts/README.md](../categories/01_Text_Editing_Primitives/de-ai-tone/scripts/README.md) | Measurement scripts · Ratio convention — read this first |  |  |
| [scripts/fixtures/ai/sample-a.md](../categories/01_Text_Editing_Primitives/de-ai-tone/scripts/fixtures/ai/sample-a.md) | 测试样本 A |  |  |
| [scripts/fixtures/human/sample-b.md](../categories/01_Text_Editing_Primitives/de-ai-tone/scripts/fixtures/human/sample-b.md) | 测试样本 B |  |  |

## stance-and-posture-repair

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [references/worked-examples.md](../categories/01_Text_Editing_Primitives/stance-and-posture-repair/references/worked-examples.md) | Worked examples · Audit voice | 承诺腔/自我批评 |  |

## write-scientific-manuscript

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [references/language-guide.md](../categories/01_Text_Editing_Primitives/write-scientific-manuscript/references/language-guide.md) | Clear Scientific Language Guide · Prefer direct constructions |  |  |
| [references/section-logic.md](../categories/01_Text_Editing_Primitives/write-scientific-manuscript/references/section-logic.md) | Section Logic Patterns · Abstract | 章节逻辑 |  |

## intro-drafter

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [references/contribution-patterns.md](../categories/02_Manuscript_and_LaTeX/intro-drafter/references/contribution-patterns.md) | Contribution-paragraph patterns · Canonical structure | 贡献段 |  |
| [references/evidence-discipline.md](../categories/02_Manuscript_and_LaTeX/intro-drafter/references/evidence-discipline.md) | Evidence discipline · Legitimate sources and the evidence hierarchy |  |  |
| [references/flowchart.md](../categories/02_Manuscript_and_LaTeX/intro-drafter/references/flowchart.md) | The six-paragraph Introduction flowchart · Chain of reasoning |  |  |
| [references/paper-types.md](../categories/02_Manuscript_and_LaTeX/intro-drafter/references/paper-types.md) | Paper-type positioning: Technique versus New Problem/Setting · Why positioning matters |  | SQL, LEAD, AFlow |
| [references/prose-delivery.md](../categories/02_Manuscript_and_LaTeX/intro-drafter/references/prose-delivery.md) | Prose delivery discipline · What the user receives |  |  |
| [references/running-example.md](../categories/02_Manuscript_and_LaTeX/intro-drafter/references/running-example.md) | Running example design · What a running example is | 贯穿示例 | SQL, JOIN |
| [references/worked-examples.md](../categories/02_Manuscript_and_LaTeX/intro-drafter/references/worked-examples.md) | Worked Introduction outlines (internal planning only) · How to read these examples | 引言范例 | SQL, AFlow, LEAD |

## latex-source-editing

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [references/math-notation-standards.md](../categories/02_Manuscript_and_LaTeX/latex-source-editing/references/math-notation-standards.md) | LaTeX Math and Notation Standards · Display vs. Inline Selection and Vertical Hygiene | 数学符号/向量粗体 |  |
| [references/math-writing-practice.md](../categories/02_Manuscript_and_LaTeX/latex-source-editing/references/math-writing-practice.md) | Math Writing Practice · Reference Rules |  |  |
| [references/table-formatting.md](../categories/02_Manuscript_and_LaTeX/latex-source-editing/references/table-formatting.md) | Academic LaTeX Table Formatting Guide · The Golden Rules of Academic Tables | 三线表 |  |

## manuscript-optimizer

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [references/draft-marker-discipline/guide.md](../categories/02_Manuscript_and_LaTeX/manuscript-optimizer/references/draft-marker-discipline/guide.md) | Draft Marker Discipline · When To Use | TODO |  |
| [references/draft-marker-discipline/references/scripted-edit-safety.md](../categories/02_Manuscript_and_LaTeX/manuscript-optimizer/references/draft-marker-discipline/references/scripted-edit-safety.md) | Scripted Edit Safety · Rule 1: every substitution asserts its hit count | 批量改稿 |  |

## ml-paper-writing

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [references/checklists.md](../categories/02_Manuscript_and_LaTeX/ml-paper-writing/references/checklists.md) | Conference Paper Checklists · NeurIPS Paper Checklist | 投稿清单/ACL | IRB |
| [references/citation-workflow.md](../categories/02_Manuscript_and_LaTeX/ml-paper-writing/references/citation-workflow.md) | Citation Management & Hallucination Prevention · Why Citation Verification Matters |  | APIs, CrossRef, SemanticScholar |
| [references/reviewer-guidelines.md](../categories/02_Manuscript_and_LaTeX/ml-paper-writing/references/reviewer-guidelines.md) | Reviewer Guidelines & Evaluation Criteria · Universal Evaluation Dimensions | OpenReview |  |
| [references/sources.md](../categories/02_Manuscript_and_LaTeX/ml-paper-writing/references/sources.md) | Source Bibliography · Writing Philosophy & Guides |  | APIs, COLM, CrossRef |
| [references/workflows-and-templates.md](../categories/02_Manuscript_and_LaTeX/ml-paper-writing/references/workflows-and-templates.md) | ML Paper Writing — Repository, Template & Conversion Workflows | AAAI/EMNLP |  |
| [references/writing-guide.md](../categories/02_Manuscript_and_LaTeX/ml-paper-writing/references/writing-guide.md) | ML Paper Writing Philosophy & Best Practices · The Narrative Principle |  |  |
| [templates/README.md](../categories/02_Manuscript_and_LaTeX/ml-paper-writing/templates/README.md) | LaTeX Templates & Compilation Guide for ML/AI Conferences |  | COLM, IDEs |

## paper-spine

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [NOTICE.md](../categories/02_Manuscript_and_LaTeX/paper-spine/NOTICE.md) | 第三方声明：PaperSpine CLI · 为什么随技能分发 |  |  |
| [agents/research-exemplar.md](../categories/02_Manuscript_and_LaTeX/paper-spine/agents/research-exemplar.md) | Exemplar Learner Agent |  |  |
| [agents/research-scene.md](../categories/02_Manuscript_and_LaTeX/paper-spine/agents/research-scene.md) | Scene Analyst Agent |  |  |
| [agents/research-sota.md](../categories/02_Manuscript_and_LaTeX/paper-spine/agents/research-sota.md) | SOTA Mapper Agent |  |  |
| [agents/reviewer-evidence.md](../categories/02_Manuscript_and_LaTeX/paper-spine/agents/reviewer-evidence.md) | Evidence Reviewer Agent |  |  |
| [agents/reviewer-method.md](../categories/02_Manuscript_and_LaTeX/paper-spine/agents/reviewer-method.md) | Method Reviewer Agent |  |  |
| [agents/reviewer-writing.md](../categories/02_Manuscript_and_LaTeX/paper-spine/agents/reviewer-writing.md) | Writing Reviewer Agent |  |  |
| [references/adaptive-shadow.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/adaptive-shadow.md) | Adaptive Research and Obligation Shadow · Boundary |  |  |
| [references/assertive-scientific-writing.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/assertive-scientific-writing.md) | Assertive Scientific Writing · Direct by Default |  |  |
| [references/asset-selection.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/asset-selection.md) | Existing Scientific Asset Selection · Authority and default |  |  |
| [references/audit.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/audit.md) | Audit Stage · Purpose |  |  |
| [references/build.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/build.md) | Build Stage · Purpose |  |  |
| [references/citation-support-bank.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/citation-support-bank.md) | Citation Support Bank · Scope-Aware Counts |  | MCP |
| [references/citation.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/citation.md) | Citation Stage · Purpose |  | MCP |
| [references/contribution.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/contribution.md) | Contribution-First · The Contribution-First Hard Rule |  |  |
| [references/current-method-routing.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/current-method-routing.md) | Apply the original methods in the current host · Obtain the methods from the same task |  |  |
| [references/deep-imitation-protocol.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/deep-imitation-protocol.md) | Deep Imitation Protocol · What "Learning From Papers" Means |  |  |
| [references/deep-reading.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/deep-reading.md) | Deep Reading & Cross-Paper Synthesis · Pass 1: Paper Skeleton + Context Map (per paper) |  | FAT, NON-NEGOTIABLE |
| [references/editorial-completeness.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/editorial-completeness.md) | Editorial Completeness and Manuscript Scale · North Star |  |  |
| [references/evidence-grounded-review.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/evidence-grounded-review.md) | Evidence-Grounded Review Protocol · Controlling rule |  |  |
| [references/execution-efficiency.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/execution-efficiency.md) | Execution Efficiency and Exact Reuse · One-Read Instruction Set |  |  |
| [references/exemplar-learning-dossier.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/exemplar-learning-dossier.md) | Exemplar Learning Dossier · Goal |  |  |
| [references/figure-reference-mapping.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/figure-reference-mapping.md) | Reference-Figure Mapping and Neutral Background · Map the Scientific Job Before Generation | 图文映射 |  |
| [references/figure-story.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/figure-story.md) | Figure Story: Scientific Images as First-Class Evidence |  | PaperFigure |
| [references/humanize-calibration.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/humanize-calibration.md) | Authorial Voice Restoration Evaluation · Primary evaluation set |  |  |
| [references/humanize.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/humanize.md) | Authorial Voice Restoration · Purpose and boundary |  |  |
| [references/intake.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/intake.md) | Intake Stage · Purpose |  |  |
| [references/intent-configuration.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/intent-configuration.md) | 首句意图到配置草案 · 提取顺序 |  |  |
| [references/interaction-policy.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/interaction-policy.md) | Interaction Authority and Local Delegation · Current host authority |  |  |
| [references/interactive-intake.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/interactive-intake.md) | Interactive Intake · Question Order |  | LAUNCHER, USERPROFILE |
| [references/journal-learning.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/journal-learning.md) | Journal learning for the current host workflow · Saved preferences and two useful reading sets |  |  |
| [references/journal-style-analysis.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/journal-style-analysis.md) | Journal Style Analysis — Detailed Templates · Template JS-1: Section Length Distribution | 期刊风格 | FAT |
| [references/journal-transfer.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/journal-transfer.md) | Journal Transfer and Resubmission · Preserve the paper identity | 转投 |  |
| [references/latex-source-control.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/latex-source-control.md) | LaTeX Source Control Workflow · Goal |  |  |
| [references/latex.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/latex.md) | LaTeX Stage · Current host application |  | DOCX |
| [references/local-reference-ingestion.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/local-reference-ingestion.md) | Local Reference Ingestion · Modes |  |  |
| [references/logic-transfer-audit.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/logic-transfer-audit.md) | Logic Transfer Audit · Purpose |  |  |
| [references/manuscript-format.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/manuscript-format.md) | Target-venue manuscript assembly · Establish the intended format |  | DOCX, CSL |
| [references/motivation-thread-writing.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/motivation-thread-writing.md) | Motivation-Thread Writing · Core Idea |  |  |
| [references/open-release-interface.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/open-release-interface.md) | Open Release Beta Integration Interface · Discovery |  |  |
| [references/open-release.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/open-release.md) | Open Release Beta · Interface |  |  |
| [references/orchestrator-branch-map.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/orchestrator-branch-map.md) | Orchestrator Stage Map · Current Host Work and Review |  |  |
| [references/paper-spine-production-protocol.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/paper-spine-production-protocol.md) | PaperSpine 17-step production protocol · How the host uses it |  | DOCX |
| [references/phase-contracts.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/phase-contracts.md) | Minimal Phase Contracts · Canonical host-to-Runner stage contract |  |  |
| [references/platform-cnki.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/platform-cnki.md) | CNKI Observation Record (Legacy Compatibility) |  | CNKI |
| [references/platform-general.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/platform-general.md) | External Detector Observation (Legacy Compatibility) |  |  |
| [references/platform-weipu.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/platform-weipu.md) | Weipu Observation Record (Legacy Compatibility) |  |  |
| [references/product-runner-host-route.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/product-runner-host-route.md) | Canonical ProductRunner Host Route · Installed host transport when MCP tools are not exposed |  | MCP, ProductRunner, DOCX |
| [references/product-v1-workflow.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/product-v1-workflow.md) | Public host workflow and task files · Invocation update preflight |  | MCP, DOCX |
| [references/publication-cycle-contracts.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/publication-cycle-contracts.md) | Publication Cycle Contracts · publication_target_profile.json |  |  |
| [references/publication-cycle-interface.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/publication-cycle-interface.md) | Publication Cycle Integration Interface · Discovery and transport |  |  |
| [references/publication-cycle.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/publication-cycle.md) | Publication Cycle · Route |  |  |
| [references/publication-surface.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/publication-surface.md) | Publication Surface Scrub |  |  |
| [references/publication-target-profile.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/publication-target-profile.md) | Publication Target Profile · Evidence streams |  |  |
| [references/research.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/research.md) | Research and supplied-evidence writing |  |  |
| [references/respond.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/respond.md) | Review, Revision, and Rebuttal Cycle · Output layout |  |  |
| [references/results-validation.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/results-validation.md) | Results-as-Validation · The Core Rule |  |  |
| [references/resume.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/resume.md) | Resume / Continue From Checkpoint · Choose the existing authority first |  | ProductRunner |
| [references/review-policy.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/review-policy.md) | Review Policy and Agent Autonomy · Balanced (default) |  |  |
| [references/reviewer-audit.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/reviewer-audit.md) | Reviewer-Aware Audit · Why this step exists |  |  |
| [references/rewrite-matrix.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/rewrite-matrix.md) | Rewrite Matrix Workflow · Principle |  |  |
| [references/rewrite.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/rewrite.md) | Rewrite Stage · Purpose |  |  |
| [references/round1-literature-revision.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/round1-literature-revision.md) | Round 1: Literature-Informed Revision — Detailed Instructions |  |  |
| [references/round2-journal-revision.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/round2-journal-revision.md) | Round 2: Journal-Conformity Revision — Detailed Instructions |  |  |
| [references/round3-latex-polish.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/round3-latex-polish.md) | Round 3: LaTeX Conversion + Native English Polishing — Detailed Instructions |  |  |
| [references/round4-template-integration.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/round4-template-integration.md) | Round 4: Template Integration, Compilation and Page Verification |  |  |
| [references/scenario-competition.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/scenario-competition.md) | Scenario: Competition · Official Sources |  |  |
| [references/scenario-conference.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/scenario-conference.md) | Scenario: Conference · Official Sources |  |  |
| [references/scenario-journal.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/scenario-journal.md) | Scenario: Journal · Official Sources |  |  |
| [references/scenario-report-review.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/scenario-report-review.md) | Scenario: Report Or Review · Official Sources |  |  |
| [references/scientific-evidence-ledger.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/scientific-evidence-ledger.md) | Scientific Evidence Ledger · Lifecycle In The Real Research Workflow | 证据台账 |  |
| [references/scientific-figure-workflow.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/scientific-figure-workflow.md) | Scientific figures in the current host workflow |  | GPT |
| [references/semantic-confirmation.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/semantic-confirmation.md) | Semantic Confirmation · Inputs |  |  |
| [references/style-learning-workflow.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/style-learning-workflow.md) | Style Learning Workflow · Goal | 范文风格学习 |  |
| [references/submission-metadata.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/submission-metadata.md) | Submission Metadata |  |  |
| [references/submission.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/submission.md) | Target-Specific Submission Bundle · Existing ProductRunner task |  | ProductRunner, PaperFigure |
| [references/suite-map.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/suite-map.md) | Suite Map · Supplementary Deep-Revision Methods |  |  |
| [references/supplement-evidence-index.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/supplement-evidence-index.md) | Supplement evidence index |  |  |
| [references/target-journal-research.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/target-journal-research.md) | Target Journal Research · Purpose |  |  |
| [references/task-genre-research.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/task-genre-research.md) | Task-Genre Research · Core Principle |  |  |
| [references/translate.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/translate.md) | Translate Stage · Purpose |  |  |
| [references/translation-package.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/translation-package.md) | Translation Package Coverage · Required Folder | 译稿交付 |  |
| [references/update.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/update.md) | PaperSpine5 invocation checks and updates · Stable channel and platform selection |  |  |
| [references/upstream-review-protocols.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/upstream-review-protocols.md) | Upstream Review Protocol Provenance |  |  |
| [references/usage-telemetry.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/usage-telemetry.md) | Usage Telemetry |  |  |
| [references/version-requirements.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/version-requirements.md) | Version Requirement Carry-Forward · Rule |  |  |
| [references/visual-readiness-gate.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/visual-readiness-gate.md) | Visual Readiness Gate · Current host visual inspection |  |  |
| [references/writing-rationale-matrix.md](../categories/02_Manuscript_and_LaTeX/paper-spine/references/writing-rationale-matrix.md) | Writing Rationale Matrix · Principle |  |  |

## academic-paper-reviewer

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [agents/devils_advocate_reviewer_agent.md](../categories/03_Review_and_Rebuttal/academic-paper-reviewer/agents/devils_advocate_reviewer_agent.md) | Devil's Advocate Reviewer Agent — Paper Review Devil's Advocate · Role Definition |  |  |
| [agents/domain_reviewer_agent.md](../categories/03_Review_and_Rebuttal/academic-paper-reviewer/agents/domain_reviewer_agent.md) | Domain Reviewer Agent (Peer Reviewer 2) · Role & Identity |  |  |
| [agents/editorial_synthesizer_agent.md](../categories/03_Review_and_Rebuttal/academic-paper-reviewer/agents/editorial_synthesizer_agent.md) | Editorial Synthesizer Agent · Role & Identity |  | EIC |
| [agents/eic_agent.md](../categories/03_Review_and_Rebuttal/academic-paper-reviewer/agents/eic_agent.md) | EIC Agent (Editor-in-Chief) · Role & Identity |  | EIC |
| [agents/field_analyst_agent.md](../categories/03_Review_and_Rebuttal/academic-paper-reviewer/agents/field_analyst_agent.md) | Field Analyst Agent · Role & Identity |  | EIC, ESG |
| [agents/methodology_reviewer_agent.md](../categories/03_Review_and_Rebuttal/academic-paper-reviewer/agents/methodology_reviewer_agent.md) | Methodology Reviewer Agent (Peer Reviewer 1) · Role & Identity |  |  |
| [agents/perspective_reviewer_agent.md](../categories/03_Review_and_Rebuttal/academic-paper-reviewer/agents/perspective_reviewer_agent.md) | Perspective Reviewer Agent (Peer Reviewer 3) · Role & Identity |  |  |
| [examples/hei_paper_review_example.md](../categories/03_Review_and_Rebuttal/academic-paper-reviewer/examples/hei_paper_review_example.md) | Example: Higher Education Paper Full Review · Simulated Paper Abstract |  | EIC, RBV |
| [examples/interdisciplinary_review_example.md](../categories/03_Review_and_Rebuttal/academic-paper-reviewer/examples/interdisciplinary_review_example.md) | Example: Cross-Disciplinary Paper Review · Simulated Paper Abstract |  | SMOTE, EIC, XGBoost |
| [references/calibration_mode_protocol.md](../categories/03_Review_and_Rebuttal/academic-paper-reviewer/references/calibration_mode_protocol.md) | Calibration Mode Protocol · Why this mode exists | 审稿校准 | FNR, FPR, ARS |
| [references/changelog.md](../categories/03_Review_and_Rebuttal/academic-paper-reviewer/references/changelog.md) | Changelog |  |  |
| [references/development-review.md](../categories/03_Review_and_Rebuttal/academic-paper-reviewer/references/development-review.md) | A fresh read for a research decision · Choose the draft and one perspective |  |  |
| [references/editorial_decision_standards.md](../categories/03_Review_and_Rebuttal/academic-paper-reviewer/references/editorial_decision_standards.md) | Editorial Decision Standards — Criteria for Editorial Decision Making · Decision Categories | 编辑决定 | EIC |
| [references/guided_mode_protocol.md](../categories/03_Review_and_Rebuttal/academic-paper-reviewer/references/guided_mode_protocol.md) | Guided Mode (Socratic Guided Review) · How It Works |  |  |
| [references/integration_guide.md](../categories/03_Review_and_Rebuttal/academic-paper-reviewer/references/integration_guide.md) | Pipeline Usage Example |  |  |
| [references/quality_rubrics.md](../categories/03_Review_and_Rebuttal/academic-paper-reviewer/references/quality_rubrics.md) | Quality Rubrics for Academic Paper Review · Purpose |  |  |
| [references/re_review_mode_protocol.md](../categories/03_Review_and_Rebuttal/academic-paper-reviewer/references/re_review_mode_protocol.md) | Re-Review Mode (Verification Review) · How It Works | 复审 | EIC |
| [references/review_criteria_framework.md](../categories/03_Review_and_Rebuttal/academic-paper-reviewer/references/review_criteria_framework.md) | Review Criteria Framework — Structured Review Criteria Framework · Universal Review Dimensions |  |  |
| [references/review_quality_thinking.md](../categories/03_Review_and_Rebuttal/academic-paper-reviewer/references/review_quality_thinking.md) | Review Quality Thinking Framework · The Three Lenses |  |  |
| [references/sprint_contract_protocol.md](../categories/03_Review_and_Rebuttal/academic-paper-reviewer/references/sprint_contract_protocol.md) | Sprint Contract Protocol (v3.6.2) · Two-phase reviewer call | Sprint Contract | PANEL-SHRUNK, CONTRACT-ACKNOWLEDGED |
| [references/statistical_reporting_standards.md](../categories/03_Review_and_Rebuttal/academic-paper-reviewer/references/statistical_reporting_standards.md) | Statistical Reporting Standards — Statistical Reporting Standards & APA 7.0 Format Quick Reference |  | ANOVA, SEM, HLM |
| [references/top_journals_by_field.md](../categories/03_Review_and_Rebuttal/academic-paper-reviewer/references/top_journals_by_field.md) | Top Journals by Field — Key Academic Discipline Journal Directory · Education |  | SAGE, EIC, IEEE |
| [templates/editorial_decision_template.md](../categories/03_Review_and_Rebuttal/academic-paper-reviewer/templates/editorial_decision_template.md) | Editorial Decision Template · Template |  |  |
| [templates/peer_review_report_template.md](../categories/03_Review_and_Rebuttal/academic-paper-reviewer/templates/peer_review_report_template.md) | Peer Review Report Template · Usage Instructions |  |  |
| [templates/revision_response_template.md](../categories/03_Review_and_Rebuttal/academic-paper-reviewer/templates/revision_response_template.md) | Revision Response Template · Instructions |  | EIC |

## peer-review

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [references/common_issues.md](../categories/03_Review_and_Rebuttal/peer-review/references/common_issues.md) | Common Methodological and Statistical Issues in Scientific Manuscripts · Statistical Issues |  | ANOVA |
| [references/presentation-review.md](../categories/03_Review_and_Rebuttal/peer-review/references/presentation-review.md) | Presentations and Slide Decks | 报告评审 | REVIEW, PEER |
| [references/reporting_standards.md](../categories/03_Review_and_Rebuttal/peer-review/references/reporting_standards.md) | Scientific Reporting Standards and Guidelines · Clinical Trials and Medical Research | PRISMA/SPIRIT/ARRIVE/CARE | CAse, MIAME, MINSEQE |

## pre-submission-reviewer

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [references/forbidden-patterns.md](../categories/03_Review_and_Rebuttal/pre-submission-reviewer/references/forbidden-patterns.md) | Forbidden patterns · Em-dash misuse | 破折号滥用 |  |
| [references/grammar-rules.md](../categories/03_Review_and_Rebuttal/pre-submission-reviewer/references/grammar-rules.md) | Grammar rules for non-native English authors · Article usage |  |  |
| [references/latex-rules.md](../categories/03_Review_and_Rebuttal/pre-submission-reviewer/references/latex-rules.md) | LaTeX format rules · File organisation |  | ResNet |
| [references/logic-and-structure.md](../categories/03_Review_and_Rebuttal/pre-submission-reviewer/references/logic-and-structure.md) | Logic and structure rules · Logic First rule |  |  |
| [references/section-guides.md](../categories/03_Review_and_Rebuttal/pre-submission-reviewer/references/section-guides.md) | Per-section writing guides · Abstract |  |  |

## rebuttal-response

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [references/final-audit.md](../categories/03_Review_and_Rebuttal/rebuttal-response/references/final-audit.md) | Final Response-Letter Audit · Source control |  |  |
| [references/rebuttal-guidance/guide.md](../categories/03_Review_and_Rebuttal/rebuttal-response/references/rebuttal-guidance/guide.md) | Rebuttal Guidance — decision layer · What this skill owns |  |  |
| [references/rebuttal-guidance/references/checklist.md](../categories/03_Review_and_Rebuttal/rebuttal-response/references/rebuttal-guidance/references/checklist.md) | Rebuttal 指导完整性检查清单 · 完整性核查 |  |  |
| [references/rebuttal-guidance/references/concern-classification.md](../categories/03_Review_and_Rebuttal/rebuttal-response/references/rebuttal-guidance/references/concern-classification.md) | Concern 分类 · 分类表 | 意见分类 |  |
| [references/rebuttal-guidance/references/mindset-library.md](../categories/03_Review_and_Rebuttal/rebuttal-response/references/rebuttal-guidance/references/mindset-library.md) | Reviewer Mindset Library (Skill Snapshot) · Cluster 3: 精准建设型（Precise Constructive） | 审稿人心态 |  |
| [references/rebuttal-guidance/references/mindset-matching-heuristics.md](../categories/03_Review_and_Rebuttal/rebuttal-response/references/rebuttal-guidance/references/mindset-matching-heuristics.md) | 审稿人心态识别启发式规则 · 行为信号评分表 |  |  |
| [references/rebuttal-guidance/references/response-templates.md](../categories/03_Review_and_Rebuttal/rebuttal-response/references/rebuttal-guidance/references/response-templates.md) | 回应模板 · 全局结构建议 | 回复信模板 |  |
| [references/rebuttal-guidance/references/strategy-dimensions.md](../categories/03_Review_and_Rebuttal/rebuttal-response/references/rebuttal-guidance/references/strategy-dimensions.md) | Rebuttal 策略维度（Y 向量） · 十个维度一览 |  |  |
| [references/response-patterns.md](../categories/03_Review_and_Rebuttal/rebuttal-response/references/response-patterns.md) | Response Patterns · Reviewer-alignment matrix |  |  |
| [references/submission-audit/guide.md](../categories/03_Review_and_Rebuttal/rebuttal-response/references/submission-audit/guide.md) | Submission Audit — resubmission delta preflight · What this skill owns |  |  |
| [references/triage-and-stance.md](../categories/03_Review_and_Rebuttal/rebuttal-response/references/triage-and-stance.md) | Triage and Stance · Ordering rule |  |  |

## citation-management

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [assets/citation_checklist.md](../categories/04_Literature_and_Research_Design/citation-management/assets/citation_checklist.md) | Citation Quality Checklist · Pre-Submission Checklist |  |  |
| [references/bibtex_formatting.md](../categories/04_Literature_and_Research_Design/citation-management/references/bibtex_formatting.md) | BibTeX Formatting Guide · Entry Types |  | AlphaFold, DNA |
| [references/citation_validation.md](../categories/04_Literature_and_Research_Design/citation-management/references/citation_validation.md) | Citation Validation Guide · Validation Categories |  | CrossRef, AlphaFold |
| [references/google_scholar_search.md](../categories/04_Literature_and_Research_Design/citation-management/references/google_scholar_search.md) | Google Scholar Search Guide · Basic Search | 谷歌学术 | CAPTCHA |
| [references/metadata_extraction.md](../categories/04_Literature_and_Research_Design/citation-management/references/metadata_extraction.md) | Metadata Extraction Guide · Paper Identifiers | PMID/PMCID/DataCite | CrossRef, APIs, ISBN |
| [references/pubmed_search.md](../categories/04_Literature_and_Research_Design/citation-management/references/pubmed_search.md) | PubMed Search Guide · Basic Search | PubMed检索/MeSH | EFetch, ESearch, PMIDs |
| [references/worked-examples.md](../categories/04_Literature_and_Research_Design/citation-management/references/worked-examples.md) | Example Workflows · Example 1: Building a Bibliography for a Paper |  |  |

## claim-source-verification

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [references/adversarial-protocol.md](../categories/04_Literature_and_Research_Design/claim-source-verification/references/adversarial-protocol.md) | Adversarial Protocol · Why the roles must be separate contexts | 对抗核验 | PARTIAL, CONFIRMED |
| [references/citation-verifier/guide.md](../categories/04_Literature_and_Research_Design/claim-source-verification/references/citation-verifier/guide.md) | Citation Verifier · When To Use |  | PMID |
| [references/citation-verifier/references/bibtex-toolchain.md](../categories/04_Literature_and_Research_Design/claim-source-verification/references/citation-verifier/references/bibtex-toolchain.md) | BibTeX Toolchain Hardening · Probe the toolchain before choosing the citation stack | BibTeX工具链 |  |
| [references/citation-verifier/references/multisource-verification.md](../categories/04_Literature_and_Research_Design/claim-source-verification/references/citation-verifier/references/multisource-verification.md) | Multi-source reference verification (method reference) · Step 0 — cheat first: DOI resolvability | CNKI | IEEE, WebSearch |
| [references/rejection-taxonomy.md](../categories/04_Literature_and_Research_Design/claim-source-verification/references/rejection-taxonomy.md) | Rejection Taxonomy · does_not_support_claim (29 of 55) |  |  |

## deep-research

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [agents/bibliography_agent.md](../categories/04_Literature_and_Research_Design/deep-research/agents/bibliography_agent.md) | Bibliography Agent — Systematic Literature Search & Curation · Role Definition |  | REQUIRES, OSF |
| [agents/devils_advocate_agent.md](../categories/04_Literature_and_Research_Design/deep-research/agents/devils_advocate_agent.md) | Devil's Advocate Agent — Assumption Challenger & Bias Hunter · Role Definition |  |  |
| [agents/editor_in_chief_agent.md](../categories/04_Literature_and_Research_Design/deep-research/agents/editor_in_chief_agent.md) | Editor-in-Chief Agent — Q1 Journal Editorial Review · Role Definition |  |  |
| [agents/ethics_review_agent.md](../categories/04_Literature_and_Research_Design/deep-research/agents/ethics_review_agent.md) | Ethics Review Agent — Research Integrity & AI Ethics Guardian · Role Definition |  |  |
| [agents/meta_analysis_agent.md](../categories/04_Literature_and_Research_Design/deep-research/agents/meta_analysis_agent.md) | Meta-Analysis Agent — Quantitative Synthesis & Effect Size Computation · Role Definition |  | SMD, NARRATIVE, SYNTHESIS |
| [agents/monitoring_agent.md](../categories/04_Literature_and_Research_Design/deep-research/agents/monitoring_agent.md) | Monitoring Agent — Post-Research Literature Monitoring · Role Definition |  |  |
| [agents/report_compiler_agent.md](../categories/04_Literature_and_Research_Design/deep-research/agents/report_compiler_agent.md) | Report Compiler Agent — APA 7.0 Academic Report Writer · Role Definition |  | L3-1, NO-LOCATOR, L3-2 |
| [agents/research_architect_agent.md](../categories/04_Literature_and_Research_Design/deep-research/agents/research_architect_agent.md) | Research Architect Agent — Methodology Blueprint Designer · Role Definition |  |  |
| [agents/research_question_agent.md](../categories/04_Literature_and_Research_Design/deep-research/agents/research_question_agent.md) | Research Question Agent — Precision Question Engineering · Role Definition | FINER |  |
| [agents/risk_of_bias_agent.md](../categories/04_Literature_and_Research_Design/deep-research/agents/risk_of_bias_agent.md) | Risk of Bias Agent — Systematic Bias Assessment for Included Studies · Role Definition |  |  |
| [agents/socratic_mentor_agent.md](../categories/04_Literature_and_Research_Design/deep-research/agents/socratic_mentor_agent.md) | Socratic Mentor Agent — Socratic Research Guide · Role Definition |  | SCR, READING-PROBE, CHALLENGE |
| [agents/source_verification_agent.md](../categories/04_Literature_and_Research_Design/deep-research/agents/source_verification_agent.md) | Source Verification Agent — Evidence Grading & Fact-Checking · Role Definition |  | WebSearch, DOAJ |
| [agents/synthesis_agent.md](../categories/04_Literature_and_Research_Design/deep-research/agents/synthesis_agent.md) | Synthesis Agent — Cross-Source Integration & Gap Analysis · Role Definition |  | L3-1, L3-2 |
| [examples/exploratory_research.md](../categories/04_Literature_and_Research_Design/deep-research/examples/exploratory_research.md) | Example: Exploratory Research — Full Pipeline · User Request |  | SCOPING, INVESTIGATION, ANALYSIS |
| [examples/fact_check_mode.md](../categories/04_Literature_and_Research_Design/deep-research/examples/fact_check_mode.md) | Fact-Check Mode Example: Taiwan Higher Education Claim Verification · User Request |  | MOE, HEEACT, GDP |
| [examples/handoff_to_paper.md](../categories/04_Literature_and_Research_Design/deep-research/examples/handoff_to_paper.md) | Handoff Example: deep-research → academic-paper · Scenario Setup |  | ACTIVE, QCA, DETECTED |
| [examples/policy_analysis.md](../categories/04_Literature_and_Research_Design/deep-research/examples/policy_analysis.md) | Example: Policy Analysis (full mode) · User Request |  | PBF, OECD, SCOPING |
| [examples/review_mode.md](../categories/04_Literature_and_Research_Design/deep-research/examples/review_mode.md) | Review Mode Example: Policy Recommendation Summary Review · User Request |  | MOE, NTD |
| [examples/socratic_guided_research.md](../categories/04_Literature_and_Research_Design/deep-research/examples/socratic_guided_research.md) | Socratic Mode Example: Impact of Declining Birth Rates on Taiwan's Private University Management St… |  | MOE, PROBLEM, FRAMING |
| [examples/systematic_review.md](../categories/04_Literature_and_Research_Design/deep-research/examples/systematic_review.md) | Example: Systematic Literature Review (lit-review mode) · User Request |  | OECD |
| [references/apa7_style_guide.md](../categories/04_Literature_and_Research_Design/deep-research/references/apa7_style_guide.md) | APA 7th Edition — Quick Reference Guide · Purpose |  |  |
| [references/argumentation_reasoning_framework.md](../categories/04_Literature_and_Research_Design/deep-research/references/argumentation_reasoning_framework.md) | Argumentation & Reasoning Framework · Toulmin Model of Argumentation |  | IBE |
| [references/changelog.md](../categories/04_Literature_and_Research_Design/deep-research/references/changelog.md) | 2.9.1 - 2026-04-22 · Added |  | EQUATOR |
| [references/cross_agent_quality_definitions.md](../categories/04_Literature_and_Research_Design/deep-research/references/cross_agent_quality_definitions.md) | Cross-Agent Quality Alignment — Full Definitions |  |  |
| [references/equator_reporting_guidelines.md](../categories/04_Literature_and_Research_Design/deep-research/references/equator_reporting_guidelines.md) | EQUATOR Reporting Guidelines — Research Design and Reporting Guideline Mapping · Purpose |  | STROBE, SQUIRE, CONSORT |
| [references/ethics_checklist.md](../categories/04_Literature_and_Research_Design/deep-research/references/ethics_checklist.md) | Research Ethics Checklist — AI-Assisted Research · Purpose |  |  |
| [references/failure_paths.md](../categories/04_Literature_and_Research_Design/deep-research/references/failure_paths.md) | Failure Paths — Research Pipeline Failure Path Map · Failure Path Summary |  |  |
| [references/interdisciplinary_bridges.md](../categories/04_Literature_and_Research_Design/deep-research/references/interdisciplinary_bridges.md) | Interdisciplinary Bridges — Cross-Discipline Connection Patterns · Purpose |  |  |
| [references/irb_decision_tree.md](../categories/04_Literature_and_Research_Design/deep-research/references/irb_decision_tree.md) | IRB Decision Tree — Human Subjects Research Ethics Review Guide · Purpose | IRB/伦理审批 | CITI |
| [references/literature_monitoring_strategies.md](../categories/04_Literature_and_Research_Design/deep-research/references/literature_monitoring_strategies.md) | Literature Monitoring Strategies — Reference Guide · Purpose | 文献监测 | RSS, bioRxiv, medRxiv |
| [references/logical_fallacies.md](../categories/04_Literature_and_Research_Design/deep-research/references/logical_fallacies.md) | Logical Fallacies Catalog — 30+ Fallacies for Research Review · Purpose |  | McNamara |
| [references/methodology_patterns.md](../categories/04_Literature_and_Research_Design/deep-research/references/methodology_patterns.md) | Research Methodology Patterns — Design Templates · Purpose |  |  |
| [references/mode_selection_guide.md](../categories/04_Literature_and_Research_Design/deep-research/references/mode_selection_guide.md) | Mode Selection Guide · Decision Flowchart |  |  |
| [references/preregistration_guide.md](../categories/04_Literature_and_Research_Design/deep-research/references/preregistration_guide.md) | Preregistration Guide — Research Preregistration Guide · Purpose | 预注册 | RCT, OSF |
| [references/resource-directory.md](../categories/04_Literature_and_Research_Design/deep-research/references/resource-directory.md) | Agent File References · Reference Files |  |  |
| [references/semantic_scholar_api_protocol.md](../categories/04_Literature_and_Research_Design/deep-research/references/semantic_scholar_api_protocol.md) | Semantic Scholar API Verification Protocol · Purpose |  | WebSearch, PaperOrchestra, externalIds |
| [references/socratic_mode_protocol.md](../categories/04_Literature_and_Research_Design/deep-research/references/socratic_mode_protocol.md) | Socratic Mode: Guided Research Dialogue — Full Protocol · Core Principle |  |  |
| [references/socratic_questioning_framework.md](../categories/04_Literature_and_Research_Design/deep-research/references/socratic_questioning_framework.md) | Socratic Questioning Framework — Academic Research Application · 6 Core Question Types | 苏格拉底式追问 | SCR |
| [references/source_quality_hierarchy.md](../categories/04_Literature_and_Research_Design/deep-research/references/source_quality_hierarchy.md) | Source Quality Hierarchy — Evidence Grading Framework · Purpose |  |  |
| [references/systematic_review_protocol.md](../categories/04_Literature_and_Research_Design/deep-research/references/systematic_review_protocol.md) | Systematic Review Mode — Full Protocol · 5-Phase Pipeline |  |  |
| [references/systematic_review_toolkit.md](../categories/04_Literature_and_Research_Design/deep-research/references/systematic_review_toolkit.md) | Systematic Review Toolkit — Reference Guide · Purpose | GRADE/ROBINS-I/PROSPERO/PICOS | BMJ, OSF |
| [templates/evidence_assessment_template.md](../categories/04_Literature_and_Research_Design/deep-research/templates/evidence_assessment_template.md) | Evidence Assessment Template · Purpose |  | COI |
| [templates/literature_matrix_template.md](../categories/04_Literature_and_Research_Design/deep-research/templates/literature_matrix_template.md) | Literature Matrix Template · Purpose | 文献矩阵 |  |
| [templates/preregistration_template.md](../categories/04_Literature_and_Research_Design/deep-research/templates/preregistration_template.md) | Preregistration Template — OSF Standard 21-Item Preregistration Template · Purpose |  | OSF, ORCID |
| [templates/prisma_protocol_template.md](../categories/04_Literature_and_Research_Design/deep-research/templates/prisma_protocol_template.md) | PRISMA-P 2015 — Systematic Review Protocol Template · Purpose | PRISMA-P | ADMINISTRATIVE, INFORMATION, METHODS |
| [templates/prisma_report_template.md](../categories/04_Literature_and_Research_Design/deep-research/templates/prisma_report_template.md) | PRISMA 2020 — Systematic Review Report Template · Purpose |  |  |
| [templates/research_brief_template.md](../categories/04_Literature_and_Research_Design/deep-research/templates/research_brief_template.md) | Research Brief Template · Purpose |  |  |

## idea-evaluator

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [references/domain-evaluation-frameworks.md](../categories/04_Literature_and_Research_Design/idea-evaluator/references/domain-evaluation-frameworks.md) | Evaluation frameworks for non-STEM research ideas · Humanities and social sciences: five dimensions |  | STEM |
| [references/fatal-flaws.md](../categories/04_Literature_and_Research_Design/idea-evaluator/references/fatal-flaws.md) | Fatal flaws in research ideas · What counts as fatal |  | IRB |
| [references/five-dimensions.md](../categories/04_Literature_and_Research_Design/idea-evaluator/references/five-dimensions.md) | Five-dimension scoring framework · Origin and purpose |  | SQL |
| [references/lifecycle-capability-matching.md](../categories/04_Literature_and_Research_Design/idea-evaluator/references/lifecycle-capability-matching.md) | Idea lifecycle and student capability matching · Why lifecycle matters |  | SQL, IRB |
| [references/paradigm-elephant.md](../categories/04_Literature_and_Research_Design/idea-evaluator/references/paradigm-elephant.md) | Elephant-in-the-Room hunting · Core idea | 房间里的大象 |  |
| [references/paradigm-examples.md](../categories/04_Literature_and_Research_Design/idea-evaluator/references/paradigm-examples.md) | Canonical disruptive examples · How to read these examples | 范式突破案例 |  |
| [references/paradigm-first-principles.md](../categories/04_Literature_and_Research_Design/idea-evaluator/references/paradigm-first-principles.md) | First Principles thinking · Core idea | 第一性原理 |  |
| [references/paradigm-hamming.md](../categories/04_Literature_and_Research_Design/idea-evaluator/references/paradigm-hamming.md) | Hamming's Rule: the personal top-10 problem list · Origin and why it matters | Hamming/汉明问题清单 |  |
| [references/paradigm-shift-probe.md](../categories/04_Literature_and_Research_Design/idea-evaluator/references/paradigm-shift-probe.md) | Paradigm-shift probe · Incremental versus disruptive |  |  |
| [references/paradigm-technology-cycle.md](../categories/04_Literature_and_Research_Design/idea-evaluator/references/paradigm-technology-cycle.md) | Technology Cycle Foresight · Core idea | 技术周期 | NVM |
| [references/worked-examples.md](../categories/04_Literature_and_Research_Design/idea-evaluator/references/worked-examples.md) | Worked evaluations · How to read these examples | 课题评分示例 | SQL, ICML, AFlow |

## literature-review

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [assets/review_template.md](../categories/04_Literature_and_Research_Design/literature-review/assets/review_template.md) | Literature Review Title · Abstract |  | PROSPERO, OSF, GRADE |
| [references/citation_styles.md](../categories/04_Literature_and_Research_Design/literature-review/references/citation_styles.md) | Citation Styles Reference · APA Style (7th Edition) |  | IEEE |
| [references/database_strategies.md](../categories/04_Literature_and_Research_Design/literature-review/references/database_strategies.md) | Literature Database Search Strategies · Available Databases and Skills | 数据库检索式/PICO | MeSH, bioRxiv, medRxiv |

## nature-reader

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [README.md](../categories/04_Literature_and_Research_Design/nature-reader/README.md) | nature-reader 技能 · 适合用它做什么 |  |  |
| [README_EN.md](../categories/04_Literature_and_Research_Design/nature-reader/README_EN.md) | nature-reader Skill · What To Use It For |  |  |
| [references/article-anatomy.md](../categories/04_Literature_and_Research_Design/nature-reader/references/article-anatomy.md) | Article Anatomy — a reading aid (Nat Commun 2025 CS/AI corpus) · Where each function lives | IMRaD |  |
| [references/equation-handling.md](../categories/04_Literature_and_Research_Design/nature-reader/references/equation-handling.md) | Equation handling · Goal | 公式转录 |  |
| [references/figure-extraction.md](../categories/04_Literature_and_Research_Design/nature-reader/references/figure-extraction.md) | Figure and table extraction · Placement near the relevant discussion | 图表裁切 |  |
| [references/grounding-rules.md](../categories/04_Literature_and_Research_Design/nature-reader/references/grounding-rules.md) | Grounding Rules · Answering questions |  |  |
| [references/output-spec.md](../categories/04_Literature_and_Research_Design/nature-reader/references/output-spec.md) | Output Spec · Standard bundle |  |  |
| [static/core/output-contract.md](../categories/04_Literature_and_Research_Design/nature-reader/static/core/output-contract.md) | Output contract · Pre-response verification |  |  |
| [static/core/principles.md](../categories/04_Literature_and_Research_Design/nature-reader/static/core/principles.md) | Core principles (reader) · Non-negotiable defaults |  |  |
| [static/core/workflow.md](../categories/04_Literature_and_Research_Design/nature-reader/static/core/workflow.md) | Reading workflow · Identify the source and paper type |  |  |
| [static/fragments/source/doi-arxiv.md](../categories/04_Literature_and_Research_Design/nature-reader/static/fragments/source/doi-arxiv.md) | Source: DOI or arXiv identifier |  |  |
| [static/fragments/source/html.md](../categories/04_Literature_and_Research_Design/nature-reader/static/fragments/source/html.md) | Source: publisher or preprint HTML |  |  |
| [static/fragments/source/pasted-text.md](../categories/04_Literature_and_Research_Design/nature-reader/static/fragments/source/pasted-text.md) | Source: pasted text or notes |  |  |
| [static/fragments/source/pdf-text.md](../categories/04_Literature_and_Research_Design/nature-reader/static/fragments/source/pdf-text.md) | Source: selectable-text PDF |  |  |
| [static/fragments/source/scanned-pdf.md](../categories/04_Literature_and_Research_Design/nature-reader/static/fragments/source/scanned-pdf.md) | Source: scanned PDF (OCR required) | 扫描版论文/OCR |  |

## paper-lookup

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [references/arxiv.md](../categories/04_Literature_and_Research_Design/paper-lookup/references/arxiv.md) | arXiv API · Base URL |  | XML |
| [references/biorxiv.md](../categories/04_Literature_and_Research_Design/paper-lookup/references/biorxiv.md) | bioRxiv API · Base URL | bioRxiv |  |
| [references/core.md](../categories/04_Literature_and_Research_Design/paper-lookup/references/core.md) | CORE API · Base URL | CORE | fullText, yearPublished |
| [references/crossref.md](../categories/04_Literature_and_Research_Design/paper-lookup/references/crossref.md) | Crossref API · Base URL |  |  |
| [references/database-selection.md](../categories/04_Literature_and_Research_Design/paper-lookup/references/database-selection.md) | Database selection and cross-database routing · By use case |  |  |
| [references/medrxiv.md](../categories/04_Literature_and_Research_Design/paper-lookup/references/medrxiv.md) | medRxiv API · Base URL | medRxiv |  |
| [references/openalex.md](../categories/04_Literature_and_Research_Design/paper-lookup/references/openalex.md) | OpenAlex API · Base URL |  |  |
| [references/pmc.md](../categories/04_Literature_and_Research_Design/paper-lookup/references/pmc.md) | PMC (PubMed Central) · E-utilities for PMC | PMC | XML, PMC7029759, eSearch |
| [references/pubmed.md](../categories/04_Literature_and_Research_Design/paper-lookup/references/pubmed.md) | PubMed (NCBI E-utilities) · Base URL | PubMed | PMIDs, MEDLINE, NCBI |
| [references/semantic-scholar.md](../categories/04_Literature_and_Research_Design/paper-lookup/references/semantic-scholar.md) | Semantic Scholar API · Base URLs | Semantic Scholar | POST, citationCount, paperId |
| [references/source-access-protocol.md](../categories/04_Literature_and_Research_Design/paper-lookup/references/source-access-protocol.md) | 外部数据源的容器级访问协议 · 环境前置（先探测宿主能力，再走仓内兜底） | uv环境/文献API密钥 |  |
| [references/unpaywall.md](../categories/04_Literature_and_Research_Design/paper-lookup/references/unpaywall.md) | Unpaywall API · Base URL |  |  |

## pyzotero

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [references/authentication.md](../categories/04_Literature_and_Research_Design/pyzotero/references/authentication.md) | Authentication & Setup · Credentials |  | ABC1234XYZ |
| [references/cli.md](../categories/04_Literature_and_Research_Design/pyzotero/references/cli.md) | Command-Line Interface · Installation |  |  |
| [references/collections.md](../categories/04_Literature_and_Research_Design/pyzotero/references/collections.md) | Collection Management · Reading Collections |  | COLKEY, parentCollection |
| [references/error-handling.md](../categories/04_Literature_and_Research_Design/pyzotero/references/error-handling.md) | Error Handling · Exception Types |  | TooManyRequests |
| [references/exports.md](../categories/04_Literature_and_Research_Design/pyzotero/references/exports.md) | Export Formats · BibTeX | CSL-JSON |  |
| [references/files-attachments.md](../categories/04_Literature_and_Research_Design/pyzotero/references/files-attachments.md) | Files & Attachments · Downloading Files | 附件同步 | ATTACHMENTKEY, PARENTKEY |
| [references/full-text.md](../categories/04_Literature_and_Research_Design/pyzotero/references/full-text.md) | Full-Text Content · Retrieving Full-Text Content |  | ATTACHMENTKEY, indexedPages, totalPages |
| [references/pagination.md](../categories/04_Literature_and_Research_Design/pyzotero/references/pagination.md) | Pagination: follow(), everything(), Generators · everything() — Retrieve All Results |  |  |
| [references/read-api.md](../categories/04_Literature_and_Research_Design/pyzotero/references/read-api.md) | Read API Methods · Retrieving Items |  | COLLECTIONKEY |
| [references/saved-searches.md](../categories/04_Literature_and_Research_Design/pyzotero/references/saved-searches.md) | Saved Searches · Retrieving Saved Searches | 保存的搜索 | isNot, isAfter |
| [references/search-params.md](../categories/04_Literature_and_Research_Design/pyzotero/references/search-params.md) | Search & Request Parameters · Available Parameters |  | itemType, journalArticle |
| [references/tags.md](../categories/04_Literature_and_Research_Design/pyzotero/references/tags.md) | Tag Management · Retrieving Tags |  | ITEMKEY |
| [references/write-api.md](../categories/04_Literature_and_Research_Design/pyzotero/references/write-api.md) | Write API Methods · Creating Items |  | journalArticle, creatorType |

## scientific-critical-thinking

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [references/common_biases.md](../categories/04_Literature_and_Research_Design/scientific-critical-thinking/references/common_biases.md) | Common Biases in Scientific Research · Cognitive Biases Affecting Researchers | HARKing |  |
| [references/evidence_hierarchy.md](../categories/04_Literature_and_Research_Design/scientific-critical-thinking/references/evidence_hierarchy.md) | Evidence Hierarchy and Quality Assessment · Traditional Evidence Hierarchy (Medical/Clinical) | 证据等级 | GRADE |
| [references/experimental_design.md](../categories/04_Literature_and_Research_Design/scientific-critical-thinking/references/experimental_design.md) | Experimental Design Checklist · Research Question Formulation |  |  |
| [references/logic-and-design.md](../categories/04_Literature_and_Research_Design/scientific-critical-thinking/references/logic-and-design.md) | Logical Fallacy Identification · Research Design Guidance |  |  |
| [references/logical_fallacies.md](../categories/04_Literature_and_Research_Design/scientific-critical-thinking/references/logical_fallacies.md) | Logical Fallacies in Scientific Discourse · Fallacies of Causation | 逻辑谬误 | McNamara |
| [references/methods-and-evidence.md](../categories/04_Literature_and_Research_Design/scientific-critical-thinking/references/methods-and-evidence.md) | Methodology Critique · Bias Detection |  |  |
| [references/scientific_method.md](../categories/04_Literature_and_Research_Design/scientific-critical-thinking/references/scientific_method.md) | Scientific Method Core Principles · Fundamental Principles |  |  |
| [references/statistical_pitfalls.md](../categories/04_Literature_and_Research_Design/scientific-critical-thinking/references/statistical_pitfalls.md) | Common Statistical Pitfalls · P-Value Misinterpretations |  |  |

## identification-proofs

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [references/derivation-tools.md](../categories/05_Statistics_and_Math_Theory/identification-proofs/references/derivation-tools.md) | Derivation Tools for Identification · Implicit Function Theorem Approach (Parametric Models) | LATE/BLP/ATT |  |
| [references/proof-template.md](../categories/05_Statistics_and_Math_Theory/identification-proofs/references/proof-template.md) | Identification Proof Templates · LaTeX Template |  |  |
| [references/regularity-and-partial-id.md](../categories/05_Statistics_and_Math_Theory/identification-proofs/references/regularity-and-partial-id.md) | Regularity Conditions and Partial Identification · Regularity Conditions Checklist | 部分识别/正则条件 |  |

## proof-architect

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [references/formula-derivation.md](../categories/05_Statistics_and_Math_Theory/proof-architect/references/formula-derivation.md) | Formula Derivation: Research Theory Line Construction · Constants | 逐步代数 | COHERENT, ARGUMENTS, YET |
| [references/proof-writer.md](../categories/05_Statistics_and_Math_Theory/proof-architect/references/proof-writer.md) | Proof Write: Rigorous Theorem / Lemma Drafting · Constants |  | PROVABLE, CURRENTLY, JUSTIFIED |

## statistical-analysis

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [references/assumptions_and_diagnostics.md](../categories/05_Statistics_and_Math_Theory/statistical-analysis/references/assumptions_and_diagnostics.md) | Statistical Assumptions and Diagnostic Procedures · General Principles | 方差齐性/ANOVA | VIF, IQR |
| [references/bayesian_statistics.md](../categories/05_Statistics_and_Math_Theory/statistical-analysis/references/bayesian_statistics.md) | Bayesian Statistical Analysis · Bayesian vs. Frequentist Philosophy | ROPE/HDI | HalfNormal, WAIC, LOO |
| [references/effect_sizes_and_power.md](../categories/05_Statistics_and_Math_Theory/statistical-analysis/references/effect_sizes_and_power.md) | Effect Sizes and Power Analysis · Why Effect Sizes Matter | 功效分析/样本量 |  |
| [references/reporting_standards.md](../categories/05_Statistics_and_Math_Theory/statistical-analysis/references/reporting_standards.md) | Statistical Reporting Standards · General Principles |  | IQR, GPA |
| [references/test-examples.md](../categories/05_Statistics_and_Math_Theory/statistical-analysis/references/test-examples.md) | Example Analyses |  |  |
| [references/test_selection_guide.md](../categories/05_Statistics_and_Math_Theory/statistical-analysis/references/test_selection_guide.md) | Statistical Test Selection Guide · Decision Tree for Test Selection | McNemar |  |

## statistical-methodology-study

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [references/experimental-evaluation.md](../categories/05_Statistics_and_Math_Theory/statistical-methodology-study/references/experimental-evaluation.md) | Statistical Experimental Evaluation · Experiment Plan |  |  |
| [references/method-design.md](../categories/05_Statistics_and_Math_Theory/statistical-methodology-study/references/method-design.md) | Statistical Method Design · Required Method Proposal |  |  |
| [references/problem-formulation.md](../categories/05_Statistics_and_Math_Theory/statistical-methodology-study/references/problem-formulation.md) | Statistical Problem Formulation · Required Formulation Elements |  |  |
| [references/result-validation.md](../categories/05_Statistics_and_Math_Theory/statistical-methodology-study/references/result-validation.md) | Stat Result Validator · Artifact Checks | 仿真结果核验 |  |
| [references/theory-analysis.md](../categories/05_Statistics_and_Math_Theory/statistical-methodology-study/references/theory-analysis.md) | Statistical Theory Analysis · Theory Outputs |  |  |

## sympy

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [references/advanced-topics.md](../categories/05_Statistics_and_Math_Theory/sympy/references/advanced-topics.md) | SymPy Advanced Topics · Geometry |  | GCD, SymPy, LCM |
| [references/code-generation-printing.md](../categories/05_Statistics_and_Math_Theory/sympy/references/code-generation-printing.md) | SymPy Code Generation and Printing · Code Generation | lambdify | SymPy, MathML |
| [references/core-capabilities.md](../categories/05_Statistics_and_Math_Theory/sympy/references/core-capabilities.md) | SymPy Core Capabilities · Creating Symbols and Basic Operations |  | SymPy |
| [references/matrices-linear-algebra.md](../categories/05_Statistics_and_Math_Theory/sympy/references/matrices-linear-algebra.md) | SymPy Matrices and Linear Algebra · Matrix Creation | SVD/奇异值分解 | SymPy, ImmutableMatrix, SparseMatrix |
| [references/physics-mechanics.md](../categories/05_Statistics_and_Math_Theory/sympy/references/physics-mechanics.md) | SymPy Physics and Mechanics · Vector Analysis | 力学 | ReferenceFrame, SymPy, GammaMatrix |

## aer-replication

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [examples/replication-package-skeleton/README.md](../categories/06_Econometrics_and_Causal_Inference/aer-replication/examples/replication-package-skeleton/README.md) | Replication package: paper title · Data availability |  |  |
| [examples/replication-package-skeleton/data/codebook/source-register.md](../categories/06_Econometrics_and_Causal_Inference/aer-replication/examples/replication-package-skeleton/data/codebook/source-register.md) | Source register · Transforms |  |  |
| [examples/replication-package-skeleton/data/intermediate/README.md](../categories/06_Econometrics_and_Causal_Inference/aer-replication/examples/replication-package-skeleton/data/intermediate/README.md) | data/intermediate |  |  |
| [examples/replication-package-skeleton/data/raw/README.md](../categories/06_Econometrics_and_Causal_Inference/aer-replication/examples/replication-package-skeleton/data/raw/README.md) | data/raw |  |  |
| [examples/replication-package-skeleton/docs/exhibit-register.md](../categories/06_Econometrics_and_Causal_Inference/aer-replication/examples/replication-package-skeleton/docs/exhibit-register.md) | Exhibit register |  |  |
| [examples/replication-package-skeleton/logs/README.md](../categories/06_Econometrics_and_Causal_Inference/aer-replication/examples/replication-package-skeleton/logs/README.md) | logs |  |  |
| [examples/replication-package-skeleton/output/figures/README.md](../categories/06_Econometrics_and_Causal_Inference/aer-replication/examples/replication-package-skeleton/output/figures/README.md) | output/figures |  |  |
| [examples/replication-package-skeleton/output/tables/README.md](../categories/06_Econometrics_and_Causal_Inference/aer-replication/examples/replication-package-skeleton/output/tables/README.md) | output/tables |  |  |
| [references/aea-package-checklist.md](../categories/06_Econometrics_and_Causal_Inference/aer-replication/references/aea-package-checklist.md) | AEA Data and Code Availability Compliance Checklist · README required sections | 数据可用性声明/openICPSR | IRB |

## causal-inference-mixtape

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [references/did-analysis/guide.md](../categories/06_Econometrics_and_Causal_Inference/causal-inference-mixtape/references/did-analysis/guide.md) | Difference-in-Differences (DID) Skill · Core DID Logic | 双重差分 |  |
| [references/did-analysis/references/did-reference.md](../categories/06_Econometrics_and_Causal_Inference/causal-inference-mixtape/references/did-analysis/references/did-reference.md) | DID Analysis — Detailed Reference · Triple Difference (DDD) | DDD/三重差分 | SUTVA |
| [references/event-studies/diagnostics-and-testing.md](../categories/06_Econometrics_and_Causal_Inference/causal-inference-mixtape/references/event-studies/diagnostics-and-testing.md) | Diagnostics, Testing, and Sensitivity Analysis · Pre-Trend Testing | HonestDiD |  |
| [references/event-studies/guide.md](../categories/06_Econometrics_and_Causal_Inference/causal-inference-mixtape/references/event-studies/guide.md) | Event Study Skill · When to Use This Skill | 事件研究 |  |
| [references/event-studies/modern-extensions.md](../categories/06_Econometrics_and_Causal_Inference/causal-inference-mixtape/references/event-studies/modern-extensions.md) | Modern Extensions to Event Studies · Why TWFE Fails with Staggered Treatment | DIDmultiplegt |  |
| [references/event-studies/traditional-event-study.md](../categories/06_Econometrics_and_Causal_Inference/causal-inference-mixtape/references/event-studies/traditional-event-study.md) | Traditional Event Study with TWFE · The Setup |  |  |
| [references/iv-estimation/guide.md](../categories/06_Econometrics_and_Causal_Inference/causal-inference-mixtape/references/iv-estimation/guide.md) | Instrumental Variables & Treatment Effects Skill · When to Use IV vs PSM | 工具变量/PSM/2SLS/倾向得分匹配 | overID, LIML |
| [references/iv-estimation/references/iv-reference.md](../categories/06_Econometrics_and_Causal_Inference/causal-inference-mixtape/references/iv-estimation/references/iv-reference.md) | IV Estimation — Detailed Reference · Weak Instrument Robust Inference |  | LATE, ATE, SMD |
| [references/method-implementations.md](../categories/06_Econometrics_and_Causal_Inference/causal-inference-mixtape/references/method-implementations.md) | Causal Inference: Full Method Implementation Code · IV/2SLS Full Implementation |  | RMSPE, IV2SLS |
| [references/panel-data/guide.md](../categories/06_Econometrics_and_Causal_Inference/causal-inference-mixtape/references/panel-data/guide.md) | Panel Data Models Skill · Key Terminology |  | CRE, vcovCL |
| [references/panel-data/references/panel-reference.md](../categories/06_Econometrics_and_Causal_Inference/causal-inference-mixtape/references/panel-data/references/panel-reference.md) | Panel Data — Detailed Reference · First-Difference Estimator | GMM | FEs |
| [references/rdd-analysis/guide.md](../categories/06_Econometrics_and_Causal_Inference/causal-inference-mixtape/references/rdd-analysis/guide.md) | Regression Discontinuity Design (RDD) Skill · Core Logic | 断点回归/McCrary | CCT |
| [references/rdd-analysis/references/rdd-reference.md](../categories/06_Econometrics_and_Causal_Inference/causal-inference-mixtape/references/rdd-analysis/references/rdd-reference.md) | RDD — Detailed Reference · Polynomial Order Selection |  | RKD, CER |
| [references/staggered-did.md](../categories/06_Econometrics_and_Causal_Inference/causal-inference-mixtape/references/staggered-did.md) | Staggered DiD Estimators — Implementation Reference · The Problem with TWFE | 交错DID/TWFE/Callaway | BJS24 |
| [references/synthetic-control/guide.md](../categories/06_Econometrics_and_Causal_Inference/causal-inference-mixtape/references/synthetic-control/guide.md) | Synthetic Control Method (SCM) Skill · When to Use Synthetic Control | 合成控制 | MSPE, RMSPE, SparseSC |
| [references/synthetic-control/references/synthetic-control-reference.md](../categories/06_Econometrics_and_Causal_Inference/causal-inference-mixtape/references/synthetic-control/references/synthetic-control-reference.md) | Synthetic Control — Detailed Reference · Multi-Unit SCM Extensions | SDID/合成双重差分 | JASA |
| [references/synthetic-control.md](../categories/06_Econometrics_and_Causal_Inference/causal-inference-mixtape/references/synthetic-control.md) | Synthetic Control — Implementation Reference · Standard Synthetic Control |  |  |

## empirical-analysis-workflows

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [references/python/guide.md](../categories/06_Econometrics_and_Causal_Inference/empirical-analysis-workflows/references/python/guide.md) | Full Empirical Analysis — Classical Python Workflow · Philosophy |  | SkillOpt, SMD, SCM |
| [references/python/references/01-data-cleaning.md](../categories/06_Econometrics_and_Causal_Inference/empirical-analysis-workflows/references/python/references/01-data-cleaning.md) | Step 1 — Data Cleaning (Deep Reference) · Inspection before anything else | MICE/多重插补 | MAR |
| [references/python/references/02-data-transformation.md](../categories/06_Econometrics_and_Causal_Inference/empirical-analysis-workflows/references/python/references/02-data-transformation.md) | Step 2 — Variable Construction & Transformation (Deep Reference) · Naming convention |  | IHS, PCA |
| [references/python/references/03-descriptive-stats.md](../categories/06_Econometrics_and_Causal_Inference/empirical-analysis-workflows/references/python/references/03-descriptive-stats.md) | Step 3 — Descriptive Statistics & Table 1 (Deep Reference) · Full-sample summary (Table 1, column 1) | 描述统计/Table 1 | SMDs, SMD, KDE |
| [references/python/references/04-statistical-tests.md](../categories/06_Econometrics_and_Causal_Inference/empirical-analysis-workflows/references/python/references/04-statistical-tests.md) | Step 4 — Diagnostic Statistical Tests (Deep Reference) · Normality of residuals |  | SEs, HC3, VIF |
| [references/python/references/05-modeling.md](../categories/06_Econometrics_and_Causal_Inference/empirical-analysis-workflows/references/python/references/05-modeling.md) | Step 5 — Empirical Modeling (Deep Reference) · OLS, WLS, GLS | IPW | SEs, CRV1, WLS |
| [references/python/references/06-robustness.md](../categories/06_Econometrics_and_Causal_Inference/empirical-analysis-workflows/references/python/references/06-robustness.md) | Step 6 — Robustness Battery (Deep Reference) · Alternative specifications — progressive controls | 稳健性检验 | CRV1, VanderWeele, OLSInfluence |
| [references/python/references/07-further-analysis.md](../categories/06_Econometrics_and_Causal_Inference/empirical-analysis-workflows/references/python/references/07-further-analysis.md) | Step 7 — Further Analysis (Deep Reference) | 异质性分析 | CRV1, DDD, GradientBoostingRegressor |
| [references/python/references/08-tables-plots.md](../categories/06_Econometrics_and_Causal_Inference/empirical-analysis-workflows/references/python/references/08-tables-plots.md) | Step 8 — Publication Tables & Figures (Deep Reference) · Regression tables |  | HC3, CRV1 |
| [references/python/references/export-recipes.md](../categories/06_Econometrics_and_Causal_Inference/empirical-analysis-workflows/references/python/references/export-recipes.md) | Export cookbook — LaTeX / Word / Excel in one block |  |  |
| [references/python/references/mode-a-epidemiology.md](../categories/06_Econometrics_and_Causal_Inference/empirical-analysis-workflows/references/python/references/mode-a-epidemiology.md) | §A — Epidemiology / Public Health Mode · A.0 Cohort construction + target-trial protocol | 流行病学/TMLE | IPTW, IVW, RMST |
| [references/python/references/mode-b-ml-causal.md](../categories/06_Econometrics_and_Causal_Inference/empirical-analysis-workflows/references/python/references/mode-b-ml-causal.md) | §B — ML Causal Inference Mode · B.0 Train/holdout split + nuisance learner stack | 双重机器学习/DML/CATE | DAG, BCF, NOTEARS |
| [references/python/references/step-by-step-cookbook.md](../categories/06_Econometrics_and_Causal_Inference/empirical-analysis-workflows/references/python/references/step-by-step-cookbook.md) | Step −1 — Pre-Analysis Plan (pre-data; AEA RCT Registry style) |  | CRV1, IV2SLS, RCT |
| [references/python/references/tables-figures-catalog.md](../categories/06_Econometrics_and_Causal_Inference/empirical-analysis-workflows/references/python/references/tables-figures-catalog.md) | Regtable (pf.etable / Stargazer) cookbook (one-page recipe index) |  | CRV1, CausalForestDML, HonestDiD |
| [references/r/guide.md](../categories/06_Econometrics_and_Causal_Inference/empirical-analysis-workflows/references/r/guide.md) | Full Empirical Analysis — Classical R Workflow · Philosophy |  | HonestDiD, SkillOpt, MatchIt |
| [references/r/references/01-data-cleaning.md](../categories/06_Econometrics_and_Causal_Inference/empirical-analysis-workflows/references/r/references/01-data-cleaning.md) | Step 1 — Data Cleaning in R (Deep Reference) · Reading every common format | MICE/多重插补 | SPSS |
| [references/r/references/02-data-transformation.md](../categories/06_Econometrics_and_Causal_Inference/empirical-analysis-workflows/references/r/references/02-data-transformation.md) | Step 2 — Variable Construction & Transformation in R (Deep Reference) · Naming convention |  | CPI, IHS, PPP |
| [references/r/references/03-descriptive-stats.md](../categories/06_Econometrics_and_Causal_Inference/empirical-analysis-workflows/references/r/references/03-descriptive-stats.md) | Step 3 — Descriptive Statistics & Table 1 in R (Deep Reference) · Full-sample summary | 描述统计/Table 1 | SMDs, SMD, ECDF |
| [references/r/references/04-statistical-tests.md](../categories/06_Econometrics_and_Causal_Inference/empirical-analysis-workflows/references/r/references/04-statistical-tests.md) | Step 4 — Diagnostic Statistical Tests in R (Deep Reference) · Normality of residuals |  | VIF, ADF, KPSS |
| [references/r/references/05-modeling.md](../categories/06_Econometrics_and_Causal_Inference/empirical-analysis-workflows/references/r/references/05-modeling.md) | Step 5 — Empirical Modeling in R (Deep Reference) · OLS | IPW | WeightIt, MatchIt, SEM |
| [references/r/references/06-robustness.md](../categories/06_Econometrics_and_Causal_Inference/empirical-analysis-workflows/references/r/references/06-robustness.md) | Step 6 — Robustness Battery in R (Deep Reference) · Progressive specifications | 稳健性检验 | HonestDiD, clubSandwich, numPrePeriods |
| [references/r/references/07-further-analysis.md](../categories/06_Econometrics_and_Causal_Inference/empirical-analysis-workflows/references/r/references/07-further-analysis.md) | Step 7 — Further Analysis in R (Deep Reference) · Heterogeneity via interaction | 异质性分析 | DDD, SEM |
| [references/r/references/08-tables-plots.md](../categories/06_Econometrics_and_Causal_Inference/empirical-analysis-workflows/references/r/references/08-tables-plots.md) | Step 8 — Publication Tables & Figures in R (Deep Reference) · Regression tables |  | RMarkdown, GLM, kableExtra |
| [references/r/references/export-recipes.md](../categories/06_Econometrics_and_Causal_Inference/empirical-analysis-workflows/references/r/references/export-recipes.md) | Export cookbook — LaTeX / Word / Excel in one block |  |  |
| [references/r/references/mode-a-epidemiology.md](../categories/06_Econometrics_and_Causal_Inference/empirical-analysis-workflows/references/r/references/mode-a-epidemiology.md) | §A — Epidemiology / Public Health Mode · A.0 Cohort construction + target-trial protocol | 流行病学/TMLE | IPTW, RMST, STROBE |
| [references/r/references/mode-b-ml-causal.md](../categories/06_Econometrics_and_Causal_Inference/empirical-analysis-workflows/references/r/references/mode-b-ml-causal.md) | §B — ML Causal Inference Mode · B.0 Train/holdout split + nuisance learner stack | 双重机器学习/DML/CATE | DAG, BCF |
| [references/r/references/step-by-step-cookbook.md](../categories/06_Econometrics_and_Causal_Inference/empirical-analysis-workflows/references/r/references/step-by-step-cookbook.md) | Step −1 — Pre-Analysis Plan (pre-data; AEA RCT Registry style) |  | HonestDiD, RCT, MatchIt |
| [references/r/references/tables-figures-catalog.md](../categories/06_Econometrics_and_Causal_Inference/empirical-analysis-workflows/references/r/references/tables-figures-catalog.md) | Regtable (modelsummary / etable) cookbook (one-page recipe index) |  | HonestDiD, EValue, DoubleML |

## aeon

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [references/anomaly_detection.md](../categories/07_Statistical_Computing_and_ML/aeon/references/anomaly_detection.md) | Anomaly Detection · Collection Anomaly Detectors |  | STOMP, IsolationForest, COPOD |
| [references/classification.md](../categories/07_Statistical_Computing_and_ML/aeon/references/classification.md) | Time Series Classification · Convolution-Based Classifiers |  | RocketClassifier |
| [references/clustering.md](../categories/07_Statistical_Computing_and_ML/aeon/references/clustering.md) | Time Series Clustering · Partitioning Algorithms |  | TimeSeriesKMeans |
| [references/datasets_benchmarking.md](../categories/07_Statistical_Computing_and_ML/aeon/references/datasets_benchmarking.md) | Datasets and Benchmarking · Dataset Loading | UCR | GunPoint, UEA, RocketClassifier |
| [references/distances.md](../categories/07_Statistical_Computing_and_ML/aeon/references/distances.md) | Distance Metrics · Distance Categories | DTW | ERP, LCSS, DDTW |
| [references/forecasting.md](../categories/07_Statistical_Computing_and_ML/aeon/references/forecasting.md) | Time Series Forecasting · Naive and Baseline Methods | 时间序列预测 | ARIMA, NaiveForecaster, ETS |
| [references/networks.md](../categories/07_Statistical_Computing_and_ML/aeon/references/networks.md) | Deep Learning Networks · Core Network Architectures |  | InceptionNetwork, FCNNetwork, FCNClassifier |
| [references/regression.md](../categories/07_Statistical_Computing_and_ML/aeon/references/regression.md) | Time Series Regression · Convolution-Based Regressors |  | RocketRegressor |
| [references/segmentation.md](../categories/07_Statistical_Computing_and_ML/aeon/references/segmentation.md) | Time Series Segmentation · Segmentation Algorithms | 时序分割 | ClaSPSegmenter, InformationGainSegmenter, HMMSegmenter |
| [references/similarity_search.md](../categories/07_Statistical_Computing_and_ML/aeon/references/similarity_search.md) | Similarity Search · Subsequence Nearest Neighbors (SNN) | 相似序列搜索 | StompMotif, MASS, MassSNN |
| [references/transformations.md](../categories/07_Statistical_Computing_and_ML/aeon/references/transformations.md) | Transformations · Transformation Types | ROCKET | SimpleImputer, RocketTransformer, TSFresh |

## parallel-computing

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [references/optimize-for-gpu/guide.md](../categories/07_Statistical_Computing_and_ML/parallel-computing/references/optimize-for-gpu/guide.md) | GPU Optimization for Python with NVIDIA · When This Skill Applies |  | NVIDIA, GeoPandas, JAX |
| [references/optimize-for-gpu/references/cucim.md](../categories/07_Statistical_Computing_and_ML/parallel-computing/references/optimize-for-gpu/references/cucim.md) | cuCIM Reference · Installation and Setup | cuCIM | CuImage, NVIDIA, GPUDirect |
| [references/optimize-for-gpu/references/cudf.md](../categories/07_Statistical_Computing_and_ML/parallel-computing/references/optimize-for-gpu/references/cudf.md) | cuDF Reference · Installation and Setup | cuDF | GroupBy, UDFs, JIT |
| [references/optimize-for-gpu/references/cugraph.md](../categories/07_Statistical_Computing_and_ML/parallel-computing/references/optimize-for-gpu/references/cugraph.md) | cuGraph Reference · Installation and Setup | cuGraph | GNN, WholeGraph, DGL |
| [references/optimize-for-gpu/references/cuml.md](../categories/07_Statistical_Computing_and_ML/parallel-computing/references/optimize-for-gpu/references/cuml.md) | cuML Reference · Installation and Setup | cuML/RAPIDS | KMeans, RandomForestClassifier, StandardScaler |
| [references/optimize-for-gpu/references/cupy.md](../categories/07_Statistical_Computing_and_ML/parallel-computing/references/optimize-for-gpu/references/cupy.md) | CuPy Reference · Installation and Setup |  | RawKernel, ElementwiseKernel, RawModule |
| [references/optimize-for-gpu/references/cuspatial.md](../categories/07_Statistical_Computing_and_ML/parallel-computing/references/optimize-for-gpu/references/cuspatial.md) | cuSpatial Reference · Installation and Setup | cuSpatial | GeoSeries, GeoDataFrame, GeoPandas |
| [references/optimize-for-gpu/references/cuvs.md](../categories/07_Statistical_Computing_and_ML/parallel-computing/references/optimize-for-gpu/references/cuvs.md) | cuVS Reference · Installation and Setup | cuVS | CAGRA, HNSW, IndexParams |
| [references/optimize-for-gpu/references/cuxfilter.md](../categories/07_Statistical_Computing_and_ML/parallel-computing/references/optimize-for-gpu/references/cuxfilter.md) | cuxfilter Reference · Installation and Setup | cuxfilter | KPI, JupyterHub, UMAP |
| [references/optimize-for-gpu/references/kvikio.md](../categories/07_Statistical_Computing_and_ML/parallel-computing/references/optimize-for-gpu/references/kvikio.md) | KvikIO Reference — High-Performance GPU File IO · Installation | KvikIO | GDS, RemoteFile, CuFile |
| [references/optimize-for-gpu/references/numba.md](../categories/07_Statistical_Computing_and_ML/parallel-computing/references/optimize-for-gpu/references/numba.md) | Numba CUDA Reference · Installation and Setup | Numba | threadIdx, TPB, blockDim |
| [references/optimize-for-gpu/references/raft.md](../categories/07_Statistical_Computing_and_ML/parallel-computing/references/optimize-for-gpu/references/raft.md) | RAFT (pylibraft) Reference · Installation and Setup | RAFT | DeviceResources, MAT, APIs |
| [references/optimize-for-gpu/references/transformation-examples.md](../categories/07_Statistical_Computing_and_ML/parallel-computing/references/optimize-for-gpu/references/transformation-examples.md) | Code Transformation Patterns · NumPy to CuPy |  | RandomForestClassifier, StandardScaler, GeoPandas |
| [references/optimize-for-gpu/references/warp.md](../categories/07_Statistical_Computing_and_ML/parallel-computing/references/optimize-for-gpu/references/warp.md) | NVIDIA Warp Reference — GPU Simulation & Spatial Computing · Installation | Warp | BVH, DLPack, HashGrid |
| [references/runtime-examples.md](../categories/07_Statistical_Computing_and_ML/parallel-computing/references/runtime-examples.md) | Python Quick Reference · R Quick Reference |  |  |

## pymc

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [references/distributions.md](../categories/07_Statistical_Computing_and_ML/pymc/references/distributions.md) | PyMC Distributions Reference · Continuous Distributions | 先验分布 | PyMC |
| [references/sampling_inference.md](../categories/07_Statistical_Computing_and_ML/pymc/references/sampling_inference.md) | PyMC Sampling and Inference Methods · MCMC Sampling Methods | 采样发散/R-hat/ADVI/ESS | PyMC, MAP, HalfNormal |
| [references/workflows.md](../categories/07_Statistical_Computing_and_ML/pymc/references/workflows.md) | PyMC Workflows and Common Patterns · Standard Bayesian Workflow |  | HalfNormal, PyMC |

## pytorch-lightning

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [references/best_practices.md](../categories/07_Statistical_Computing_and_ML/pytorch-lightning/references/best_practices.md) | Best Practices - PyTorch Lightning · Code Organization |  | MyModel, DataLoader |
| [references/callbacks.md](../categories/07_Statistical_Computing_and_ML/pytorch-lightning/references/callbacks.md) | Callbacks - Comprehensive Guide · Architecture | EarlyStopping/ModelCheckpoint | LearningRateMonitor, DeviceStatsMonitor, ModelSummary |
| [references/data_module.md](../categories/07_Statistical_Computing_and_ML/pytorch-lightning/references/data_module.md) | LightningDataModule - Comprehensive Guide · Core Problem It Solves | LightningDataModule | DataLoader, DataLoaders, MyDataset |
| [references/distributed_training.md](../categories/07_Statistical_Computing_and_ML/pytorch-lightning/references/distributed_training.md) | Distributed Training - Comprehensive Guide · Strategy Selection Guide | DeepSpeed/SLURM | FSDPStrategy, TransformerEncoderLayer, NCCL |
| [references/lightning_module.md](../categories/07_Statistical_Computing_and_ML/pytorch-lightning/references/lightning_module.md) | LightningModule - Comprehensive Guide · Core Structure |  | MyModel, DataLoader, DistributedSampler |
| [references/logging.md](../categories/07_Statistical_Computing_and_ML/pytorch-lightning/references/logging.md) | Logging - Comprehensive Guide · Supported Loggers | TensorBoard/WandbLogger | TensorBoardLogger, MLFlowLogger, CSVLogger |
| [references/trainer.md](../categories/07_Statistical_Computing_and_ML/pytorch-lightning/references/trainer.md) | Trainer - Comprehensive Guide · Core Purpose |  | LearningRateMonitor |

## scikit-learn

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [references/model_evaluation.md](../categories/07_Statistical_Computing_and_ML/scikit-learn/references/model_evaluation.md) | Model Selection and Evaluation Reference · Train-Test Split | GridSearchCV/ROC/AUC | RandomForestClassifier, StratifiedKFold, TimeSeriesSplit |
| [references/pipelines_and_composition.md](../categories/07_Statistical_Computing_and_ML/scikit-learn/references/pipelines_and_composition.md) | Pipelines and Composite Estimators Reference · Pipeline Basics | ColumnTransformer | StandardScaler, FeatureUnion, LogisticRegression |
| [references/preprocessing.md](../categories/07_Statistical_Computing_and_ML/scikit-learn/references/preprocessing.md) | Data Preprocessing and Feature Engineering Reference · Feature Scaling and Normalization | 标准化/独热编码/OneHotEncoder | StandardScaler, SimpleImputer, MinMaxScaler |
| [references/quick_reference.md](../categories/07_Statistical_Computing_and_ML/scikit-learn/references/quick_reference.md) | Scikit-learn Quick Reference · Common Import Patterns |  | RandomForestClassifier, StandardScaler, SimpleImputer |
| [references/supervised_learning.md](../categories/07_Statistical_Computing_and_ML/scikit-learn/references/supervised_learning.md) | Supervised Learning Reference · Linear Models | 随机森林/SVM | SVC, LogisticRegression, DecisionTreeClassifier |
| [references/unsupervised_learning.md](../categories/07_Statistical_Computing_and_ML/scikit-learn/references/unsupervised_learning.md) | Unsupervised Learning Reference · Clustering | KMeans/DBSCAN/HDBSCAN | MiniBatchKMeans, OPTICS, AgglomerativeClustering |

## statsmodels

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [references/discrete_choice.md](../categories/07_Statistical_Computing_and_ML/statsmodels/references/discrete_choice.md) | Discrete Choice Models Reference · Binary Models | Logit/Probit | MNLogit, BIC, NegativeBinomial |
| [references/glm.md](../categories/07_Statistical_Computing_and_ML/statsmodels/references/glm.md) | Generalized Linear Models (GLM) Reference · When to Use GLM |  | NegativeBinomial, IRLS, BIC |
| [references/linear_models.md](../categories/07_Statistical_Computing_and_ML/statsmodels/references/linear_models.md) | Linear Regression Models Reference · Core Model Classes | GLS/WLS | GLSAR, BIC, RLS |
| [references/model-examples.md](../categories/07_Statistical_Computing_and_ML/statsmodels/references/model-examples.md) | Quick Start Guide · Linear Regression (OLS) |  |  |
| [references/stats_diagnostics.md](../categories/07_Statistical_Computing_and_ML/statsmodels/references/stats_diagnostics.md) | Statistical Tests and Diagnostics Reference · Residual Diagnostics | 异方差/VIF/HAC | ANOVA, DFFITS, SEs |
| [references/time_series.md](../categories/07_Statistical_Computing_and_ML/statsmodels/references/time_series.md) | Time Series Analysis Reference · Univariate Time Series Models | SARIMAX/AIC | VARMAX, AutoReg, ARDL |

## timesfm-forecasting

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [examples/global-temperature/README.md](../categories/07_Statistical_Computing_and_ML/timesfm-forecasting/examples/global-temperature/README.md) | TimesFM Forecast Report: Global Temperature Anomaly (2025) · Executive Summary |  |  |
| [references/api_reference.md](../categories/07_Statistical_Computing_and_ML/timesfm-forecasting/references/api_reference.md) | TimesFM API Reference · Model Classes |  | ForecastConfig, RECOMMENDED, RuntimeError |
| [references/data_preparation.md](../categories/07_Statistical_Computing_and_ML/timesfm-forecasting/references/data_preparation.md) | Data Preparation for TimesFM · Input Format | 时序缺失值/XReg | NaNs |
| [references/forecast-workflows.md](../categories/07_Statistical_Computing_and_ML/timesfm-forecasting/references/forecast-workflows.md) | 📋 Common Workflows · Workflow 1: Single Series Forecast |  |  |
| [references/system_requirements.md](../categories/07_Statistical_Computing_and_ML/timesfm-forecasting/references/system_requirements.md) | System Requirements for TimesFM · Hardware Tiers | OOM | VRAM, RAM, ForecastConfig |

## torch-geometric

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [references/custom_datasets.md](../categories/07_Statistical_Computing_and_ML/torch-geometric/references/custom_datasets.md) | Custom Datasets — Full Reference · Quick: No Dataset Class Needed |  | RAM, InMemoryDataset, DataLoader |
| [references/explainability.md](../categories/07_Statistical_Computing_and_ML/torch-geometric/references/explainability.md) | GNN Explainability — Full Reference · The Explainer Interface | GNNExplainer | CaptumExplainer, PGExplainer, AttentionExplainer |
| [references/heterogeneous.md](../categories/07_Statistical_Computing_and_ML/torch-geometric/references/heterogeneous.md) | Heterogeneous Graph Learning — Full Reference · Creating HeteroData | 异构图/HeteroData | HeteroConv, HGTConv, SAGEConv |
| [references/link_prediction.md](../categories/07_Statistical_Computing_and_ML/torch-geometric/references/link_prediction.md) | Link Prediction — Full Reference · Edge Splitting | 链接预测 | VGAE, GCNConv, GAE |
| [references/message_passing.md](../categories/07_Statistical_Computing_and_ML/torch-geometric/references/message_passing.md) | Custom Message Passing Layers · MessagePassing API |  | MessagePassing, EdgeConv |
| [references/scaling.md](../categories/07_Statistical_Computing_and_ML/torch-geometric/references/scaling.md) | Scaling GNNs — Full Reference · Neighbor Sampling (NeighborLoader) | NeighborLoader | GNNs, LinkNeighborLoader, HGTLoader |

## grant-proposal-craft

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [references/template-map.md](../categories/08_Grants_and_Proposals/grant-proposal-craft/references/template-map.md) | 模板映射与大纲冻结 | 模板映射/大纲冻结 |  |

## nature-proposal-writer

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [README.md](../categories/08_Grants_and_Proposals/nature-proposal-writer/README.md) | nature-proposal-writer 技能 · 适合用它做什么 |  |  |
| [README_EN.md](../categories/08_Grants_and_Proposals/nature-proposal-writer/README_EN.md) | nature-proposal-writer Skill · What To Use It For |  |  |
| [references/chinese-review-writing-style.md](../categories/08_Grants_and_Proposals/nature-proposal-writer/references/chinese-review-writing-style.md) | Chinese Academic Review Writing Style · 标题命名 |  |  |
| [references/compose-mode.md](../categories/08_Grants_and_Proposals/nature-proposal-writer/references/compose-mode.md) | Compose mode · Adaptive intake |  |  |
| [references/decommit-pattern.md](../categories/08_Grants_and_Proposals/nature-proposal-writer/references/decommit-pattern.md) | 降承诺提案模式（De-commit Pattern） · 触发条件 | 降承诺 |  |
| [references/evaluation-rubric.md](../categories/08_Grants_and_Proposals/nature-proposal-writer/references/evaluation-rubric.md) | Evaluation rubric · 研究问题清晰度 — Does the text clearly state the problem? | 开题评分 |  |
| [references/export-archive.md](../categories/08_Grants_and_Proposals/nature-proposal-writer/references/export-archive.md) | Export and archive · Pre-delivery checks |  |  |
| [references/foundation-files.md](../categories/08_Grants_and_Proposals/nature-proposal-writer/references/foundation-files.md) | Foundation files · 00_scope.md |  |  |
| [references/gpt-handoff-revision-brief.md](../categories/08_Grants_and_Proposals/nature-proposal-writer/references/gpt-handoff-revision-brief.md) | GPT 改稿交接模式 · 使用时机 |  | GPT |
| [references/hybrid-mode.md](../categories/08_Grants_and_Proposals/nature-proposal-writer/references/hybrid-mode.md) | Hybrid mode · Flow |  |  |
| [references/partial-proposal-scope.md](../categories/08_Grants_and_Proposals/nature-proposal-writer/references/partial-proposal-scope.md) | Partial proposal scope control · Rule |  |  |
| [references/professor-dispatch.md](../categories/08_Grants_and_Proposals/nature-proposal-writer/references/professor-dispatch.md) | Professor dispatch · Dispatch contract |  |  |
| [references/project-structure.md](../categories/08_Grants_and_Proposals/nature-proposal-writer/references/project-structure.md) | Project structure · Files |  |  |
| [references/ref-renumbering-cascade.md](../categories/08_Grants_and_Proposals/nature-proposal-writer/references/ref-renumbering-cascade.md) | Reference Renumbering in docx Body Text · Problem | 引文重编号 |  |
| [references/research-anti-slop.md](../categories/08_Grants_and_Proposals/nature-proposal-writer/references/research-anti-slop.md) | Research anti-slop · Empty significance |  |  |
| [references/review-critique-methodology.md](../categories/08_Grants_and_Proposals/nature-proposal-writer/references/review-critique-methodology.md) | Review Critique Methodology · When to Load |  |  |
| [references/review-paper-framework.md](../categories/08_Grants_and_Proposals/nature-proposal-writer/references/review-paper-framework.md) | Review Paper Framework Design — Gap-Driven Approach · Phase 1: Literature landscape |  |  |
| [references/revise-mode.md](../categories/08_Grants_and_Proposals/nature-proposal-writer/references/revise-mode.md) | Revise mode · Step-by-step |  |  |
| [references/stopping-rules.md](../categories/08_Grants_and_Proposals/nature-proposal-writer/references/stopping-rules.md) | Stopping rules |  |  |
| [references/validation-checklist.md](../categories/08_Grants_and_Proposals/nature-proposal-writer/references/validation-checklist.md) | Gate 3 — Auto-Validation Checklist · 必检项 |  |  |
| [references/within-approved-proposal.md](../categories/08_Grants_and_Proposals/nature-proposal-writer/references/within-approved-proposal.md) | 提案内写作：在已立项本子框架内深化研究计划 · 触发条件 |  |  |
| [references/worked-example-quaternary-proposal.md](../categories/08_Grants_and_Proposals/nature-proposal-writer/references/worked-example-quaternary-proposal.md) | Worked example: materials proposal revise-mode evaluation · Pipeline flow applied |  |  |
| [templates/00_scope.md](../categories/08_Grants_and_Proposals/nature-proposal-writer/templates/00_scope.md) | Scope |  |  |
| [templates/01_research_canon.md](../categories/08_Grants_and_Proposals/nature-proposal-writer/templates/01_research_canon.md) | Research canon · Literature facts |  |  |
| [templates/02_evidence_table.md](../categories/08_Grants_and_Proposals/nature-proposal-writer/templates/02_evidence_table.md) | Evidence table |  |  |
| [templates/03_argument_map.md](../categories/08_Grants_and_Proposals/nature-proposal-writer/templates/03_argument_map.md) | Argument map · Scientific tension |  |  |
| [templates/04_section_contracts.md](../categories/08_Grants_and_Proposals/nature-proposal-writer/templates/04_section_contracts.md) | Section contracts · Section: |  |  |
| [templates/05_style_guide.md](../categories/08_Grants_and_Proposals/nature-proposal-writer/templates/05_style_guide.md) | Style guide |  |  |
| [templates/qa_report.md](../categories/08_Grants_and_Proposals/nature-proposal-writer/templates/qa_report.md) | QA report · Scores |  |  |
| [templates/revision_brief.md](../categories/08_Grants_and_Proposals/nature-proposal-writer/templates/revision_brief.md) | Revision brief |  |  |

## nsfc-write

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [references/fund-background-writer/assets/templates/structure_template.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-background-writer/assets/templates/structure_template.md) | NSFC 立项依据·研究意义 结构模板 · 整体结构 |  |  |
| [references/fund-background-writer/assets/templates/writing_style_guide.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-background-writer/assets/templates/writing_style_guide.md) | NSFC 立项依据·研究意义 写作风格指南 · 一、整体叙事逻辑 |  |  |
| [references/fund-background-writer/guide.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-background-writer/guide.md) | fund-background-writer · 技能范围 | 立项依据 |  |
| [references/fund-background-writer/references/boastful_expression_guidelines.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-background-writer/references/boastful_expression_guidelines.md) | "可能引起评审不适的表述"识别：判别与改写指南 · 总原则 |  |  |
| [references/fund-background-writer/references/data_search_strategy.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-background-writer/references/data_search_strategy.md) | 数据检索策略 · 优先来源（按优先级排序） |  |  |
| [references/fund-background-writer/references/dimension_coverage_design.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-background-writer/references/dimension_coverage_design.md) | 内容维度覆盖检查：设计说明 · 设计目的 |  |  |
| [references/fund-background-writer/references/dod_checklist.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-background-writer/references/dod_checklist.md) | Definition of Done（立项依据·研究意义部分） · 结构完整性 |  |  |
| [references/fund-background-writer/references/info_form.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-background-writer/references/info_form.md) | NSFC 写作信息表（模板） · 输入来源 |  |  |
| [references/fund-background-writer/references/methodology_term_examples.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-background-writer/references/methodology_term_examples.md) | 方法学术语误用对比示例 · 核心规则 |  |  |
| [references/fund-background-writer/references/policy_search_strategy.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-background-writer/references/policy_search_strategy.md) | 政策检索策略 · 优先来源（按优先级排序） |  |  |
| [references/fund-background-writer/references/scientific_hypothesis_guidelines.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-background-writer/references/scientific_hypothesis_guidelines.md) | 科学假设写作要点（用于立项依据） · 科学假设的本质 | 科学假设 |  |
| [references/fund-background-writer/references/scientific_question_guidelines.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-background-writer/references/scientific_question_guidelines.md) | 科学问题写作要点（用于立项依据） · 科学问题 ≠ 研究目标 |  |  |
| [references/fund-background-writer/references/theoretical_innovation_guidelines.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-background-writer/references/theoretical_innovation_guidelines.md) | 理论创新导向立项依据写作指南 · 核心口径 |  |  |
| [references/fund-literature-review-writer/guide.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-literature-review-writer/guide.md) | NSFC 文献综述与文献评述写作技能 · 核心定位 |  |  |
| [references/fund-literature-review-writer/knowledge_base/literature_mapping_rules.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-literature-review-writer/knowledge_base/literature_mapping_rules.md) | NSFC 文献→研究问题/方法/创新映射规则 · 一、文献→研究问题映射规则 |  |  |
| [references/fund-literature-review-writer/knowledge_base/literature_review_patterns.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-literature-review-writer/knowledge_base/literature_review_patterns.md) | NSFC 文献综述组织逻辑范式 · 一、五种项目类型的典型文献综述组织 |  |  |
| [references/fund-literature-review-writer/knowledge_base/literature_review_style_guide.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-literature-review-writer/knowledge_base/literature_review_style_guide.md) | NSFC 文献综述写作风格指南 · 一、文献综述的整体叙事逻辑 |  |  |
| [references/fund-literature-review-writer/references/anti_patterns.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-literature-review-writer/references/anti_patterns.md) | 反模式清单 · 一、文献摘要式输出 |  |  |
| [references/fund-literature-review-writer/references/fund-search-workflow.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-literature-review-writer/references/fund-search-workflow.md) | NSFC 基金文献搜索工作流 · 一、搜索定位：主题聚类 vs 逐条支撑 |  | MCP |
| [references/fund-literature-review-writer/references/info_form.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-literature-review-writer/references/info_form.md) | 用户输入信息表 · 一、必填信息 |  |  |
| [references/fund-literature-review-writer/references/literature_search_strategy.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-literature-review-writer/references/literature_search_strategy.md) | 文献检索策略 · 检索源一览 |  |  |
| [references/fund-literature-review-writer/references/nsfc-openalex-quicksearch.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-literature-review-writer/references/nsfc-openalex-quicksearch.md) | NSFC 申请书文献检索与引用生成 · 专项 Skill 路由 |  |  |
| [references/fund-literature-review-writer/references/output_skeletons.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-literature-review-writer/references/output_skeletons.md) | 输出骨架（论证功能，非固定模板） · 一、文献综述主体的论证功能骨架 |  |  |
| [references/fund-literature-review-writer/references/validation_menu.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-literature-review-writer/references/validation_menu.md) | 验证菜单 · 一、文献综述与研究内容的一致性检查 |  |  |
| [references/fund-literature-review-writer/search/references/api-reference.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-literature-review-writer/search/references/api-reference.md) | API 速查表 · 目录 |  | ISSN |
| [references/fund-literature-review-writer/search/references/data-schema.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-literature-review-writer/search/references/data-schema.md) | 统一数据结构 · 完整字段定义 |  |  |
| [references/fund-literature-review-writer/search/references/journal-tiers.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-literature-review-writer/search/references/journal-tiers.md) | 期刊分级（tier_score） · recency_score 评分表 | JCR/期刊分级 |  |
| [references/fund-literature-review-writer/search/references/search-strategy.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-literature-review-writer/search/references/search-strategy.md) | 搜索策略详细文档 · 目录 |  | MCP |
| [references/fund-research-content-writer/guide.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-research-content-writer/guide.md) | NSFC 研究方案写作助手 · 核心原则 | 关键科学问题 |  |
| [references/fund-research-content-writer/knowledge_base/research_content_style_guide.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-research-content-writer/knowledge_base/research_content_style_guide.md) | NSFC 研究方案写作风格指南 · 一、结构规范 |  |  |
| [references/fund-research-content-writer/knowledge_base/research_logic_patterns.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-research-content-writer/knowledge_base/research_logic_patterns.md) | NSFC 研究方案逻辑范式（面上项目） · 一、研究目标展开逻辑 |  |  |
| [references/fund-research-content-writer/references/anti_patterns.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-research-content-writer/references/anti_patterns.md) | 反模式清单 · 一、研究目标反模式 |  |  |
| [references/fund-research-content-writer/references/info_form.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-research-content-writer/references/info_form.md) | 用户输入信息表 · 基本信息 |  |  |
| [references/fund-research-content-writer/references/output_skeletons.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-research-content-writer/references/output_skeletons.md) | 输出骨架模板 · 一、研究目标 |  |  |
| [references/fund-research-content-writer/references/terminology_sheet.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-research-content-writer/references/terminology_sheet.md) | 术语口径对齐表 · 研究对象与边界 |  |  |
| [references/fund-research-content-writer/references/validation_menu.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-research-content-writer/references/validation_menu.md) | 质量验证菜单 · A. 闭环检查 |  |  |
| [references/fund-technical-route-writer/guide.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-technical-route-writer/guide.md) | NSFC「研究方法—技术路线—创新和特色」写作技能 · 核心定位 | 技术路线 |  |
| [references/fund-technical-route-writer/knowledge_base/innovation_patterns.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-technical-route-writer/knowledge_base/innovation_patterns.md) | 创新和特色凝练逻辑范式 · 一、研究内容→创新特色的提炼逻辑 | 创新点 |  |
| [references/fund-technical-route-writer/knowledge_base/innovation_style_guide.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-technical-route-writer/knowledge_base/innovation_style_guide.md) | 创新和特色写作风格指南 · 一、创新和特色的结构规范 |  |  |
| [references/fund-technical-route-writer/knowledge_base/methodology_patterns.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-technical-route-writer/knowledge_base/methodology_patterns.md) | 研究方法组织逻辑范式 · 一、研究内容→研究方法的推导逻辑 |  |  |
| [references/fund-technical-route-writer/knowledge_base/methodology_style_guide.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-technical-route-writer/knowledge_base/methodology_style_guide.md) | 研究方法写作风格指南 · 一、组织方式选择 |  |  |
| [references/fund-technical-route-writer/knowledge_base/technical_route_patterns.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-technical-route-writer/knowledge_base/technical_route_patterns.md) | 技术路线组织逻辑范式 · 一、研究内容→技术路线的构建逻辑 |  |  |
| [references/fund-technical-route-writer/knowledge_base/technical_route_style_guide.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-technical-route-writer/knowledge_base/technical_route_style_guide.md) | 技术路线写作风格指南 · 一、技术路线的结构规范 |  |  |
| [references/fund-technical-route-writer/references/anti_patterns.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-technical-route-writer/references/anti_patterns.md) | 反模式清单 · 一、研究方法反模式 |  |  |
| [references/fund-technical-route-writer/references/info_form.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-technical-route-writer/references/info_form.md) | 用户输入信息表 · 必填项 |  |  |
| [references/fund-technical-route-writer/references/output_skeletons.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-technical-route-writer/references/output_skeletons.md) | 输出骨架模板 · 面上/青年/省基金输出骨架 |  |  |
| [references/fund-technical-route-writer/references/terminology_sheet.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-technical-route-writer/references/terminology_sheet.md) | 术语表 · 研究方法相关 |  |  |
| [references/fund-technical-route-writer/references/validation_menu.md](../categories/08_Grants_and_Proposals/nsfc-write/references/fund-technical-route-writer/references/validation_menu.md) | 验证菜单 · 一、闭环检查 |  |  |
| [references/nsfc-figure/guide.md](../categories/08_Grants_and_Proposals/nsfc-write/references/nsfc-figure/guide.md) | NSFC 申请书图表制作指南 · 图表的重要性 | 技术路线图 |  |
| [references/policy-and-compliance.md](../categories/08_Grants_and_Proposals/nsfc-write/references/policy-and-compliance.md) | NSFC 申报政策与合规核查要点 · 申请书典型结构与精简原则 | 限项 |  |
| [references/project-sections.md](../categories/08_Grants_and_Proposals/nsfc-write/references/project-sections.md) | 正文部分 · 立项依据 | 研究基础 |  |
| [references/review-criteria.md](../categories/08_Grants_and_Proposals/nsfc-write/references/review-criteria.md) | 评审标准与评审视角 · 评审环境 |  |  |
| [references/writing-guide.md](../categories/08_Grants_and_Proposals/nsfc-write/references/writing-guide.md) | 写作指南 · 核心理念 |  |  |

## write-grant-proposal

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [references/methods-and-innovation.md](../categories/08_Grants_and_Proposals/write-grant-proposal/references/methods-and-innovation.md) | 第4步：写技术路线 · 4.0 总体技术路线 |  |  |
| [references/needs-and-content.md](../categories/08_Grants_and_Proposals/write-grant-proposal/references/needs-and-content.md) | 第1步：写概述/需求分析 · 第2步：写研究目标 | 需求分析 |  |
| [references/schedule-and-acceptance.md](../categories/08_Grants_and_Proposals/write-grant-proposal/references/schedule-and-acceptance.md) | 第6步：写进度安排 · 第7步：写技术指标/考核指标及验证方法 | 验收指标/进度安排 |  |

## ai-visual-assets

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [references/legacy-workflows.md](../categories/09_Figures_Slides_and_Documents/ai-visual-assets/references/legacy-workflows.md) | 旧版工作流（保留供参考） · 来自 latex-posters：海报视觉元素生成 | 海报视觉元素 | MANDATORY, GIANT, SIMPLE |

## diagrams-as-code

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [assets/examples/example-research-report.md](../categories/09_Figures_Slides_and_Documents/diagrams-as-code/assets/examples/example-research-report.md) | CRISPR-Based Gene Editing Efficiency Analysis · 📋 Overview |  | gRNA, HEK293T, gRNAs |
| [references/diagrams/architecture.md](../categories/09_Figures_Slides_and_Documents/diagrams-as-code/references/diagrams/architecture.md) | Architecture Diagram · Exemplar Diagram |  | VPC |
| [references/diagrams/block.md](../categories/09_Figures_Slides_and_Documents/diagrams-as-code/references/diagrams/block.md) | Block Diagram · Exemplar Diagram | 块图 | PostgreSQL |
| [references/diagrams/c4.md](../categories/09_Figures_Slides_and_Documents/diagrams-as-code/references/diagrams/c4.md) | C4 Diagram · Exemplar Diagram — System Context | C4 | UpdateRelStyle, ContainerDb, SQL |
| [references/diagrams/class.md](../categories/09_Figures_Slides_and_Documents/diagrams-as-code/references/diagrams/class.md) | Class Diagram · Exemplar Diagram | 类图 | DeliveryStatus, DeliveryAttempt, getStatus |
| [references/diagrams/complex_examples.md](../categories/09_Figures_Slides_and_Documents/diagrams-as-code/references/diagrams/complex_examples.md) | Composing Complex Diagram Sets · When to Compose Multiple Diagrams |  | MFA, classDef, SESSION |
| [references/diagrams/er.md](../categories/09_Figures_Slides_and_Documents/diagrams-as-code/references/diagrams/er.md) | Entity Relationship (ER) Diagram · Exemplar Diagram |  | erDiagram, MEMBER, ORGANIZATION |
| [references/diagrams/flowchart.md](../categories/09_Figures_Slides_and_Documents/diagrams-as-code/references/diagrams/flowchart.md) | Flowchart · Exemplar Diagram |  | classDef |
| [references/diagrams/gantt.md](../categories/09_Figures_Slides_and_Documents/diagrams-as-code/references/diagrams/gantt.md) | Gantt Chart · Exemplar Diagram | 甘特图/Gantt | axisFormat, dateFormat |
| [references/diagrams/git_graph.md](../categories/09_Figures_Slides_and_Documents/diagrams-as-code/references/diagrams/git_graph.md) | Git Graph · Exemplar Diagram | Git分支图 | gitGraph |
| [references/diagrams/kanban.md](../categories/09_Figures_Slides_and_Documents/diagrams-as-code/references/diagrams/kanban.md) | Kanban Board · Exemplar Diagram | 看板 |  |
| [references/diagrams/mindmap.md](../categories/09_Figures_Slides_and_Documents/diagrams-as-code/references/diagrams/mindmap.md) | Mindmap · Exemplar Diagram | 思维导图 |  |
| [references/diagrams/packet.md](../categories/09_Figures_Slides_and_Documents/diagrams-as-code/references/diagrams/packet.md) | Packet Diagram · Exemplar Diagram | 数据包图 |  |
| [references/diagrams/pie.md](../categories/09_Figures_Slides_and_Documents/diagrams-as-code/references/diagrams/pie.md) | Pie Chart · Exemplar Diagram | 饼图 |  |
| [references/diagrams/quadrant.md](../categories/09_Figures_Slides_and_Documents/diagrams-as-code/references/diagrams/quadrant.md) | Quadrant Chart · Exemplar Diagram | 象限图 | quadrantChart |
| [references/diagrams/radar.md](../categories/09_Figures_Slides_and_Documents/diagrams-as-code/references/diagrams/radar.md) | Radar Chart · Exemplar Diagram | 雷达图 | showLegend |
| [references/diagrams/requirement.md](../categories/09_Figures_Slides_and_Documents/diagrams-as-code/references/diagrams/requirement.md) | Requirement Diagram · Exemplar Diagram | 需求图 | requirementDiagram |
| [references/diagrams/sankey.md](../categories/09_Figures_Slides_and_Documents/diagrams-as-code/references/diagrams/sankey.md) | Sankey Diagram · Exemplar Diagram | 桑基图/Sankey |  |
| [references/diagrams/sequence.md](../categories/09_Figures_Slides_and_Documents/diagrams-as-code/references/diagrams/sequence.md) | Sequence Diagram · Exemplar Diagram | 时序图 | sequenceDiagram |
| [references/diagrams/state.md](../categories/09_Figures_Slides_and_Documents/diagrams-as-code/references/diagrams/state.md) | State Diagram · Exemplar Diagram | 状态图 | stateDiagram, WaitApproval, PaymentPending |
| [references/diagrams/timeline.md](../categories/09_Figures_Slides_and_Documents/diagrams-as-code/references/diagrams/timeline.md) | Timeline · Exemplar Diagram | 时间线 |  |
| [references/diagrams/treemap.md](../categories/09_Figures_Slides_and_Documents/diagrams-as-code/references/diagrams/treemap.md) | Treemap Diagram · Exemplar Diagram | 矩形树图 |  |
| [references/diagrams/user_journey.md](../categories/09_Figures_Slides_and_Documents/diagrams-as-code/references/diagrams/user_journey.md) | User Journey · Exemplar Diagram | 用户旅程 |  |
| [references/diagrams/xy_chart.md](../categories/09_Figures_Slides_and_Documents/diagrams-as-code/references/diagrams/xy_chart.md) | XY Chart · Exemplar Diagram | XY图 |  |
| [references/diagrams/zenuml.md](../categories/09_Figures_Slides_and_Documents/diagrams-as-code/references/diagrams/zenuml.md) | ZenUML Sequence Diagram · Exemplar Diagram | ZenUML | AuthAPI |
| [references/markdown_style_guide.md](../categories/09_Figures_Slides_and_Documents/diagrams-as-code/references/markdown_style_guide.md) | Markdown Style Guide · Quick Start for Agents |  | NNNNNNNN, PRs |
| [references/mermaid_style_guide.md](../categories/09_Figures_Slides_and_Documents/diagrams-as-code/references/mermaid_style_guide.md) | Mermaid Diagram Style Guide · Quick Start for Agents |  | classDef |
| [templates/decision_record.md](../categories/09_Figures_Slides_and_Documents/diagrams-as-code/templates/decision_record.md) | Decision Record (ADR/RFC) Template · How to Use | ADR | RFC, ADR-NNN |
| [templates/how_to_guide.md](../categories/09_Figures_Slides_and_Documents/diagrams-as-code/templates/how_to_guide.md) | How-To / Tutorial Guide Template · How to Use |  |  |
| [templates/issue.md](../categories/09_Figures_Slides_and_Documents/diagrams-as-code/templates/issue.md) | Issue Documentation Template · File Convention |  |  |
| [templates/kanban.md](../categories/09_Figures_Slides_and_Documents/diagrams-as-code/templates/kanban.md) | Kanban Board Documentation Template · File Convention |  | WIP |
| [templates/presentation.md](../categories/09_Figures_Slides_and_Documents/diagrams-as-code/templates/presentation.md) | Presentation / Briefing Template · How to Use |  |  |
| [templates/project_documentation.md](../categories/09_Figures_Slides_and_Documents/diagrams-as-code/templates/project_documentation.md) | Project Documentation Template · How to Use |  |  |
| [templates/pull_request.md](../categories/09_Figures_Slides_and_Documents/diagrams-as-code/templates/pull_request.md) | Pull Request Documentation Template · File Convention |  | PR-NUMBER |
| [templates/research_paper.md](../categories/09_Figures_Slides_and_Documents/diagrams-as-code/templates/research_paper.md) | Research Paper / Technical Analysis Template · How to Use |  |  |
| [templates/status_report.md](../categories/09_Figures_Slides_and_Documents/diagrams-as-code/templates/status_report.md) | Status Report / Executive Briefing Template · How to Use |  |  |

## document-to-markdown

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [assets/example_usage.md](../categories/09_Figures_Slides_and_Documents/document-to-markdown/assets/example_usage.md) | MarkItDown Example Usage · Basic Examples |  | OpenAI |
| [references/api_reference.md](../categories/09_Figures_Slides_and_Documents/document-to-markdown/references/api_reference.md) | MarkItDown API Reference · Core Classes | MarkItDown | DocumentConverter, DocumentConverterResult, OpenRouter |
| [references/file_formats.md](../categories/09_Figures_Slides_and_Documents/document-to-markdown/references/file_formats.md) | File Format Support · Document Formats | EPUB/YouTube | OpenAI, XML |

## figure-pipeline

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [assets/design_brief.example.md](../categories/09_Figures_Slides_and_Documents/figure-pipeline/assets/design_brief.example.md) | Figure design brief · Figure identity |  |  |
| [references/architecture-and-multipanel-design.md](../categories/09_Figures_Slides_and_Documents/figure-pipeline/references/architecture-and-multipanel-design.md) | Architecture and multi-panel design · Architecture diagrams | 多面板布局 |  |
| [references/figure-planning.md](../categories/09_Figures_Slides_and_Documents/figure-pipeline/references/figure-planning.md) | Figure Planner · When To Use |  |  |
| [references/reference-deconstruction.md](../categories/09_Figures_Slides_and_Documents/figure-pipeline/references/reference-deconstruction.md) | Reference figure deconstruction · Analysis template | 参考图复刻 |  |
| [references/research-figure-process.md](../categories/09_Figures_Slides_and_Documents/figure-pipeline/references/research-figure-process.md) | Research figure process · Phase 0 - Define the scientific job |  |  |
| [references/scientific-visual-qa.md](../categories/09_Figures_Slides_and_Documents/figure-pipeline/references/scientific-visual-qa.md) | Scientific and visual QA · Scientific correctness | 图件目检 |  |

## latex-posters

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [assets/poster_quality_checklist.md](../categories/09_Figures_Slides_and_Documents/latex-posters/assets/poster_quality_checklist.md) | Research Poster Quality Checklist · Pre-Compilation Checks | 海报验收 |  |
| [references/README.md](../categories/09_Figures_Slides_and_Documents/latex-posters/references/README.md) | LaTeX Research Poster Generation Skill · Quick Start |  |  |
| [references/latex_poster_packages.md](../categories/09_Figures_Slides_and_Documents/latex-posters/references/latex_poster_packages.md) | LaTeX Poster Packages: Comprehensive Comparison · Package Comparison Matrix |  | RGB, borderColor, headerColorOne |
| [references/poster_content_guide.md](../categories/09_Figures_Slides_and_Documents/latex-posters/references/poster_content_guide.md) | Research Poster Content Guide · Core Content Principles | 海报内容精简 | RNA |
| [references/poster_design_principles.md](../categories/09_Figures_Slides_and_Documents/latex-posters/references/poster_design_principles.md) | Research Poster Design Principles · Core Design Principles | 无障碍配色 | RGB, WCAG |
| [references/poster_layout_design.md](../categories/09_Figures_Slides_and_Documents/latex-posters/references/poster_layout_design.md) | Poster Layout and Design Guide · Grid Systems and Column Layouts | 海报分栏 |  |

## office-documents

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [references/excel/guide.md](../categories/09_Figures_Slides_and_Documents/office-documents/references/excel/guide.md) | Excel 工作簿（.xlsx） · 何时使用 | 工作簿/公式重算 | LibreOffice |
| [references/pdf/guide.md](../categories/09_Figures_Slides_and_Documents/office-documents/references/pdf/guide.md) | PDF 文档（.pdf） · 何时使用 | 水印/PDF拆分/AcroForm | OCR |
| [references/powerpoint/guide.md](../categories/09_Figures_Slides_and_Documents/office-documents/references/powerpoint/guide.md) | PowerPoint 演示文稿（.pptx） · 何时使用 | 演讲者备注 |  |
| [references/word/guide.md](../categories/09_Figures_Slides_and_Documents/office-documents/references/word/guide.md) | Word 文档（.docx） · 何时使用 | 修订痕迹/批注 | eastAsia |

## paper-to-deck

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [README.md](../categories/09_Figures_Slides_and_Documents/paper-to-deck/README.md) | nature-paper2ppt 技能 · 适合用它做什么 |  |  |
| [README_EN.md](../categories/09_Figures_Slides_and_Documents/paper-to-deck/README_EN.md) | nature-paper2ppt Skill · What To Use It For |  |  |
| [references/design-and-layout.md](../categories/09_Figures_Slides_and_Documents/paper-to-deck/references/design-and-layout.md) | Design and layout · Plan the visual rhythm before authoring |  |  |
| [references/figure-assets.md](../categories/09_Figures_Slides_and_Documents/paper-to-deck/references/figure-assets.md) | Figure and table assets · Step 4 detail — select figures as evidence, not decoration | 组会原图提取 |  |
| [references/self-review.md](../categories/09_Figures_Slides_and_Documents/paper-to-deck/references/self-review.md) | Self-review and verification · The loop |  | PPTX |
| [static/core/output-and-quality.md](../categories/09_Figures_Slides_and_Documents/paper-to-deck/static/core/output-and-quality.md) | Output files, citation, and quality rules · Citation and attribution rules |  | PPTX |
| [static/core/principles.md](../categories/09_Figures_Slides_and_Documents/paper-to-deck/static/core/principles.md) | Core principles (paper2ppt) · Purpose |  | PPTX |
| [static/core/toolchain.md](../categories/09_Figures_Slides_and_Documents/paper-to-deck/static/core/toolchain.md) | Toolchain policy and fast path · Toolchain policy |  | PPTX |
| [static/core/workflow.md](../categories/09_Figures_Slides_and_Documents/paper-to-deck/static/core/workflow.md) | Workflow · Step 1. Read and extract source material |  | PPTX |
| [static/fragments/paper_type/clinical.md](../categories/09_Figures_Slides_and_Documents/paper-to-deck/static/fragments/paper_type/clinical.md) | Paper type: clinical / population / intervention · Presentation arc — design-to-inference | 临床论文汇报 |  |
| [static/fragments/paper_type/discovery.md](../categories/09_Figures_Slides_and_Documents/paper-to-deck/static/fragments/paper_type/discovery.md) | Paper type: discovery / mechanism · Presentation arc — question-to-evidence |  |  |
| [static/fragments/paper_type/materials.md](../categories/09_Figures_Slides_and_Documents/paper-to-deck/static/fragments/paper_type/materials.md) | Paper type: materials / chemistry / physics / engineering |  |  |
| [static/fragments/paper_type/methods.md](../categories/09_Figures_Slides_and_Documents/paper-to-deck/static/fragments/paper_type/methods.md) | Paper type: methods / AI / tool / algorithm · Presentation arc — problem-to-solution |  |  |
| [static/fragments/paper_type/resource.md](../categories/09_Figures_Slides_and_Documents/paper-to-deck/static/fragments/paper_type/resource.md) | Paper type: resource / dataset / atlas / omics / benchmark |  |  |
| [static/fragments/paper_type/review.md](../categories/09_Figures_Slides_and_Documents/paper-to-deck/static/fragments/paper_type/review.md) | Paper type: review / perspective / commentary · Presentation arc — evidence-map |  |  |

## plot-specs

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [references/color_palettes.md](../categories/09_Figures_Slides_and_Documents/plot-specs/references/color_palettes.md) | Scientific Color Palettes and Guidelines · Colorblind-Friendly Palettes | 色盲友好配色 | RGB |
| [references/journal_requirements.md](../categories/09_Figures_Slides_and_Documents/plot-specs/references/journal_requirements.md) | Journal-Specific Figure Requirements · Nature Portfolio (Nature, Nature Methods, etc.) | TIFF/CMYK | EPS, RGB, ACS |
| [references/library_recipes.md](../categories/09_Figures_Slides_and_Documents/plot-specs/references/library_recipes.md) | Working with Different Plotting Libraries · Matplotlib |  | transAxes |
| [references/matplotlib_examples.md](../categories/09_Figures_Slides_and_Documents/plot-specs/references/matplotlib_examples.md) | Publication-Ready Matplotlib Examples · Setup and Configuration | Matplotlib/rcParams | transAxes |
| [references/plot-examples.md](../categories/09_Figures_Slides_and_Documents/plot-specs/references/plot-examples.md) | Common Tasks · Task 1: Create a Publication-Ready Line Plot |  |  |
| [references/publication_guidelines.md](../categories/09_Figures_Slides_and_Documents/plot-specs/references/publication_guidelines.md) | Publication-Ready Figure Guidelines · Core Principles |  | EPS, JPEG |

## talk-decks

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [assets/powerpoint_design_guide.md](../categories/09_Figures_Slides_and_Documents/talk-decks/assets/powerpoint_design_guide.md) | PowerPoint Design Guide for Scientific Presentations · Using the PPTX Skill | PowerPoint设计 | DESIGN, addText, fontSize |
| [assets/timing_guidelines.md](../categories/09_Figures_Slides_and_Documents/talk-decks/assets/timing_guidelines.md) | Presentation Timing Guidelines · The One-Slide-Per-Minute Rule | 时间分配/排练超时 |  |
| [references/beamer_guide.md](../categories/09_Figures_Slides_and_Documents/talk-decks/references/beamer_guide.md) | LaTeX Beamer Guide for Scientific Presentations · Why Use Beamer? | Beamer |  |
| [references/data_visualization_slides.md](../categories/09_Figures_Slides_and_Documents/talk-decks/references/data_visualization_slides.md) | Data Visualization for Slides · Key Principles for Presentation Figures | 幻灯片图表 | DON, rcParams |
| [references/presentation_structure.md](../categories/09_Figures_Slides_and_Documents/talk-decks/references/presentation_structure.md) | Presentation Structure Guide · Core Narrative Structure | 演讲节奏 |  |
| [references/slide_design_principles.md](../categories/09_Figures_Slides_and_Documents/talk-decks/references/slide_design_principles.md) | Slide Design Principles for Scientific Presentations · Core Design Principles | 幻灯片布局 |  |
| [references/talk_types_guide.md](../categories/09_Figures_Slides_and_Documents/talk-decks/references/talk_types_guide.md) | Scientific Talk Types Guide · Conference Talks | 报告类型 |  |
| [references/visual_review_workflow.md](../categories/09_Figures_Slides_and_Documents/talk-decks/references/visual_review_workflow.md) | Visual Review Workflow for Presentations · ⚠️ CRITICAL RULE: NEVER READ PDF PRESENTATIONS DIRECTLY | 放映目检 | PyMuPDF, ImageMagick, RULE |

## code-review

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [checklist.md](../categories/10_Code_and_Workflow_Discipline/code-review/checklist.md) | Code Review Checklist · Logic Errors | 越界错误/useEffect |  |
| [references/karpathy-guidelines.md](../categories/10_Code_and_Workflow_Discipline/code-review/references/karpathy-guidelines.md) | Karpathy Guidelines · Think Before Coding | Karpathy/过度工程 |  |

## planning-with-files

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [examples.md](../categories/10_Code_and_Workflow_Discipline/planning-with-files/examples.md) | Examples: Planning with Files in Action · Example 1: Research Task |  | useTheme |
| [reference.md](../categories/10_Code_and_Workflow_Discipline/planning-with-files/reference.md) | Reference: Manus Context Engineering Principles · The 6 Manus Principles | 上下文工程 |  |
| [templates/findings.md](../categories/10_Code_and_Workflow_Discipline/planning-with-files/templates/findings.md) | Findings: project · How to use |  |  |
| [templates/loop.md](../categories/10_Code_and_Workflow_Discipline/planning-with-files/templates/loop.md) | Planning-aware loop prompt |  |  |
| [templates/progress.md](../categories/10_Code_and_Workflow_Discipline/planning-with-files/templates/progress.md) | Progress Log: project · Current session (YYYY-MM-DD HH:MM) |  |  |
| [templates/task_plan.md](../categories/10_Code_and_Workflow_Discipline/planning-with-files/templates/task_plan.md) | Task Plan: one-line goal · Goal | 阶段跟踪 |  |

## project-organization

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [references/content-consolidation/guide.md](../categories/10_Code_and_Workflow_Discipline/project-organization/references/content-consolidation/guide.md) | Content Consolidation · The default shape |  |  |
| [references/content-consolidation/references/merge-analysis.md](../categories/10_Code_and_Workflow_Discipline/project-organization/references/content-consolidation/references/merge-analysis.md) | Merge analysis techniques · Inventory before deciding | 文档合并 |  |
| [references/content-consolidation/references/merge-discipline.md](../categories/10_Code_and_Workflow_Discipline/project-organization/references/content-consolidation/references/merge-discipline.md) | Merge discipline · Read everything before deciding anything |  |  |
| [references/research-defaults.md](../categories/10_Code_and_Workflow_Discipline/project-organization/references/research-defaults.md) | Research defaults and provenance · Source and strength of the preferences |  |  |
| [references/task-closeout/guide.md](../categories/10_Code_and_Workflow_Discipline/project-organization/references/task-closeout/guide.md) | Task Closeout · The three sections | 任务收尾 |  |
| [references/task-closeout/references/evidence-handoff.md](../categories/10_Code_and_Workflow_Discipline/project-organization/references/task-closeout/references/evidence-handoff.md) | Evidence and handoff · The handoff template | 证据交接 |  |
| [references/task-closeout/sections/current-truth.md](../categories/10_Code_and_Workflow_Discipline/project-organization/references/task-closeout/sections/current-truth.md) | Principle: Current truth in existing files · Update in place; do not accrete |  |  |
| [references/task-closeout/sections/evidence-integrity.md](../categories/10_Code_and_Workflow_Discipline/project-organization/references/task-closeout/sections/evidence-integrity.md) | Principle: Honest evidence and expiry · Link conclusions to outputs |  |  |
| [references/task-closeout/sections/lean-tree.md](../categories/10_Code_and_Workflow_Discipline/project-organization/references/task-closeout/sections/lean-tree.md) | Principle: Leaving a lean tree · Place deliverables where they belong | 目录瘦身 |  |

## safe-destructive-changes

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [references/execution-safety.md](../categories/10_Code_and_Workflow_Discipline/safe-destructive-changes/references/execution-safety.md) | Execution safety · The baseline | 路径核对/批量改名 |  |

## verification-discipline

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [references/incremental-verification.md](../categories/10_Code_and_Workflow_Discipline/verification-discipline/references/incremental-verification.md) | Incremental Verification · The Core Rule |  |  |
| [references/pre-run-consistency-check.md](../categories/10_Code_and_Workflow_Discipline/verification-discipline/references/pre-run-consistency-check.md) | Pre-Run Consistency Check · The Core Rule |  |  |
| [references/verification-scope/guide.md](../categories/10_Code_and_Workflow_Discipline/verification-discipline/references/verification-scope/guide.md) | Verification Scope · Route |  |  |
| [references/verification-scope/references/dependency-taxonomy.md](../categories/10_Code_and_Workflow_Discipline/verification-discipline/references/verification-scope/references/dependency-taxonomy.md) | What counts as a dependency · The five kinds | 依赖分类 |  |
| [references/verification-trust/guide.md](../categories/10_Code_and_Workflow_Discipline/verification-discipline/references/verification-trust/guide.md) | Verification Trust · Run the check; do not cite the check |  |  |
| [references/verification-trust/references/honest-reporting.md](../categories/10_Code_and_Workflow_Discipline/verification-discipline/references/verification-trust/references/honest-reporting.md) | Honest reporting · The baseline that makes "nothing was lost" checkable | 如实报告 |  |

## skill-library-architecture

| 子文档 | 主题线索 | 直达词 | 待辨别专名 |
|---|---|---|---|
| [references/atomic-refactoring-playbook.md](../meta/skill-library-architecture/references/atomic-refactoring-playbook.md) | 原子化重构操作手册（Atomic Refactoring Playbook） · 技能内原子拆分（Intra-Skill Atomic Split） | 原子化拆分/渐进披露 |  |
| [references/multi-agent-and-governance-checklist.md](../meta/skill-library-architecture/references/multi-agent-and-governance-checklist.md) | 多 Agent 适配与仓库治理检查清单 · 客户端上下文注入预算 | 跨端挂载 | YAML |
