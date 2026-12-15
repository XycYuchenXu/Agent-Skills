---
name: verification-discipline
description: 'Pre-run checks, verification scope, incremental checks, check trust. 运行前/增量验证'
license: CC-BY-NC-SA-4.0
description_zh: 工程与研究验证纪律：运行前一致性检查、依赖范围界定、增量验证与诚实报告可信度边界。
---
# Verification Discipline

End-to-end verification discipline across pre-run, scope, incremental execution, and honest reporting:

| Module / Scope | Guide |
|---|---|
| Pre-run consistency check — catch stale configs, mismatched paths, syntax errors before running | [references/pre-run-consistency-check.md](references/pre-run-consistency-check.md) — cheap preflight |
| Verification scope — trace real dependencies and skip redundant reruns | [references/verification-scope/guide.md](references/verification-scope/guide.md) — dependency taxonomy |
| Incremental verification — check only invalidated dependencies after multi-step edits | [references/incremental-verification.md](references/incremental-verification.md) — wrap-up gate |
| Verification trust — verify whether a passing check actually proves anything | [references/verification-trust/guide.md](references/verification-trust/guide.md) — honest support labels |
