---
name: statistical-method-design
description: 'Design novel statistical estimators, loss functions, optimization algorithms, and test statistics with diagnostics and baselines addressing a formal problem. Triggers: estimator design, 统计方法设计, 估计量构建, 优化算法设计.'
description_zh: 面向新场景的统计推断方法设计：推导目标估计量、渐近方差及在违背常规分布假设下的修正方法。 适用场景与触发词：统计方法设计, 估计量推导, 渐近性质分析, 非标准统计推断, 理论推导。
metadata:
  category: domain
  trigger-keywords: method proposal,estimator,algorithm,baseline,ablation,diagnostic,statistical method
  applicable-stages: 3,4,5,6,7,8
  priority: '1'
license: CC-BY-NC-SA-4.0
---
# Statistical Method Design

## Overview

Use this skill after formal problem formulation. The method should be a response
to the formal target and assumptions, not a generic collection of techniques.

## Required Method Proposal

For each method:

- Name
- Problem it solves
- Formula or algorithm
- Inputs and outputs
- Tuning parameters
- Required assumptions
- Diagnostics
- Expected failure modes
- Computational cost
- Relation to baselines

## Baselines and Ablations

Always define meaningful baselines:

- Classical or standard method
- Naive or unadjusted method
- Oracle or idealized reference when available
- Robust variant
- Ablation removing the key design feature

## Method-to-Claim Map

Every method must connect to at least one claim:

```yaml
method_to_claim_map:
  proposed_method:
    claims: [C1, C2]
    expected_evidence: "lower risk under stress condition"
    theory_target: "consistency under assumptions A1-A3"
```

