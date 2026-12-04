---
name: safe-destructive-changes
description: 'Required before large-scale destructive or hard-to-reverse ops (bulk delete, mass rename, overwrite, migration): baseline, rollback plan, per-item safety proof. Triggers: bulk delete, rollback, 批量删除, 回滚方案, 危险操作.'
description_zh: 在执行任何规模化、破坏性或难以回退的操作之前（批量删除、移动、改名、覆盖、就地重写、依赖或语言迁移、跨多文件批改）：先取基线、先定回滚方案、每条删除都要能用一句话证明其安全。适用于一次改动触及大量路径、即将覆盖或删除内容、或"反正能回退"正在代替论证的场景。不用于决定事后重新验证的范围。
license: CC-BY-NC-SA-4.0
---
# Safe Destructive Changes

A large change is a large number of small destructive operations. This skill governs the ones that cannot be undone by remembering what you did.

Use it for any operation where the *cost of being wrong is asymmetric*: bulk deletion, mass rename or move, in-place overwrite, migration, or a batch edit across many files. A restructure is the common case, not the only one.

## When to refuse the job

Scope discipline is not only about what you touch once you start. Some changes should not be started, and saying so early is worth more than doing them carefully.

Stop and raise it rather than proceeding when:

- **The blast radius exceeds the authorization.** The task asked you to tidy one directory and the honest fix reaches the whole repository. Report the real scope; do not silently expand into it.
- **The target is under active concurrent edit.** Another worker, a running job, or a live process is writing to paths you intend to change. Concurrent destructive edits cannot be reconciled after the fact.
- **There is work you cannot preserve.** Under version control, a clean commit or branch is the undo. Without one, capture the baseline and confirm the snapshot exists before touching anything.
- **A path or interface is shared or upstream.** Something outside this project consumes it by name, location, or signature.
- **You cannot verify the result.** If no check, test, or consumer exists for what you are about to change, you cannot tell success from silent breakage — and a bulk change is not the moment to discover that.

Refusing is a legitimate outcome. State the blocker, what would unblock it, and the smallest safe change that would still help.

## Do not stop at every intermediate decision

A bulk change makes many small judgement calls, and each one is a tempting place to stop and ask. Resisting that is part of the job: a change that pauses for permission at every merge decision never converges, and the user is asked to adjudicate things they delegated.

So once the scope is authorized and the plan is set, **carry the work through to a checkable end state**, deciding the routine calls yourself. Stop only for the conditions in the section above — a blast radius that moved, work you cannot preserve, a shared interface, or a result you cannot verify.

Two things that are *not* reasons to stop:

- **A decision you could resolve by reading.** Look at the content and decide. That is the work, not a blocker.
- **A checkpoint you invented.** Staged execution is a technique for your own safety, not a schedule for the user's attention. Between stages: verify and continue.

What to do instead of stopping: **decide, then disclose**. Make the call, record it with its reason, and report the set of decisions at the end. That gives the user the same visibility, in one place, without serializing the work behind them.

## Baseline first — without exception

Before the first byte changes, capture a baseline recording, for every path you might touch: its path and its content digest. Record the current pass/fail state **and count** of every check you intend to re-run.

This is not ceremony. It is the only thing that lets you answer the two questions that matter afterwards:

- **Did anything disappear that I did not intend to remove?**
- **Did anything change that I did not intend to change?**

Without a baseline you cannot answer either, and a "looks right" inspection cannot substitute — the whole point of a change this size is that no human can hold the before-state in mind.

Deleting the baseline at the end is fine. Deleting it *during* is the mistake.

There is a third component most people skip and it is the one that saves them: the **known-bad list**. Record what was *already* failing, stale, or unsatisfiable. Without it you cannot tell your damage from history, and you will either hide a real regression or chase a phantom. Full mechanism: [references/execution-safety.md](references/execution-safety.md).

## The one-sentence rule for removals

A thing is ready to remove when you can state, in one sentence, **why it is safe**. That sentence has a shape:

> "This `X` is a byte-exact duplicate of `Y`; both hash to `H`; `diff` is clean."

> "This `X` is a receipt for an archive that does not exist on disk; the manifest it certifies is independently present at `P`, so no provenance is lost."

> "This `X`'s content is in `Y` §3, including the four measured values `…`."

If you cannot complete the sentence, you are not ready. "Probably superseded", "looks redundant", and "no one references it by name" are not the sentence.

The bar rises with the cost of being wrong. The table below lists the **exemptions** — for these, the sentence is the table cell itself.

| Artifact | Bar |
| --- | --- |
| Build / cache / dependency output | Existence of a regeneration command. |
| Scratch and intermediate files you created this task | None — remove them. |
| A safety snapshot **you took for this task** | Remove only once the change is verified **and** the snapshot is no longer your only rollback. |
| Duplicate copies | Proof of byte-exactness against the retained copy. |
| Content merged elsewhere | Content-preservation evidence per [content-consolidation](../content-consolidation/SKILL.md). |
| Evidence, results, figures, provenance records | A specific reason per study/artifact group, with affected paths identified. Whole obsolete study outputs may be retired within authorized scope; protect publication evidence and active dependencies. |
| Valid results, favorable or unfavorable | Publication evidence and active dependencies stay. Nonpublication results may be deleted after current-use review, even when independent or once informative; use the same criteria for success and failure. |
| Anything a check, manifest, or test names | Reproduce the check after changing it, or do not change it. |

Provenance constraints and a hard stop:

