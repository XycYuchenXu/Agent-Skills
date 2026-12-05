---
name: statistical-experimental-evaluation
description: 'Design and run Monte Carlo simulations to benchmark statistical methods across sample sizes, dimensions, noise, and misspecification against baselines. Triggers: monte carlo, simulation study, 蒙特卡洛模拟, 统计仿真.'
description_zh: 严格实验评估协议设计：规范制定基线选取、消融对照、超参数调优网格及统计抽样方案。 适用场景与触发词：实验评估协议, 实验对照设计, 基线对比方案, 统计抽样规范, 严谨实验方案。
metadata:
  category: domain
  trigger-keywords: experiment,simulation,evaluation,comparison,baseline,ablation,metrics,diagnostics,statistical evidence
  applicable-stages: 7,8,9,10,11,12,13,14
  priority: '1'
license: CC-BY-NC-SA-4.0
---
# Statistical Experimental Evaluation

## Overview

Use this skill after formulation, method proposal, and theory (see `statistical-methodology-study`). For ablations, vary one factor at a time (cumulative add-in or leave-one-out) and keep parameter/compute budgets matched across compared baselines. Experiments
should test specific claims and theoretical predictions.

## Experiment Plan

Define:

- Conditions or data-generating processes
- Real data source or synthetic data generator
- Sample sizes, folds, repetitions, seeds, or resamples
- Proposed method
- Baselines
- Ablations
- Diagnostics
- Metrics
- Failure accounting

## Required Artifacts

```text
experiments/<TOPIC_ID>/config.yaml
experiments/<TOPIC_ID>/src/
experiments/<TOPIC_ID>/results/metrics.json
experiments/<TOPIC_ID>/results/run_manifest.json
experiments/<TOPIC_ID>/results/comparison_summary.md
experiments/<TOPIC_ID>/results/claim_verdicts.json
experiments/<TOPIC_ID>/report/paper.md
experiments/<TOPIC_ID>/README.md
```

## Evidence Schema

Use a row-oriented metric format:

```json
{
  "topic_id": "TXX",
  "metric_rows": [
    {
      "claim_id": "C1",
      "method": "proposed_method",
      "baseline": "standard_method",
      "condition": "stress_condition",
      "metric": "risk",
      "value": 0.12,
      "status": "ok"
    }
  ]
}
```

Claim verdicts should connect theory and experiments:

```json
[
  {
    "claim_id": "C1",
    "verdict": "supported",
    "theory_support": "Proposition 1 under A1-A3",
    "experimental_support": "Proposed method has lower risk in conditions X-Y",
    "comparison": "Outperforms baseline B on metric M",
    "limitations": "Finite sample only; assumption A2 not tested"
  }
]
```

## Evidence Rules

- A metric must map to a formulated claim.
- A comparison must use the same data conditions across methods.
- Failed runs must be counted.
- Runtime reductions must be recorded.
- Results must be interpreted against theoretical predictions.
