# Execution safety

Baseline, path resolution, removal mechanics, staged execution, rollback, and verification hygiene. Read alongside [../SKILL.md](../SKILL.md).

## The baseline

Capture, before the first mutation:

1. **Inventory** — every path in scope with its content digest. Store as data, not prose.
2. **Behaviour baseline** — the pass/fail result *and the count* of every suite and check you intend to re-run.
3. **Known-bad list** — checks and pins that **already fail** before you start.

The third item is the one people skip, and it is the one that saves them. If you do not record that a pin was already stale, you cannot later tell your damage from history — and you will either hide a real regression or spend a day chasing one that predates you.

Re-capture the baseline whenever the scope changes materially. A baseline describes one end state; if you change the plan, it describes the wrong one.

## Resolve everything before moving

Before the first `mv`, resolve every path that depends on location. Three forms, and the first is the one everyone misses:

**Literal directory names in code.** A string literal equal to a directory name is a hidden rename dependency. If code builds a sibling path from `parent / "stage_06_recovery"`, renaming that directory breaks it, and no import check will tell you — the import still resolves, and the failure surfaces only when that code path runs.

→ **Grep the tree for the exact name of every directory you intend to rename**, as a string, before renaming it. Also grep for its *content*, because the name may be composed at runtime.

**Positional depth.** `Path(__file__).resolve().parents[N]`, `../../..`, and any `__file__`-relative root derivation are constraints on **depth**, not on a path. Moving a file one level changes what it resolves to, silently.

→ Enumerate every such expression. After flattening, replace positional derivation with **named lookup that fails loudly** — a resolver that raises on an unknown name, rather than one that silently returns the wrong directory.

**Coupled locations.** Two directories that must remain siblings or share a parent, because a relative reference between them resolves through it.

→ Move coupled locations as **one uninterrupted sequence**, and record the pairing before you start.

## Enumerate depth-first, not by directory

When the scope is "everything under this tree", listing the tree's *directories* and deciding about each one is the wrong pass. It decides at the wrong granularity, and it hides the duplicates that live across two different subdirectories.

**Enumerate every file, depth-first, as one flat list**, then decide. Several things become visible that a directory-level pass cannot show:

- Two files in different subtrees that are near-copies of each other.
- A file deep inside one branch that duplicates a file at the top level.
- Whole subtrees with no remaining reason to exist, once their contents have been accounted for individually.

The order matters: account for the **files** first, then let the directory structure fall out of where the content ended up. A directory is empty because its content moved, not because you decided it should be.

This is also what makes the empty-directory cleanup safe — a directory that is still non-empty has content nobody has decided about yet.

## Removals

Apply the table in [../SKILL.md](../SKILL.md). Three mechanics matter here.

**Prove identity immediately before removing, not earlier.** A dedupe proof has a timestamp. If anything changed between proving two trees identical and removing one of them, the proof is void — re-verify at the moment of removal, or record the precondition explicitly.

**A checksum or receipt whose target is missing is a finding, not trash.** Record it. An orphan receipt documents a provenance gap; removing it destroys the only record that the gap exists.

**Never remove a file that is a row in a seal, manifest, or digest chain** — even when its content is fully redundant. Removing it requires editing an integrity record of a completed run, which is a change to experimental provenance rather than a tidy-up. If the redundancy matters, regenerate the *target* to be self-contained instead.

If a removal would require rewriting a sealed manifest, the answer is **do not**, and the reason is worth stating in the handoff.

## Single writer, or a serialized plan

A bulk change executed by more than one worker is a concurrency problem before it is anything else.

The failure that happens in practice: **two workers are scheduled against the same tree and the second one's "before" snapshot is already too late.** A task says "capture the baseline before the merge lands", the merge starts first, and by the time the baseline capture runs, part of the tree has already moved. Nothing was mis-executed; the two tasks were simply not ordered, and a snapshot taken after the first write can no longer answer "what was here before".

Rules that follow:

- **One writer per path set at a time.** Structural edits cannot be reconciled after the fact — unlike textual merges, there is no common ancestor to re-merge against.
- **Order the work by what each task's evidence depends on**, not by convenience. A capture task must complete *before* the first mutation, and that must be a real prerequisite, not a note in a description.
- **A prerequisite expressed only in prose is not a prerequisite.** If task B's instructions say "run this before task A", and nothing enforces it, assume it will run after.
- **Re-verify rather than trust a concurrent claim.** If another writer touched paths in your scope, any earlier proof about those paths is void; re-derive it at the moment you act.

If you are one of several writers and you find the tree already moving, **stop and report** rather than racing — the section on refusing the job covers the conditions.

## Staged execution

Order the work so every stage ends in a state you can check:

1. **Inspect and record** — read, inventory, baseline. No writes.
2. **Build the new** — create the new modules, documents, and folders *alongside* the old. Nothing removed.
3. **Wire it up** — rewrite imports, paths, call sites, manifests, and links to resolve against the new structure.
4. **Verify the new** — run the affected suites and checks against a tree where both structures exist.
5. **Remove the old** — only now, only what step 4 proved unnecessary.
6. **Re-verify** — because step 5 is itself a structural change.

Never interleave. An in-place rewrite that is half-applied is the worst possible state: you no longer know which structure any given fact came from.

## Rollback

Decide the rollback procedure **before** starting, and make sure it is real:

- Keep a snapshot of the pre-change state, or keep the originals present until step 5. Both give you a genuine undo.
- Know which operations are reversible. A whole-directory move is trivially reversible; an in-place content rewrite is not, unless you kept the original.
- **If the tree is not under version control, say so.** Most of the safety net that "we can always revert" assumes is absent. Without version control your only undo is the snapshot you took, and it is worth stating that plainly in the handoff.

Record what you did not back up.

## Verification hygiene

Only the part specific to staged execution is repeated here; the rest is in [verification-trust](../../verification-discipline/references/verification-trust/guide.md).

- **A check has a scope and an expiry.** Passing before a structural change says nothing after it. Re-run rather than reusing — scoped per `verification-discipline`.
- **Re-run between stages, and do not cite a result from before the stage.** Record the command, exit code, and observed counts.
- Do not edit a failing check to make it pass without inspecting the flagged items independently; see `verification-discipline`.

## Reporting limits

State, in the handoff:

- What was verified, by which command, and what the observed result was.
- What was **not** verified, and why.
- Whether the verification was independent. **The agent that performed the work is not a second pair of eyes**, however well scripted the checks — say so.
- Known-failing and known-stale items, so they are not mistaken for new damage or new health.
- That a semantic merge is not line-reconstructible: a reader wanting an exact historical wording must consult the preserved original, because the merged document is a rewrite.