---
name: statistical-theory-analysis
description: 'Analyze theoretical properties of statistical estimators: identifiability, bias, variance, consistency, asymptotic normality, convergence rates, minimax bounds. Triggers: asymptotic theory, consistency, 渐近正态性, 一致性推导, 极小极大.'
description_zh: 统计理论框架推导与极限性质分析：利用大数定律、中心极限定理证明估计量的一致性与渐近正态性。 适用场景与触发词：统计理论分析, 估计量一致性证明, 渐近正态性, 渐近方差推导, 统计理论推演。
metadata:
  category: domain
  trigger-keywords: theory,proof,consistency,asymptotic normality,bias,variance,coverage,error bound,identifiability,robustness
  applicable-stages: 4,5,6,7,8,9,10
  priority: '1'
license: CC-BY-NC-SA-4.0
---
# Statistical Theory Analysis

## Overview

Use this skill after method proposal and before final experimental comparison.
Theory is required as a stage even if the final output is a simulation paper.

## Theory Outputs

Depending on the topic, provide:

- Identifiability argument
- Bias or variance calculation
- Consistency statement
- Asymptotic distribution
- Coverage or calibration argument
- Risk or error bound
- Robustness analysis
- Sensitivity or impossibility result
- Counterexample showing failure outside assumptions

## Theorem Template

```markdown
## Proposition
Under assumptions A1-Ak, method M satisfies ...

## Proof Sketch
1. ...
2. ...
3. ...

## Interpretation
This predicts that ...

## Limitations
The result does not cover ...
```

## Experimental Predictions

Every theoretical claim should produce an empirical prediction when possible:

- Direction of metric change
- Condition under which the method should improve
- Stress condition under which it should fail
- Baseline it should outperform

