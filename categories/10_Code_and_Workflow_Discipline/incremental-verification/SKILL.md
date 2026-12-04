---
name: incremental-verification
description: 'MANDATORY / PROACTIVELY use when wrapping up multi-step edits to papers, scripts, or pipelines: check only invalidated dependencies and confirm deliverables are current. Triggers: verify incrementally, 增量验证, 验证修改, 结果核验.'
description_zh: 增量验证 验证修改 确认结果 检查修改 结果核验
license: CC-BY-NC-SA-4.0
---
# Incremental Verification

When a stretch of work is finished, the goal is that **every existing result is current** — not that the whole pipeline was executed again.

**Default: verify incrementally.** Full end-to-end re-execution happens only when the user explicitly asks for it.

The reasoning behind that default — the cost asymmetry, the two failure modes, and what counts as a dependency — is stated once in [verification-scope](../verification-scope/SKILL.md). This skill is the **post-change procedure**: you have already changed something, and you need to know what that invalidated.

## The Core Rule

At the end of a task, answer one question:

> Which existing results are still valid, and which ones did my changes invalidate?

Then bring **only the invalidated parts** up to date, and confirm that the **primary deliverable** reflects the latest state.

Never treat "I have not run the whole thing recently" as a reason to run the whole thing.

## The Incremental Procedure

### Step 1 — Establish the current state cheaply

Find the most recent successful run of each stage and its inputs. Use timestamps and version-control state rather than re-executing. The full set of cheap signals, in cost order, is in [references/dependency-taxonomy.md](../verification-scope/references/dependency-taxonomy.md); the two that carry most cases:

```bash
# Which outputs are older than the inputs/code that produce them?
for f in outputs/*; do
  for dep in src/*.py config.yaml data/input.csv; do
    [ "$dep" -nt "$f" ] && echo "STALE: $f  <- $dep"
  done
done
```

```bash
git status --porcelain          # uncommitted edits since the last run
git log --oneline -n 20         # what changed recently
git diff --stat <last_run_commit>..HEAD
```

Also check the artifact side: modification times of the outputs, cached intermediates, saved figures and tables, and log files that record the last run. **If a run-log records a content hash or the input versions, use that as the authority instead of mtime.**

### Step 2 — Identify the minimal invalidated set

Trace from the changes to the outputs they feed. Only stages **downstream of a change** — directly or transitively — need re-running.

* Changed a preprocessing constant → re-run preprocessing and everything after it; leave upstream data acquisition alone.
* Changed a plotting style → re-run only the figures; the fitted model is untouched.
* Changed one module used by one branch of the pipeline → re-run that branch, not its siblings.
* Changed nothing that any result depends on → **nothing needs re-running**; go to Step 3 and confirm.

Be careful with the two easy mistakes: assuming a change is local when it actually feeds everything downstream, and assuming a change is global when it only touches one artifact.

### Step 3 — Re-run only that set, then confirm the primary deliverable

Re-run the invalidated stages, and only those. Then verify that the **main output** — the thing the task was actually for: the final report, the paper's numbers, the deployed model, the primary figure or table — reflects the latest state. This is the confirmation step. A full extra pass over the pipeline is not required to perform it.

Confirm at the level of the deliverable's *content*: the numbers, tables, or figures in it match the current code and data. Reading the produced artifact is usually enough; re-deriving it from scratch is not.

### Step 4 — Report the verified state, not the process

State which results are current and — if any were stale — which ones you re-ran and why. Keep it brief. Do not narrate a full pipeline execution when only one stage was re-run.

## What "Up to Date" Means

A result is up to date when it is the output of the **current** code and the **current** inputs — not when it was produced most recently in wall-clock time. A three-day-old figure that the present code would reproduce identically is correct. A figure regenerated one minute ago from a now-superseded config is stale.

So the test is causal, not temporal: does the artifact correspond to the current code and inputs?

## Precedence

The other skills in this category set *what* to trust and *when* to act. This one alone decides **how much to re-execute**, and it is the tiebreaker: when another skill's guidance would widen the re-run beyond the invalidated set, this skill governs the scope.

- [pre-run-consistency-check](../pre-run-consistency-check/SKILL.md) — apply it **before** re-running any stage. It decides whether that stage's contents still match its dependencies; this skill decides *which* stages are in scope.
- [safe-destructive-changes](../safe-destructive-changes/SKILL.md) — during a bulk or hard-to-reverse change. A structural change **invalidates** verification; that is the reason to re-run the invalidated subset, not a reason to re-run everything. Use the Step 2 trace to scope each stage boundary.
- [project-organization](../project-organization/SKILL.md) — after files or directories move. The tree changed, so checks that read paths and imports expired; results nothing touched did not.
- [content-consolidation](../content-consolidation/SKILL.md) — after merging documents or modules. Behaviour must survive a merge, so re-run the coverage that exercises what was folded together, and compare counts against the baseline.
- [task-closeout](../task-closeout/SKILL.md) — at handoff. Closeout confirms the deliverable reflects the current state; it does not require a fresh end-to-end execution.

## Anti-Patterns

* **Re-running the full pipeline at wrap-up to "be safe."** The default is incremental. Full runs are opt-in.
* **Running the slow stages for confirmation.** If a stage is expensive and nothing it depends on changed, running it again proves nothing.
* **Confusing "recently produced" with "up to date."** An artifact is current relative to code and inputs, not to its own timestamp.
* **Re-running everything because one thing changed.** Trace the dependency and re-run the transitively affected subset.
* **Skipping the deliverable check.** Incremental does not mean skipping confirmation — it means confirming the right thing, at the level of the main output.
* **Silently deciding a stale artifact is fine.** If you find a genuinely stale result, either refresh it (cheaply) or say plainly that it is stale and why you did not refresh it.
* **Asking the user whether to do a full run when nothing is stale.** If nothing changed, there is nothing to ask about; just confirm the deliverable and finish.

## Why This Matters

Re-running an unchanged pipeline is pure cost: it spends time, compute, and — on long jobs — the user's session, and it returns the same bytes it returned last time. The information the user actually wants at wrap-up is "is everything current?" That question is answered by reasoning about what changed, not by re-execution.
