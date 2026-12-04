---
name: verification-trust
description: 'Decide if a passing check actually proves anything before claiming success or editing failing checks: independent verification, count drift, honest support labels. Triggers: is this verified, flaky check, 验证可信度, 如实报告.'
description_zh: 判断"检查通过"是否真的说明问题：报告已验证之前、修改刚刚失败的检查之前、怀疑校验器本身有误时、或需要如实说明已证实与未证实内容时使用。涵盖"运行检查"与"引用检查"之别、为何做事的智能体不构成第二双眼睛、如何区分校验器缺陷与真实回归、为何数量变化本身就是发现，以及无法支撑的结论该如何标注。不涉及验证范围（见 verification-scope）。
license: CC-BY-NC-SA-4.0
---
# Verification Trust

A check is a claim about the world produced by a piece of code. Both halves can be wrong.

This skill governs the **third verification axis**: not *how much* to verify (that is [verification-scope](../verification-scope/SKILL.md)), not *which* parts a change invalidated (that is [incremental-verification](../incremental-verification/SKILL.md)), but **whether a green result is worth anything** — and how to report the answer honestly when it is not.

It is short, and every item is a way a project has certified something broken as clean.

## Run the check; do not cite the check

A document asserting that a harness passes is **not evidence** that it passes. Documents drift out of date, harnesses get re-pointed at new expectations, and a report written before the last change describes a state that no longer exists.

Before reporting any check as passing, confirm all five:

- You ran it **after** the last change to what it covers.
- It **executed** — it imported its subject rather than erroring out early. *A check that could not import its subject did not pass; it did not run.*
- Its **exit code** is the one you think it is. A check that fails inside a pipeline may **swallow its own exit code** — the pipeline's status is not the check's status. Read the output, not the pipeline's status.
- Its **counts** are plausible against the baseline, or the difference is explained. Verify the count of things checked is nonzero and sane.
- It is checking the **current** definition of done. If the checker's expectations were edited, any earlier passing report describes a different target.

## You are not a second pair of eyes

**The agent that performed the work is not independent verification**, however well scripted the checks. Say so, so a reader can weigh the result. If the result is load-bearing, recommend an independent re-run rather than implying you supplied one.

This is not false modesty. The same reasoning that produced a mistake also produces the check that fails to catch it.

## Do not fix the checker to make it pass

Verification harnesses are code, and they have bugs. The temptation when a check fails is to adjust the check. Sometimes that is correct — but you must be able to tell the two cases apart, because one of them is how a broken change gets certified as clean.

The rule: **every check edit must be justified by something you inspected independently of the check.** If a check reports 23 unexpected changes, open the flagged files and look. If the check is wrong about them, fix the check and say why. If it is right, the work is broken.

- A check that passes **only after being edited** is worth less than one that shows its corrections. Record the edits.
- **Extending an allowlist is a claim** that the new item is harmless. Make that claim explicitly, having read the item. An allowlist entry added to silence a failure is an unverified assumption with a green light next to it.
- **A link checker needs an explicit frozen-artifact allowlist**, and every entry needs a stated reason. Reporting "0 broken links" while allowlisting thirty files is a claim about the allowlist, not the links.

## Test the verifier

A harness whose matcher is wrong produces **confident, entirely spurious findings**. Running it against a known-good input and a known-bad input is the only way to tell a real regression from a bug in the checker.

**Inspect flagged items before acting on a count.** When a check reports many failures, open the files. Both the buggy matcher and the real regression look identical in the summary line.

## A count that moved is a finding

In **either** direction. Compare against the baseline, not against "it worked". An increase is as much a claim needing explanation as a decrease — it usually means discovery found things that were previously hidden, which is worth saying explicitly rather than accepting as an improvement.

**Pin the checker if it lives inside the artifact set it verifies** — otherwise a later pass can silently redefine "done" by editing the checker.

## Label what you have, and what you do not

Three kinds of claim that are routinely conflated:

- **A live gate** is re-evaluated against the current state and must pass.
- **A sealed snapshot record** documents a completed run and is **not expected to re-pass** — for example, a manifest that hashes the directory it writes itself into is permanently unsatisfiable.
- **An unverified state** is where a check could not be run at all.

Never report a sealed record as green. Never present a permanently unsatisfiable row as newly broken. And when something cannot be re-run, **say which part of the state is unverified** rather than inheriting an earlier green — or, worse, substituting a blanket re-run for the decision.

**Report the observed numbers.** "Checks pass" is unfalsifiable; "9 of 15, with these three failing" is useful even when it is bad news.

## A passing check proves less than it looks

- "The tests pass" verifies behaviour **the tests cover**. It does not verify the isolation boundary, the subprocess interface, or the paths nobody exercises. Say which is which.
- **A file parsing, a schema validating, and an underlying claim holding are three different conclusions.** Never mark a gate passed because parsing or numerical checks passed.
- Behaviour that the suite exercises is not the same as behaviour that matters. Name the gap rather than letting a green light imply coverage.

## Reference

| File | Contents |
| --- | --- |
| [references/honest-reporting.md](references/honest-reporting.md) | The handoff template, the baseline that makes "nothing was lost" checkable, keeping evidence honest |

## Finish

Before reporting a result: you ran it, it executed, its exit code is real, its counts are reconciled, and it checks the current definition of done. If any of those is false, say which. State pre-existing failures so they are not read as damage you caused, or as new health.
