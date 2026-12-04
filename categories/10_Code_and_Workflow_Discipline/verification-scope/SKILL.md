---
name: verification-scope
description: 'Decide what and how much to verify before executing or after edits: trace real dependencies, spot cheap staleness signals, skip redundant reruns. Triggers: scope of verification, 验证范围, 增量验证, 重跑范围.'
description_zh: 决定验证范围与时机：某次检查是否值得运行、一次改动后哪些结果仍然有效。涵盖依赖的构成、一句话暴露陈旧状态的廉价信号、使昂贵运行成为"需显式请求"的成本不对称，以及"廉价闸门"与"昂贵调查"的边界。不是通用测试或 QA 技能。
license: CC-BY-NC-SA-4.0
---
# Verification Scope

Every verification decision is one of two questions, asked at opposite ends of a change:

- **Before running** — has anything this thing depends on changed, such that its own contents might no longer match its world?
- **After changing** — which existing results did my change invalidate, and which are still current?

Both reduce to the same discipline: **reason about what changed, rather than re-executing to find out.** This skill owns that reasoning. Its two satellites apply it.

## Route

| Situation | Read |
| --- | --- |
| About to run a program, build, pipeline, or compile | [pre-run-consistency-check](../pre-run-consistency-check/SKILL.md) |
| Just changed something; deciding what to re-run | [incremental-verification](../incremental-verification/SKILL.md) |
| What counts as a dependency, or the cheap staleness signals | [references/dependency-taxonomy.md](references/dependency-taxonomy.md) |

## The cost asymmetry

Verification is not free, and its cost is not linear in its value. This single fact drives everything else.

**Unchanged inputs plus unchanged code cannot produce a different result.** Re-executing them is cost with no information gain — it returns the same bytes it returned last time, and on long jobs it can consume the session. What the user actually wants to know is *"is everything current?"*, and that question is answered by reasoning about what changed, not by re-execution.

So the default runs the other way from intuition:

- **The cheap path is the default.** No relevant dependency changed → run the thing, or declare the result current, and move on. No inspection, no narration.
- **The expensive path is opt-in.** A full end-to-end re-execution happens when the user explicitly asks for it — "run the whole pipeline", "end-to-end", "from scratch", "rebuild everything", "do a clean run" — or when the whole chain is genuinely untested as a whole and validating the chain *is* the task (first run after assembly, after an environment rebuild that changed every stage's preconditions).
- **Never treat "I have not run the whole thing recently" as a reason to run the whole thing.**

## The two failure modes

Both directions are wrong, and they are reached by opposite reflexes. Name them, because each looks locally reasonable.

**Under-verifying: citing a stale green.** A green result is valid *for the world it ran against*. Any subsequent change to layout, paths, code, config, data, or dependencies invalidates it. A result obtained three steps ago is not evidence about what you are handing back. This is the failure that ships a broken refactor certified as clean.

**Over-verifying: the blanket re-run.** Re-executing everything because "it might all have been affected" spends real time and compute to re-learn information you already had — and it *buries which check caught what*, so a later failure is harder to attribute than if you had run the narrow set. "I ran everything and it was green" is a weaker claim than it sounds.

The correct response to a change is neither: **determine what it invalidated, and re-run that subset.**

## The scope procedure in one place

Both satellites reduce to this. Details and commands differ; the shape does not.

1. **Answer cheaply whether anything relevant changed.** Timestamps against likely dependencies, then version-control state, then session hints, then known staleness markers. Stop as soon as you have an answer. → [references/dependency-taxonomy.md](references/dependency-taxonomy.md)
2. **Trace from the change to what it feeds.** Only what sits **downstream of a change** — directly or transitively — needs re-running. Changed a constant → that stage and everything after it; leave upstream alone. Changed a style → the figures only; the fitted model is untouched. Changed nothing anything depends on → **nothing needs re-running.**
3. **Act on the narrow set, and confirm the deliverable.** Re-run the invalidated part, then verify the *primary output* — the thing the task was actually for — reflects the current state, at the level of its **content**. Reading the produced artifact is usually enough; re-deriving it from scratch is not.
4. **Report the state, not the process.** Say which results are current and which you re-ran and why, briefly. Do not narrate a full execution when you re-ran one stage.

## Two mistakes in the trace, and one in the judgement

- Assuming a change is **local** when it actually feeds everything downstream.
- Assuming a change is **global** when it only touches one artifact.
- Confusing **"recently produced"** with **"up to date"** — currency is relative to code and inputs, not to a clock.

## A gate is not an investigation

The pre-run check exists to prevent silent staleness bugs, not to add ceremony. Two rules keep it cheap:

- **Do not check every run.** If you are reading the program before every execution, the gate is broken.
- **Never turn a cheap gate into an expensive investigation.** If you cannot tell cheaply, treat it as changed only when the thing is *consequential* — long-running, costly, destructive, or produces results others rely on. Otherwise run it and move on.

Symmetric rule for the post-change side: when a genuinely stale result turns up, either refresh it (cheaply) or say plainly that it is stale and why you did not. Never silently decide it is fine.

## Cost is a reason to scope, not a reason to skip

The counterweight to everything above. "Incremental" is a conclusion about scope, reached from a dependency trace — **not** a licence to skip verification.

- If the invalidated set genuinely *is* everything — a rename every module touches, an environment rebuild, a change to the primary deliverable's own inputs — then run it all, and say that is why.
- Expensive checks still run when they are in the invalidated set. The rule is "do not run what nothing changed", not "do not run expensive things".
- When a check cannot be re-run, say which part of the state is unverified rather than inheriting an earlier green.

## The boundary with testing

This skill decides **how much** verification to do and **when**. It is not a testing or QA discipline: it does not tell you what to assert, how to design a test, or how to judge a scientific gate. It tells you which existing checks the current change touched.

For the mechanics of capturing a baseline and proving a removal safe, see `safe-destructive-changes`. For how to report the result at handoff, see `task-closeout`.
