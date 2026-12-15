# Third-Party Notices · 上游来源与许可

本仓库对第三方技能保留原始归属与许可；原创部分按根目录 [LICENSE](../LICENSE) 处理。
逐技能的机器可读清单见 [licenses.json](../licenses.json)，人读矩阵见 [license-matrix.md](license-matrix.md)。

---

## 1. 已核实上游仓库

### 1.1 [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) — MIT — 16 个技能

统计、机器学习与生命科学工具技能集（本库保留与统计、计量、绘图、交付相关的部分）。

`aeon` `citation-management` `document-to-markdown` `literature-review` `paper-lookup` `peer-review` `plot-specs` `pymc` `pytorch-lightning` `pyzotero` `scientific-critical-thinking` `scikit-learn` `statistical-analysis` `statsmodels` `sympy` `talk-decks`

### 1.2 [stephenturner/skill-deslop](https://github.com/stephenturner/skill-deslop) — MIT — 1 个独立技能 + 7 项合并基元

去 AI 味文案改写技能集。`claim-calibration` 保留为独立技能；其余 7 项表层原语（`lexicon-deflation`、`rhetoric-repair`、`sentence-syntax-repair`、`sentence-chain-repair`、`punctuation-discipline`、`paragraph-opening-repair`、`heading-and-list-hygiene`）已无损收口至 `de-ai-tone/references/primitives/` 并保留 MIT 归属与正文。

`claim-calibration`

### 1.3 [ftdq/nature-skills](https://github.com/ftdq/nature-skills) — MIT — 2 个技能

Nature 系列论文写作、阅读与组会汇报技能。

`nature-reader` `paper-to-deck`

### 1.4 [larashero3-dotcom/lieflat-less-ai-tone](https://github.com/larashero3-dotcom/lieflat-less-ai-tone) — MIT — 1 个技能

中文去 AI 味技能。

`de-ai-tone`

### 1.5 [Kiterlin/anti-defensive-writing](https://github.com/Kiterlin/anti-defensive-writing) — MIT — 1 个技能

去除防御性/自审式写作语气。

`stance-and-posture-repair`

### 1.6 [HKUSTDial/Supervisor-Skills](https://github.com/HKUSTDial/Supervisor-Skills) — **CC BY-NC-SA 4.0** — 3 个技能

Copyright (c) 2026 Yuyu Luo (methodology) and contributors。**不可商用**；改编作品须以相同许可共享；须保留署名。

`intro-drafter` `idea-evaluator` `pre-submission-reviewer`

### 1.7 [voidborne-d/humanize-chinese](https://github.com/voidborne-d/humanize-chinese) — **MIT (Non-Commercial)** — 随 1 个技能作为参考材料

Copyright (c) 2026 voidborne-d (sway)。仅许可原文（`references/LICENSE-humanize-chinese.txt`）与据此整理的语体划分随
`de-ai-tone` 保留；上游 README 正文未随仓库分发。许可限制与文件同行，`de-ai-tone/NOTICE.md` 有逐条说明。

### 1.8 [WUBING2023/PaperSpine](https://github.com/WUBING2023/PaperSpine) — MIT — 随 1 个技能分发的 CLI

Copyright (c) 2026 PaperSpine contributors。`src/scripts/` 的 52 个文件引入到
`categories/02_Manuscript_and_LaTeX/paper-spine/scripts/`，许可全文见该技能目录下 `LICENSE-PaperSpine.txt`，
本地评审提示调整见 `paper-spine/NOTICE.md`。这些脚本单独取用时按 MIT。

## 2. 仅署名、无公开仓库（1 位作者 / 2 个技能）

Clayton Young / Superior Byte Works, LLC（@borealBytes）：`diagrams-as-code` `timesfm-forecasting`。
仅署名、无公开仓库，不臆造链接。

## 3. 本仓库原创 / 整理（37 个）

**01_Text_Editing_Primitives**（3）：`academic-writing-standards` `register-conversion` `write-scientific-manuscript`

**02_Manuscript_and_LaTeX**（5）：`latex-source-editing` `manuscript-optimizer` `ml-paper-writing` `paper-spine` `theory-paper-writing`

**03_Review_and_Rebuttal**（2）：`academic-paper-reviewer` `rebuttal-response`

**04_Literature_and_Research_Design**（2）：`claim-source-verification` `deep-research`

**05_Statistics_and_Math_Theory**（3）：`identification-proofs` `proof-architect` `statistical-methodology-study`

**06_Econometrics_and_Causal_Inference**（4）：`aer-replication` `causal-inference-mixtape` `empirical-analysis-workflows` `p-hacking-immunization`

**07_Statistical_Computing_and_ML**（2）：`parallel-computing` `torch-geometric`

**08_Grants_and_Proposals**（5）：`grant-proposal-craft` `nature-proposal-writer` `nsfc-write` `talent-program-application` `write-grant-proposal`

**09_Figures_Slides_and_Documents**（4）：`ai-visual-assets` `figure-pipeline` `latex-posters` `office-documents`

**10_Code_and_Workflow_Discipline**（6）：`code-review` `planning-with-files` `project-organization` `repomix` `safe-destructive-changes` `verification-discipline`

**meta（独立元技能）**（1）：`skill-library-architecture`
