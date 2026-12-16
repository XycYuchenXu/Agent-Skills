---
name: verification-discipline
description: '运行前/增量验证 Preflight checks, verification scope, check reliability · 依赖分类/如实报告'
license: CC-BY-NC-SA-4.0
---
# Verification Discipline

**适用范围** 工程与研究验证纪律：运行前一致性检查、依赖范围界定、增量验证与诚实报告可信度边界。

细分任务按需选读（下文的适用条件优先）　[依赖分类](references/verification-scope/references/dependency-taxonomy.md) · [如实报告](references/verification-trust/references/honest-reporting.md)

正文未列出具体入口时，按任务检索 [参考目录](REFERENCE_INDEX.md)，只读相关文件，遵守下文的必读条件与限制。

End-to-end verification discipline across pre-run, scope, incremental execution, and honest reporting:

| Module / Scope | Guide |
|---|---|
| Pre-run consistency check — catch stale configs, mismatched paths, syntax errors before running | [references/pre-run-consistency-check.md](references/pre-run-consistency-check.md) — cheap preflight |
| Verification scope — trace real dependencies and skip redundant reruns | [references/verification-scope/guide.md](references/verification-scope/guide.md) — dependency taxonomy |
| Incremental verification — check only invalidated dependencies after multi-step edits | [references/incremental-verification.md](references/incremental-verification.md) — wrap-up gate |
| Verification trust — verify whether a passing check actually proves anything | [references/verification-trust/guide.md](references/verification-trust/guide.md) — honest support labels |
