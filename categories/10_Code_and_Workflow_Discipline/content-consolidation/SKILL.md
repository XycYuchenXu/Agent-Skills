---
name: content-consolidation
description: 'Use whenever producing or revising docs, notes, or code before adding a parallel file/section: fold into the authoritative source by function without losing caveats. Triggers: consolidate, merge docs, 文档合并, 内容整合, 去重.'
description_zh: 写作时即按"最终会被整合"来组织：产出或修改文档、正文、笔记、报告、代码时，优先并入已有的权威文档或模块，而不是新增平行副本；按实际功能而非名称判断内容关系，合并时不得丢失论断、精度与限定条件。适用于新增文件/版本/模块/章节之前的判断。不用于决定重新验证的范围，也不用于任务收尾。
license: CC-BY-NC-SA-4.0
---
# Content Consolidation

This skill governs a decision you make **while writing**, not one you make at cleanup time.

The default action for newly produced or newly encountered related content is **not** "put it in its own file". It is: understand what each thing *is*, then decide whether these are separate things or one thing that has now been written down more than once.

Adding a file is cheap. Consolidating twenty files later is not. The economics only work if the merge decision happens at write time.

**Merge by structure, not by similarity.** The default action for related documents and related code is not "keep them all". Understand what each thing *is*, then decide whether these are separate things or one thing that has been written down repeatedly.

## The default shape

- **One authoritative document per purpose.** A new finding extends the finding that already exists.
- **One module per job.** A new function extends the module whose job it is, rather than starting a near-copy.
- **Subject-named, not history-named.** Name for what the thing is about — a topic, a role, an effect — not for when it was made. Session, round, stage, and date prefixes are noise unless they still select something.
- **Versions become sections, not siblings.** A revised design is a section of the design, carrying what changed and why. It is not `DESIGN_v4.md` next to three others.

Do not create empty scaffolding in anticipation. Do not introduce a parallel tree or a `core/` layer — for a small project, a compact shared module is fine when it improves cohesion, but unrelated functions should not be forced into one giant file either.

## The decisive question is "same job?", not "identical?"

Byte-identical duplicates are the easy case and usually the minority. The real consolidation lives in things that are *similar*: the same job, restated — different argument names, different column names, different error strings, different thresholds.

For each cluster ask: **would a single parameterised version express all of them without weakening any of them?**

- Yes → extract it, parameterise the difference, remove the copies.
- No, because the difference is a *decision* — a threshold, a verdict string, the assertion that defines a gate, a scope choice — → keep the differing part explicit in its own named function or its own section, and share only the scaffolding around it.

> Consolidating the *framework* while leaving the *claims* readable is the goal. A generic "audit" that hides five different gates behind one code path has made the project worse, not smaller.

## Function beats name, in both directions

Measure function, not names. Names are inherited from whoever wrote the thing first, and they lie in both directions.

- **Same name, different job → do not merge.** A generic name recurs across many modules with near-zero mean similarity. Same label, unrelated work. Merging by name destroys both.
- **Different name, same job → merge.** Two modules whose names differ by one qualifier may differ by one flag and two fields.

In code, measure **bodies**, never signatures. In prose, judge the *claim and its evidence*, never the heading.

Full techniques — skeleton normalisation, similarity tiers, and the thresholds that separate "collapse" from "keep separate": [references/merge-analysis.md](references/merge-analysis.md).

## Merge at the level where the duplication actually lives

A file-level comparison will tell you two files differ and stop there. That is usually the wrong conclusion, because the duplication is *inside* them.

The case that hides most often: **many files that each define only a `main`**. Compared as files they look distinct — different names, different column names, different outputs. Compared by what their bodies actually *do*, they are the same program wearing many filenames: locate output, load, aggregate, hash, save, print. Nothing merges until you look a level down.

So the unit of comparison is not the file and not the signature — it is **the unit of work**:

- In code, the **function body**. Two files with no shared top-level function can still be one file whose `main`s dissolve into shared named functions plus a dispatcher.
- In prose, the **claim and its evidence**, not the section or the heading.
- In either, the **repeated shape** — the ritual, the frame, the scaffolding — as distinct from the payload inside it.

Look for the repetition at that level before concluding there is nothing to merge. If several things share a frame and differ only in substance, the frame is extractable and the substance stays.

## When content is superseded, remove it

Merging is not only about combining. Where a source is **fully covered** by a later document or by the actual current state — the same content, later and better — the merge should *delete* it, not fold it in.

This is the one case where a merge genuinely shrinks: the merged document carries only what is still current, and the superseded text leaves no remainder to preserve. Distinguish it carefully from the two cases that must **not** be deleted:

- A source that is **partly** covered — the unique part survives, the covered part goes.
- A source whose *conclusion* was withdrawn, where the correction reasoning is the value. That is superseded but not redundant, and the reasoning usually deserves keeping even when the claim does not.

