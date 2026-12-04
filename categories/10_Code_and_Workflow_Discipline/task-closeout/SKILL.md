---
name: task-closeout
description: 'Close out tasks that modified persistent state: sync affected docs/plans/links, re-run invalidated checks, remove task debris, report honestly what was verified. Triggers: task closeout, wrap up, 收尾, 交接, 确认改动.'
description_zh: 任务收尾：任何改动了持久状态的任务，在交付/报告完成/提交前，同步当前文档、计划与链接，重新运行被最后一次改动失效的校验（而非引用旧结果），清理本次任务的临时文件，并如实说明已验证与未验证的部分。纯问答无需文件改动。
license: CC-BY-NC-SA-4.0
---
# Task Closeout

A task that changed persistent state is complete when **both** the requested work and the affected on-disk state are coherent. Apply this as a final pass on any task that modifies files. A read-only answer needs no manufactured edits.

Three things must be true before you hand back.

**The current documents describe the state as it now is.** Fold useful work into the authoritative files that already serve each purpose; do not add a report per session.

**The claims match the artifacts.** Every conclusion links to a real output, and the checks that the last change invalidated were re-run — not cited from earlier, and not replaced by a blanket re-execution.

**The tree is navigable and free of this task's debris** — without that becoming a pretext for removing things that matter.

## The three sections

| Question | Read |
| --- | --- |
| Do the files say the right thing now? | [sections/current-truth.md](sections/current-truth.md) |
| Are the claims honest and current? | [sections/evidence-integrity.md](sections/evidence-integrity.md) |
| Is the tree lean, and did I remove safely? | [sections/lean-tree.md](sections/lean-tree.md) |

## Non-negotiables

1. **Re-run whatever the last change invalidated** — not necessarily everything. A green result from before that change is not evidence about the state you are returning, and re-running everything for reassurance is not verification either. See `incremental-verification`.
2. **If checks fail, hand back with the failure stated.** Do not report a clean state while the harness reports otherwise.
3. **Never mark a gate passed because parsing or numerical checks passed.** A file parsing, a schema validating, and the underlying claim holding are three different conclusions.
4. **State what was not verified, the pre-existing defects, and whether the verification was independent.**
5. **Do not perform a broad restructure or migration just to satisfy closeout.** This skill grants no permission for unrelated removal, commits, publishing, messages, or client configuration changes.

For the mechanics a closeout may need — baseline capture, the removal bar, sealed-artifact protection, rollback — read `safe-destructive-changes`. They are stated once there and are not repeated here.

## Reference material

| File | Contents |
| --- | --- |
| [references/evidence-handoff.md](references/evidence-handoff.md) | The handoff template, verification rules, the baseline that makes "nothing was lost" checkable, known-unfixable and pre-existing items |

## Finish

Check affected local links, execution paths, output consumers, and provenance consistency. Run checks proportionate to the work: document navigation for a move, the affected entrypoint for a code change, numerical and meaningful end-to-end comparisons for a migration. Reuse a completed check only when nothing after it could have invalidated it.

Preserve required package layouts and explicitly requested deliverables.

Before returning, confirm:

- The requested result and durable findings are saved, not only described in chat.
- Current documents, next steps, and actual artifacts agree; stale claims are removed or labeled.
- Useful historical evidence remains traceable; expendable task artifacts are cleaned up.
- Affected references and commands resolve; relevant checks passed or their limits are explicit.

The final response briefly states what changed, where to find it, what was verified, and any remaining material limitation. Do not claim complete closeout when a required update or check remains pending.
