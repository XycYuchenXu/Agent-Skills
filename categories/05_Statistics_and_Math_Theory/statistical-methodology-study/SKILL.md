---
name: statistical-methodology-study
description: 'Formulate statistical research problems (DGP, estimand, assumptions), design estimators/algorithms, analyze asymptotic theory (consistency, normality, minimax), and validate methodology outputs. Triggers: dgp formulation, 统计问题形式化, 统计方法设计.'
description_zh: 统计方法论全流程研究：问题形式化（DGP/目标参数）、估计量与算法设计、渐近理论分析（一致性/渐近正态/极小极大）及结果链条校验。
license: CC-BY-NC-SA-4.0
---
# Statistical Methodology Study

Unified router for the four theoretical and methodological stages of a statistical research project, sharing one `topic_id: TXX` handoff schema (`progress/<TOPIC_ID>/step0..step6` and `experiments/<TOPIC_ID>/`).

## Stage Routing

| Stage | When to Load | Reference |
|---|---|---|
| **Step 0 — Problem Formulation** | Define observed data, DGP, target estimand, assumptions, claims, and theory targets | [references/problem-formulation.md](references/problem-formulation.md) |
| **Step 1 — Method Design** | Propose estimator, loss/algorithm, tuning, baselines, ablations, diagnostics, and method-to-claim map | [references/method-design.md](references/method-design.md) |
| **Step 2 — Theory Analysis** | Derive identifiability, bias/variance, consistency, asymptotic normality, coverage, or minimax bounds | [references/theory-analysis.md](references/theory-analysis.md) |
| **Step 3 — Simulation Study** | Design and run Monte Carlo benchmarks (delegated to standalone skill) | `statistical-experimental-evaluation` |
| **Step 6 — Result Validation** | Audit problem-method-theory-simulation alignment and claim consistency | [references/result-validation.md](references/result-validation.md) |

If a claim in the main draft could change which proof or simulation is worth pursuing, consider the optional development review in `academic-paper-reviewer` before committing resources.

## Core Discipline

1. Load only the stage reference(s) needed for the current step.
2. Preserve the `topic_id` / `claim_id` (`C1`, `C2`, ...) identifiers across stages so `result-validation.md` can verify end-to-end alignment.
3. For Monte Carlo simulation execution and row-oriented `metrics.json` schemas, invoke `statistical-experimental-evaluation`.
