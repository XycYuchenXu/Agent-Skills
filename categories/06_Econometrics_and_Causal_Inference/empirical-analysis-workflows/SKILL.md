---
name: empirical-analysis-workflows
description: '实证分析/多模型回归表 R/Python econometrics, causal ML workflows · 双重机器学习/DML/流行病学/稳健性检验/描述统计/Table 1/CATE/TMLE/IPW/MICE/多重插补/异质性分析'
license: CC-BY-NC-SA-4.0
---
# Empirical Analysis Workflows (R & Python)

**适用范围** R 与 Python 端到端实证计量与因果机器学习分析全流程（数据清洗、描述统计、多模型回归表、稳健性检验）。

细分任务按需选读（下文的适用条件优先）　[描述统计/Table 1 (Python)](references/python/references/03-descriptive-stats.md) · [IPW (Python)](references/python/references/05-modeling.md) · [稳健性检验 (Python)](references/python/references/06-robustness.md) · [流行病学/TMLE (Python)](references/python/references/mode-a-epidemiology.md) · [双重机器学习/DML/CATE (Python)](references/python/references/mode-b-ml-causal.md) · [描述统计/Table 1 (R)](references/r/references/03-descriptive-stats.md) · [IPW (R)](references/r/references/05-modeling.md) · [稳健性检验 (R)](references/r/references/06-robustness.md) · [流行病学/TMLE (R)](references/r/references/mode-a-epidemiology.md) · [双重机器学习/DML/CATE (R)](references/r/references/mode-b-ml-causal.md) · [MICE/多重插补 (Python)](references/python/references/01-data-cleaning.md) · [MICE/多重插补 (R)](references/r/references/01-data-cleaning.md) · [异质性分析 (Python)](references/python/references/07-further-analysis.md) · [异质性分析 (R)](references/r/references/07-further-analysis.md)

正文未列出具体入口时，按任务检索 [参考目录](REFERENCE_INDEX.md)，只读相关文件，遵守下文的必读条件与限制。

End-to-end empirical econometrics and causal ML workflows. Choose the language stack requested by the user:

| Module / Scope | Guide |
|---|---|
| R stack (`fixest`, `tidyverse`, `did`, `rdrobust`, `grf`, `DoubleML`, `modelsummary`) | [references/r/guide.md](references/r/guide.md) — cleaning, Table 1, multi-column LaTeX/Word tables, robustness, `iplot` |
| Python stack (`pyfixest`, `linearmodels`, `statsmodels`, `doubleml`, `econml`) | [references/python/guide.md](references/python/guide.md) — cleaning, Table 1, M1-M6 tables, robustness, DML/causal forest |
