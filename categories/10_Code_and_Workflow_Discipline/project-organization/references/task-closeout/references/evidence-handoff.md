# Evidence and handoff

Operational detail for [../sections/evidence-integrity.md](../sections/evidence-integrity.md). Read alongside [../sections/lean-tree.md](../sections/lean-tree.md).

Whether a reported check is *trustworthy* is a separate question with its own skill: [verification-trust](../../../../verification-discipline/references/verification-trust/guide.md). This file covers the handoff's **format**.

## The handoff template

A closeout response answers four questions. Keep it short; the detail belongs in the project's own files, not in chat.

**1. What changed** — the deliverables and edits, at the level of "what a reader would now find differently".

**2. Where to find it** — real paths, linked. Not a description of where it conceptually lives.

**3. What was verified** — for each check: the command, the exit code, and the observed result, including counts.

> `<test command>` → exit 0, <N> passed (baseline <N>).
> `<check command>` → exit 1, <k> of <n> passed; the failures are listed below.

**4. What was not verified, and what remains** — the limits, the known failures, the pre-existing defects, the remaining material limitation.

### A worked handoff

Ten lines is usually enough. The shape matters more than the length:

> **Changed.** Flattened `projects/*/code` into a single top-level `code/`; merged 22 audit modules into `audit.py`; each project now holds only `configs/` and its results.
> **Where.** `code/`, `README.md`, and the per-project `configs/` directories.
> **Verified.** `python3 -m unittest discover -s test` → exit 0, 192 passed (baseline 178 — the increase is discovery finding tests previously hidden in three separate roots). `python3 tools/verify/final_check.py` → exit 1, 9/15; the six failures are listed below.
> **Not verified.** The `--directory` operations were not exercised — their expected result directories do not exist in this checkout, so they print "not found". Behaviour against a real results directory is untested.
> **Remaining.** Six failures are pre-existing: the checker still asserts the pre-flatten layout. Not fixed here, outside this task's scope. Verification is self-run, not independent.

## What each answer must satisfy

- **"Verified" means the conditions in `verification-discipline` hold.** Do not restate a result obtained earlier; do not report counts you did not reconcile.
- **Absences are itemised, each with its reason.** Anything absent and not on the list is a real loss.
- **Changes are enumerated exhaustively, not sampled.** "Nine files differ, all by design" with a table is a verification; "the important files are unchanged" is not.
- **Counts reconcile old → new**, per destination, summing to the original total.
- **Independence is stated or explicitly disclaimed.** The agent that did the work is not a second pair of eyes.

## Cleaning up

Remove what the task created and no longer needs: scratch scripts, temporary snapshots that have served their purpose, intermediate files, speculative empty directories.

Do it **after** references are repaired, and check each removal against the bar in [../sections/lean-tree.md](../sections/lean-tree.md).

Finally: the skill does not grant permission for unrelated removal, commits, publishing, messages, or client configuration changes.