The test is: after removing this, is any distinct claim, value, threshold, or piece of reasoning unrecoverable? If yes, it is a merge. If no, it is a deletion, and record which document now carries the content.

## The structural questions that decide a merge

Ask these in order. The first one that answers "yes" settles it.

1. **Are these natural aspects of one problem?** (design vs. result vs. provenance) → **keep separate**, they are different document types.
2. **Are these near-corresponding parts of one deliverable?** (the sections of one paper, the chapters of one report) → **merge**, one document per deliverable.

   Keep working notes and the formal deliverable they feed as **separate artifacts**. Notes (Markdown, possibly in Chinese) and the deliverable (English LaTeX) are different documents serving different readers; merging them produces a manuscript with scratch reasoning in it. See `academic-writing-standards` for the format and language defaults.
3. **Are these a natural developmental sequence?** (v1 → v2 → v3 of the same design) → **merge into one document with a version/section structure, preserving what each stage changed and why**.
4. **Is this the same statement repeated at different precision or in different words?** → **merge**, carry both forms if precision differs.
5. **Is this a genuine fork** — different protocol, different branch, different study identity, both still live? → **keep separate**; the difference *is* the content.

A merge you cannot justify in one sentence about *content* is a merge you should not make.

## A merge is a rewrite, not a concatenation

A good merge produces a shape the sources did not have:

- Order by the logic of the subject, not by the order the sources were written. Source order is an artifact of when someone typed; subject order is the information.
- Group by meaning, with sections replacing the file boundaries you removed.
- Put shared framing once, at the top, instead of restating it per source.
- Give the freed budget back to synthesis the sources never had — a cross-version evidence table, a chronology of what failed and why, an index.
- Carry **every distinct claim** forward. Deduplicate wording freely; never deduplicate facts.

A successful merge usually **grows in meaning while shrinking in file count**. Expect the line count to fall far less than the file count — sometimes not at all.

## What must not be lost

Three things are routinely destroyed by a well-intentioned merge. Each has its own reference section.

- **Precision.** The same quantity stated at different precision, or in prose and in a table, must be carried in both forms. Rounding to one is a data change, not an edit. → [references/merge-discipline.md](references/merge-discipline.md)
- **Caveats.** Dense disclaimers across versions look like duplication and invite compression — but each caveat is usually earned by a *different* measured case. Consolidating them into one generic hedge severs each claim from its evidence.
- **Reasoning.** A version's equations are usually redundant; a version's *rejection reasoning* is usually irreplaceable and written down nowhere else.

The rule underneath all three: **preserve every distinct distinction, and put each where its evidence lives.**

## When not to merge

Consolidation is the default, not a universal law. Keep things separate when the separation *is* the content:

- **Different document or artifact types.** A pre-registered protocol, an outcome report, the evidence, the working state, and the next steps are not "variants of one document". Collapsing them destroys the design/result distinction that gates and reviewers rely on.
- **A genuine fork.** Different protocol, different branch, different study identity, both still live.
- **A boundary the artifact enforces.** A module whose import surface is an isolation contract loses that contract the moment it shares a file with something that does not respect it. **One file has one import surface.** If merging broadens a stricter thing's surface, the merge is wrong regardless of how similar the contents are.
- **A layout something depends on.** A package imported as a package, a directory whose name is a study's identity, a structure asserted by a test or a manifest.

> Never merge merely because two things share content, and never keep merely because they differ. Two documents can be near-identical and still both be load-bearing; two can share almost no text and still be one thing.

## Consolidation is not the last step; reorganisation is

After a first pass, look again at what you produced. The pass tends to leave one thing per original topic. The second asks whether those topics are themselves aspects of one larger thing, or whether they should split along a cleaner seam.

Two opposite moves are both correct in the right place:

- **Continuing to merge** — three stage reports that are really one report.
- **Extracting and re-homing** — content only *loosely* about its current file and squarely about a global topic belongs at the level it actually describes. Pull it out and merge it with the global document that already exists.

Watch for the point where merging has gone too far: if you cannot name the result without a qualifier — `run_and_audit_and_finalize` — the split point was wrong. Signals and remedies: [references/merge-analysis.md](references/merge-analysis.md).

## Reference material

| File | Contents |
| --- | --- |
| [references/merge-discipline.md](references/merge-discipline.md) | Content-preservation checks, precision and caveat preservation, per-source deletion evidence, deletion dispositions, frozen originals |
| [references/merge-analysis.md](references/merge-analysis.md) | Inventorying definitions, skeleton measurement, similarity tiers, same-name hazards, over-merge signals, post-merge breakage checks |

## Finish

A consolidation is done when the surviving document or module says everything the sources said, says it in an order that follows the subject, and a reader can find each claim next to the evidence for it. Report what was folded where, and what was deliberately kept apart and why.

For where the result should live, read [project-organization](../project-organization/SKILL.md); for a consolidation that is part of a larger structural change, add [safe-destructive-changes](../safe-destructive-changes/SKILL.md) for baseline, deletion, and rollback discipline.
