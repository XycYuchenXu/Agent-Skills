# Merge analysis techniques

Measurement methods for deciding what is genuinely one thing. Read alongside [../SKILL.md](../SKILL.md). The examples are Python; the method is language-agnostic unless noted.

## 1. Inventory before deciding

Parse the tree (AST where available, otherwise a tolerant parser) and record for every file: top-level functions and classes with their line spans, module-level assignments, imports, and whether the file has an entry-point guard.

Then answer, from data rather than impression:

| Question | Why it matters |
| --- | --- |
| How many files have 1–3 top-level definitions? | Many tiny files is a split-by-session smell. |
| How many lines sit **inside** `main()`? | The scaffolding budget — usually the largest single win and the least visible. |
| How many files have an entry-point guard? How many of those does anything import? | Separates genuine executables from scripts that should be libraries. |
| Which local module names are imported, and how many times? | Identifies what must stay importable, and under what name. |

## 2. Measure similarity on skeletons, not text

Normalise each body before comparing: identifiers → a placeholder, string literals → a placeholder, numeric literals → a placeholder, keeping keywords and structure. Then compare with a sequence-similarity ratio (e.g. `difflib.SequenceMatcher`).

Report in tiers, because the tiers call for different actions:

| Tier | Meaning | Action |
| --- | --- | --- |
| ratio ≈ 1.0 | Byte-identical body | Collapse outright. No judgement needed. |
| ratio > ~0.80 | Same logic, cosmetic differences | Merge; parameterise the difference. |
| ratio ~0.6–0.8 | Same scaffolding, different substance | Check whether the shared *frame* can be extracted while the substance stays. Often yes. |
| ratio < ~0.5 | Same role, different job | **Keep separate.** This is the trap. |

> The trap in practice: two modules of the same *role* — two `audit_<x>` files — can measure ~0.74 because they share all their scaffolding, while their actual substance (the criteria, the thresholds, the assertions) is entirely different. Merging wholesale would destroy both checks. **High similarity on the frame is not evidence about the payload.**

## 3. Treat same-name-different-behaviour as the primary hazard

Group by name first — it is cheap and it finds the near-duplicates. Then **verify each group**:

- Run the measurement before believing the name. Generic entry-point names (`main`, `run`, `run_one`) routinely group into families with **mean similarity well under 0.1** — dozens of members, unrelated work. Never merge by name.
- Short utility names (`load`, `digest`, `verify`, `read`) collide across files with genuinely different semantics: strict parsing vs. lenient, truncated digest vs. full, different check sets. Keep them apart, or unify *deliberately* under one documented semantic.
- The signal that matters is the **body similarity within the name group**. A group that measures high collapses; a group that measures near zero is a coincidence of vocabulary and should be left alone.

## 4. Extract a shared framework, not a lowest common denominator

When a cluster is "similar but not identical", the right output is usually a module of shared primitives plus thin per-case functions.

**Shape to look for (extract).** A family of plotting or reporting scripts where most lines sit *inside* `main()` and there is almost no shared helper. Every `main` is the same program — load, set style, build, save in three formats, close — with only the middle differing. Outcome: one module of pure per-case functions, one shared render helper, and no duplicated ritual.

**Shape to be careful with (share only the frame).** A family of finalizers or sealers sharing a *run suites → hash artifacts → write manifest → seal* ritual, each also carrying **hardcoded assertions that encode different claims**. Extract the ritual; leave each assertion in its own named function. Merging the assertions would delete the verification while looking like a tidy-up.

## 5. Lift cross-cutting descriptions out of the merged file

A brute-force merge that folds a whole family into one file produces a file that has *merged* but not *consolidated*: ambiguous constants, functions from unrelated branches interleaved, no navigable order.

The fix is to group by owner. Compute each function's dependency closure, assign it to its owner, and order the file by owner with section banners. Then replace ambiguous constants with explicit ones.

> The failure this prevents: a merged module ends up with one constant meaning different roots depending on which region of the file you read. That is a silent correctness bug *created* by merging — fix it in the same operation, not later.

## 6. Over-merge signals

Merging by family has a natural stopping point, and passing it produces something nobody can work in.

- **The merged module runs to thousands of lines** and its functions belong to several unrelated branches, interleaved rather than grouped. Merged, but not consolidated.
- **You cannot name the module without a qualifier.** If the honest name is `run_and_audit_and_finalize`, the split point was wrong.
- **A second pass is needed to fix what the first produced.** Interleaved branches, ambiguous constants, and duplicate module-level state are the symptoms. The remedy is to group by owner inside the file, or to split it back along the seam that was real.

Prefer a mid-sized module with a coherent job over a maximal one. The failure mode is a very large file with dozens of flattened functions and several ambiguous constants where differently-meaning values silently coexist.

## 7. Breakages consolidation causes — check each

Every one of these runs fine until it doesn't, and the code is not obviously wrong.

| Breakage | Why it happens | Check |
| --- | --- | --- |
| **Import cycle** | Two merged modules now both import each other; two files that were independent are one. | Import every module in a fresh interpreter. A cycle is usually one stray import left by the merge — search the merged file for a self-import of its own new name. |
| **Destroyed isolation boundary** | A strict module and a permissive one now share one import surface. | Look for architecture-guard tests. A failing guard here is a real regression, not a stale test. |
| **Module-level side effects** | Code that ran correctly as a script (setting environment, computing a constant) now runs on import. | Import every module; run the full test suite. |
| **Depth-based path arithmetic** | `Path(__file__).resolve().parents[N]` now points somewhere else. | Grep for every `parents[` and every project-root constant; replace with name lookup. |
| **Subprocess filename coupling** | A worker is launched by filename or module string; the rename breaks it at *runtime*. | Grep for quoted `.py` filenames and `-m` module names in subprocess calls. Static import checks do not catch this. |
| **Stale directory constants** | A constant still points at a directory that no longer exists. | Exercise the paths that use it; a "path exists" assertion per constant is cheap. |
| **Test discovery change** | Tests that lived in several roots are now found by one discovery root, or stop being found. | Re-run discovery and **compare the test count** to the baseline. A count that moved needs an explanation, in either direction. |
| **Test/production coupling** | Production code importing a test module; or a test reading a module's source by path. | Grep production imports for test names; grep tests for path constants pointing at the old layout. |

## 8. Verify behaviour, not structure

- Re-run every affected suite and compare the count and result to the baseline. A count change is a finding, not noise.
- Assert that no *function* was lost: diff the set of defined names before and after and account for every disappearance by name. A name that is gone should be gone because it was absorbed or proven dead.
- Distinguish **dead** from **unreferenced**. A name appearing exactly once (its own definition) is a dead-code *candidate*. Before removing it, check for dispatch-by-name: AST visitor methods, `argparse` `type=` callbacks, dynamic `getattr`, unittest classes found by pattern. Those are not dead.
- "The tests pass" verifies behaviour the tests cover. It does not verify the isolation boundary, the subprocess interface, or the paths nobody exercises. Say which is which.
