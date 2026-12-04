---
name: pre-run-consistency-check
description: 'MANDATORY / PROACTIVELY use before running scripts, simulations, builds, or LaTeX compilation to catch stale configs, mismatched paths, or syntax errors cheaply. Triggers: before running, pre-run check, 运行前检查, 编译前检查.'
description_zh: 运行前检查 执行前校验 检查依赖一致性 编译前检查
allowed-tools: Read Grep Glob Bash
license: CC-BY-NC-SA-4.0
---
# Pre-Run Consistency Check

Before running a program, decide cheaply whether anything it depends on has changed in a way that could invalidate the program's own contents. Only when such a change is plausible, inspect the program and reconcile it.

This is a **cheap gate**, not a ritual. Most runs should pass the gate in seconds with no program inspection at all.

## The Core Rule

Do not check every run. Check only when there is evidence of a meaningful change to the program's dependencies.

A "dependency" here is anything the program relies on implicitly. The full taxonomy — settings, memory, data and schema, libraries and environment, and the program's neighbours — is stated once in [references/dependency-taxonomy.md](../verification-scope/references/dependency-taxonomy.md); the change does **not** have to be in the program itself. It is enough that a relevant *setting elsewhere* changed.

The point is to catch programs written against an older world. What counts as a dependency, why this gate is cheap by design, and the cost asymmetry that makes it worth having at all: [verification-scope](../verification-scope/SKILL.md).

## The Two-Stage Procedure

### Stage 1 — Minimal-effort change detection (always, and cheaply)

Goal: answer "has anything relevant plausibly changed since this program was last known-good?" for as little cost as possible. Do not read the program in this stage.

Cheapest signals, in order — stop as soon as you have an answer:

1. **Freshness by timestamp.** Compare the program's mtime against the mtime of its likely dependencies. This is the single highest-value check and usually settles the question in one command.

   ```bash
   # Is the program older than anything it might depend on?
   prog=./script.py
   for dep in CLAUDE.md AGENTS.md .claude/settings.json .env config.yaml pyproject.toml requirements.txt package.json Makefile; do
     [ -e "$dep" ] && [ "$dep" -nt "$prog" ] && echo "NEWER: $dep"
   done
   ```

   If no relevant dependency is newer than the program, the gate passes — run it. Stop here.

2. **Version-control state.** A single check reveals edits since the program was last touched:

   ```bash
   git status --porcelain          # anything uncommitted at all?
   git log --oneline -n 20         # recent commits
   git diff --name-only $(git log -1 --format=%H -- "$prog")..HEAD -- . ':!'"$prog"
   ```

   Look specifically for changes in config, memory, or convention files — not for changes to the program itself.

3. **Session/side-channel hints.** A change may already have been announced in this session: a settings edit, a memory update, a skill install, a dependency install, a "note that X changed" message. If so, that is your signal — no file scanning needed.

4. **Known staleness markers.** A lockfile, a `.stale` marker, a build artifact older than its sources, a checksum sidecar the project maintains.

Judge the result:

* **Nothing relevant changed** → run the program. Do not open it. This is the expected, common path.
* **Something relevant changed** → go to Stage 2.
* **Cannot tell cheaply** → treat as "something changed" only if the program is consequential (long-running, costly, destructive, or produces results others rely on); otherwise run it and move on. Do not turn a cheap gate into an expensive investigation.

### Stage 2 — Inspect the program's own contents

Only now read the program. Confirm its contents actually correspond to and comply with the current state of what changed.

* Read the program (or the relevant portion) and check the specific things the detected change could affect — do not re-review the whole program for unrelated issues.
* Verify it is consistent with the **new** settings, memory, conventions, data shape, or environment.
* Typical mismatches to look for:
  * Uses a path, key, column, endpoint, or config value that was renamed or moved.
  * Assumes a default, permission, model, endpoint, or flag that the settings changed.
  * Violates a convention or constraint introduced in updated memory/rules (e.g. a newly required library, a formatting rule, a prohibited operation).
  * Relies on a dependency version, API signature, or interpreter feature that changed.
  * Hardcodes a worker count, core count, timeout, or resource limit that no longer matches the machine or the settings.
  * References a skill, module, or file that was added, removed, or relocated.
* If the program is consistent → run it.
* If it is stale → **fix the program first**, then run it. Make the smallest change that restores consistency, and say what you changed and why.
* If the mismatch is ambiguous or the fix would be large or destructive → surface it to the user before running rather than guessing.

## Output Discipline

Keep this quiet. This skill exists to prevent silent staleness bugs, not to add ceremony.

* On the common path (gate passes) do not narrate. Just run the program.
* When the gate trips, report in one or two sentences: what changed, what in the program was inconsistent, and what you did (or what you need the user to decide).
* Never block a run on a mere suspicion you could cheaply resolve; resolve it or ask.

## Anti-Patterns

* **Checking every run.** The whole point is to check rarely. If you find yourself reading the program before every execution, the gate is broken.
* **Expensive detection.** Reading many files, running a full test suite, or scanning the whole repo to decide whether to check defeats the purpose. Use timestamps and `git` first.
* **Whole-program review in Stage 2.** Inspect only what the detected change touches.
* **Treating "the program file itself changed" as the trigger.** The trigger is a change to its *dependencies*. A modified program is not stale — it is new.
* **Silent auto-rewrites.** If a fix is non-trivial, tell the user; do not quietly rewrite their program and run it.
* **Skipping the gate for "obviously fine" programs.** Consequential programs (long, costly, destructive) deserve the gate even when they look fine, because the cost of a stale run is asymmetric.

## Why This Matters

A program written under old settings, old data, or old conventions can run "successfully" while being wrong — wrong path, wrong config, wrong assumption, silently diverging results. The gate catches that class of bug at negligible cost, while avoiding the tax of re-verifying code that is simply fine.