- **A seal, manifest, or digest row is a dependency to resolve.** Within authorized cleanup scope, retain the original seal and add an explicit retirement record: old path/hash, specific reason, and retained replacement/hash where applicable. Verify all consumers and affected integrity checks against this record. For exact duplicates require matching bytes. For superseded checks verify replacement coverage; for nonpublication research retirement establish that manuscript/supplement reproduction and active work do not depend on it. A retained review note may explain disposal but does not replace reproducible research data. Do not claim these cases are equivalent or silently rewrite history. If provenance requirements cannot support retirement, keep the artifact.
- **Do not remove another active worker's files.**

## Applying the rule to research results

First map results to claims, figures or tables actually selected for the manuscript or supplements, then identify explicit active debugging/decision dependencies. Protect their reproducibility bundles. Historical notes and broad promises to retain all failures do not place every exploratory study in that protected scope.

Nonpublication studies can be deleted whether they succeeded or failed, when their current purpose has ended. Keep a short lesson only if it still helps the maintained notes. A once-useful independent failure does not require permanent raw-data preservation. Conversely, absence from a finished paper alone is not enough when the data still support active work, a publication commitment, or an external retention obligation.

One or two recent exploratory batches may serve as a temporary working buffer. Reassessment after two substantive updates is an optional cadence, not a fixed command to delete after two rounds or to wait before removing obvious waste. State the purpose and review trigger; do not introduce round folders to enforce it. Retain the latest useful audit output; superseded green receipts, logs and unused figures can be retired.

Verify retained publication/current-use data against the baseline, repair links/readers/exporters, and confirm intended absences. Separate a retirement review from fresh scientific verification: a summary cannot support future paper claims without regenerated and validated full evidence. Do not solve cleanup by moving every old batch into another archive. Group reasons concisely and keep only necessary provenance; the retirement ledger must not become a duplicate repository.

## Additive first, destructive second

Do destructive work in a separate step from constructive work, and land the constructive step first. Create the new thing *in addition to* the old, verify the new one works, and only then remove the old.

This gives you two things a single in-place rewrite cannot: a working state to compare against, and a cheap rollback — discard the new, keep the old.

Do not do it the other way, and do not interleave. An in-place rewrite that is half-applied is the worst state to debug, because you no longer know which of the two structures any given fact came from.

## Resolve everything before moving

Before the first `mv`, resolve every reference that depends on location. The first form is the one everyone misses.

- **Literal names in code.** A string literal equal to a directory or file name is a hidden rename dependency. Grep the tree for the exact name of everything you intend to rename, **as a string**, not just its importers.
- **Positional depth.** `Path(__file__).resolve().parents[N]`, `../../..`, and any relative root derivation are constraints on *depth*. Moving a file one level changes what they resolve to, silently. Replace with named lookup that **fails loudly**.
- **Coupled locations.** Two paths that must remain siblings because a relative reference between them resolves through the shared parent. Move them as one uninterrupted sequence, and record the pairing first.

Details and commands: [references/execution-safety.md](references/execution-safety.md).

## Work at a granularity you can verify

Land the change in stages that each end in a checkable state, and run the **invalidated** checks at every stage boundary rather than all of them at the end. A failure found after three further stages is three stages' worth of debugging; the same failure found immediately is one.

"Invalidated" is the operative word. Each stage invalidates some checks — usually the path-sensitive, import, and boundary tests that touch what changed — and leaves self-contained results untouched. Re-run the first; confirm the second is still current. Do not re-execute everything at every boundary for reassurance, and do not skip the boundary because the full suite is expensive. Scope comes from `incremental-verification`.

When a check fails, **stop and repair before continuing**. Do not accumulate a queue of known breakage — the failures interact, and the later ones are usually caused by the earlier ones.

## Verification here is subject to the trust rules

This skill tells you what to re-run at each stage boundary. Whether a green result is *worth anything* is a separate question with its own skill: [verification-trust](../verification-trust/SKILL.md).

Two consequences you will hit during a bulk change in particular:

- **A check that fails may be the checker's fault, or the tree's.** Do not edit it to make it pass without inspecting the flagged items independently first.
- **Your own checks are not independent verification.** Say so when reporting.

## Look before you overwrite

Before writing to a path, confirm what is already there. `pre-merge/` and `pre-unify/` snapshots are cheap; discovering after the fact that your merge target was itself an original is not.

Never overwrite an artifact in place when the pre-change version is the evidence. Move it aside first, or capture its digest and content before the write.

## Rollback

Decide the rollback procedure **before** starting, and make sure it is real:

- Keep a snapshot of the pre-change state, or keep the originals present until the final step. Both give you a genuine undo.
- Know which operations are reversible. A whole-directory move is trivially reversible; an in-place content rewrite is not, unless you kept the original.
- **If the tree is not under version control, say so.** Most of the safety net that "we can always revert" assumes is absent. Without version control your only undo is the snapshot you took, and that is worth stating plainly.
- Record what you did **not** back up.

## Reference material

| File | Contents |
| --- | --- |
| [references/execution-safety.md](references/execution-safety.md) | Baseline mechanism, path resolution before moving, removal mechanics, staged execution, rollback, verification hygiene, reporting limits |

## Finish

Report: what changed, what was verified and by which command with observed counts, what was **not** verified, what was already broken before you started, and whether the verification was independent. For intentionally retired sealed paths, identify the retirement record and retained evidence, and state that original seals were preserved. If provenance requirements prevented a removal, say what remained and why.

For deciding *how much* to re-verify after each stage, use `incremental-verification`. For the layout a project should aim at, and the standing decisions that keep a tree from needing this kind of change, see `project-organization`.
