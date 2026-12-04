# Merge discipline

Mechanical rules for merging content without losing facts. Read alongside [../SKILL.md](../SKILL.md).

## Read everything before deciding anything

Read all candidate sources in full before deleting or rewriting any of them. Merge decisions made from filenames, headings, or the first paragraph are the source of nearly every content loss.

Scale this honestly: a few dozen files and a couple of thousand lines is one sitting; a few hundred files is a project. If the set is too large to read, split the merge into families small enough to read.

## Content-preservation checks

Run the check that fits the material. All are cheap.

**Numeric tokens.** Extract every numeric token from the sources and confirm each appears in the union of the merged output. Residual mismatches are usually boundary artifacts — a value inside a math expression, a number that was part of a date — confirm each individually rather than accepting a nonzero count.

**Link integrity.** Every relative link in the merged document must resolve to something that exists. Then confirm no dangling *references* to removed filenames remain outside explicit "supersedes …" statements.

**Containment.** For a merge that is largely a reorganisation, check that the set of non-whitespace lines of each source is contained in the merged text after link normalisation. This is a fast way to catch a dropped section.

**Scope containment.** After a document-only merge, verify by modification time that no code, config, or result changed. A merge that silently touched an executable is a merge that broke something.

## Do not silently destroy precision

When the sources state the same quantity at different precision, or in prose and in a table, **carry both forms**. Rounding to one is a data change, not an edit.

> The same measured quantity may appear as `1.2489` in a table and `1.24890` in the prose; a residual may be quoted as `6.87e-17` in one version and `6.87299e-17` in another. Both are correct; they were recorded at different precision.

Carrying both looks redundant in the merged text. Say so, in the document, so a later reader does not "fix" it.

## Separation of formulation from value

The hardest merge call is usually: *is this older document superseded, or is it the foundation everything still stands on?*

Separate the two questions:

- **Formulation** — does the current design still use this object? If yes, the formulation is *current content*, and restating it in five places was duplication. Carry it forward **verbatim** into the merged document.
- **Value** — what did this version *change, and why was the change made*? That reasoning is almost never written down anywhere else, and it is the part that is genuinely unique.

A version's equations are usually redundant; a version's *rejection reasoning* is usually irreplaceable. Merging is the opportunity to keep the second while deduplicating the first.

## Lettered and numbered siblings are usually one document

`XXX-A`, `XXX-B`, `XXX-C` … sitting side by side are rarely three documents. They are a splitting convention — the same thing cut into pieces, or one thing described at three stages — and they read as separate only because someone named them separately.

The default is to merge them into one document ordered by the logic of the subject, with sections where the section boundary is real. Two further moves often apply:

- **Merge the merged results again.** If `XXX` and `YYY` turn out to be aspects of the same larger thing, the same argument applies one level up.
- **Re-order by meaning, not by letter.** The letters usually encode an order that was convenient at the time, not the order the subject has.

Applies equally to `_v1/_v2`, `_part1`, `_draft`, `_final`, dates, and stage names.

## Do not over-compress: some things must stay atomic

Aggressive merging has a failure mode in the opposite direction from the one this file mostly warns about. A document set can be *too* consolidated: a set of statements that each carried one distinct commitment gets folded into a single general statement, and the individual commitments become unrecoverable.

The common case is a numbered or lettered list of assumptions, requirements, or constraints. Each item usually asserts **one thing**, with its own scope, and where it needs justification it carries its own remark. Merging five of them into one paragraph looks tidy and destroys the ability to check any one of them.

The rule: **merge list items only when the merged item still makes a single, single-scope claim** — which is what makes an accompanying remark coherent. If the remark attached to a merged item would have to explain two different things, the merge is wrong; keep them separate.

> "Do not fold all the assumptions into one. Each assumption should assert one thing, one aspect of the setting, with its own remark if it needs explaining." — the correction that produced this rule.

This is the general form of the caveat rule below: **preserve every distinct distinction.** Compression is safe only where nothing distinct was carried.

## Preserve the caveats; they are often the findings

Dense disclaimers across many versions look like duplication and invite compression. Before compressing, check whether each caveat is attached to a **different measured case**.

> Two caveats that read like the same hedge are usually earned by different evidence. "The check is necessary but not sufficient" might be earned by one version's handful of runs that passed while the underlying property failed; "the certificate can be exact yet irrelevant" by a different version's runs that were exact while nothing was active.

Those are not interchangeable restatements. Keep every distinct distinction, put each where its evidence lives, and *additionally* collect the recurring ones in one place so the structure is visible.

## Per-source deletion evidence

The output of a merge is not just the merged documents. Produce a table with one row per removed source:

| Removed | Where its content now lives | The uniquely valuable content it carried |
| --- | --- | --- |
| `SPEC_v3.md` | `SPEC.md` §4.2, §6.1 | The revised coordinate chart, the six ratios, the coupled solver, and the admissibility floors `2e-12 / 1e-7 / 1e-8 / 1e-5` |
| `results/README_v5.md` | `RESULTS_PROVENANCE.md` §v5 | Replay counts for that cohort, both development directories, and the failures retained in each |

The third column must name what was **only** in that file — the specific values, thresholds, or reasoning. A row that says "general content" has not done the work.

If a row's third column is empty, ask again whether the file needed to exist — or whether you missed something in it.

## Deletion dispositions

For each source, pick one and record it:

| Disposition | When | What is retained |
| --- | --- | --- |
| **Merged forward** | Content is current and belongs in the survivor | Everything distinct, in the merged document |
| **Removed as duplicate** | Byte- or content-exact duplicate of a retained copy | The retained copy; the digest proving equivalence |
| **Preserved verbatim** | The original *is* the evidence (a "before" capture, a superseded receipt, a historical record) | The file, unchanged, with a note on why it stays |
| **Removed outright** | Content is redundant **and** carried nothing unique | The correction lesson in the merged notes |

Do not collapse "merged forward" and "removed as duplicate". The first is a content judgement, the second is a proof.

## Frozen originals are not stale documents

A superseded file kept deliberately as a record is **evidence**. If it contains links to an old layout, rewriting those links destroys exactly the property that makes it evidence: that it records the state as it actually was.

Keep it byte-identical and label it. A reader following a dead link inside a "before" snapshot should be told they are looking at a photograph, not given a retouched one.

Report the count of unresolved links that remain for this reason, and state that they are deliberate.

## Scope discipline

A document merge is a document merge. It does not authorise renaming code, changing configuration, regenerating outputs, or reformatting anything it did not have to touch.

If a merge exposes a genuine problem outside its scope — a stale path in a script, a config that no longer matches — **record it; do not fix it in the same operation**. Mixing an unrelated fix into a merge makes the merge unverifiable: a later failure can no longer be attributed.
