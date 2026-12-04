# Research defaults and provenance

## Source and strength of the preferences

Derived from a maintainer's explicit corrections during a long research-workspace restructuring, and confirmed against the resulting tree. Later corrections override earlier proposals to keep full-round snapshots or introduce a `scripts/core` layer.

The preferences stated were: archives grouped by research direction; one merged notes document per archived direction; scripts and results flattened; intermediate round directories removed; shortening and deduplication preferred; erroneous early versions deleted when they lack retention value; code refactored by functionality; one language used throughout for a given research project, including root scripts; no parallel `R/` and `scripts/` trees and no `core/` subdirectories.

Derived maintenance rule: keeping entrypoints, plans, notes, outputs, and references synchronized at task completion is what makes this structure sustainable. This is an operational synthesis, not a claim that every filename or check was dictated.

Treat the layout and the language preference below as **defaults to adapt**, not a universal schema. Another project's conventions override them.

## Minimal illustrative layout

```text
project/
  README.md
  DEVELOPMENT_PLAN.md       # if needed; current next steps
  RESEARCH_SUMMARY.md       # if needed; current conclusions/evidence
  scripts/                  # shared functions and execution entrypoints
  experiments/              # distinct study definitions/configuration
  <topic>/
    README.md
    notes/                  # maintained documents by purpose
    results/                # distinct valid studies with provenance
    scripts/                # only genuinely topic-specific code
  archive/
    README.md               # useful navigation, not another history copy
    <topic>/
      notes.md              # merged history, one per archived topic
      scripts/              # retained useful historical code, flat
      results/              # retained useful evidence, flat
  validation/               # checks and reference fixtures if needed
  sources/                  # source/provenance records if needed
  figures/                  # figures if needed
```

Current active result directories may isolate different frozen study protocols. This is compatible with flat topic archives: **protocol identity protects scientific evidence; round snapshots duplicate project state**. When flattening archived studies, keep non-colliding functional names and protocol/source identifiers. Do not overwrite materially different retained evidence; separately review nonpublication results whose current purpose has ended.

## R-first scientific implementation

For the user's statistical/research projects, default to R for computation, simulation, orchestration, reporting, plotting, validation, and project utilities. Split/recombine existing files by function rather than merely translating each historical file. Avoid keeping Python simply because it already exists. Other-language source requires a concrete need, such as measured C/C++ speed or memory gains or Stan-specific modeling. R calling optimized BLAS or an installed library does not require vendoring another-language implementation.

This is a research preference, not a command to convert web applications, required package layouts, or unrelated systems to R. Do not start a language migration from a routine closeout alone; respect the task's authorized scope.

For an authorized migration, capture fixed input/reference output before retiring implementations, compare numerical behavior with justified tolerance, and run a small end-to-end study. Investigate differences before claiming parity. Equal seed numbers across languages do not imply equal random samples; replay identical inputs when checking implementation equivalence. Preserve historical RNG/language/source labels and distinguish new samples, replayed inputs, and old evidence. Retire redundant implementations only after useful behavior and provenance have been preserved.

For studies retained as publication evidence or active dependencies, keep complete failed gates and valid negative records as well as favorable outcomes. Other exploratory studies can be retired after current-use review. Code correctness and a scientific gate passing are different conclusions; never loosen frozen criteria to make a migration appear successful.

## Result curation learned from follow-up maintenance

The maintainer clarified the stronger retention boundary: results used in the paper or supplements must remain reproducible; other results may be evaluated for deletion whether successful or failed. This overrides the earlier tendency to preserve every independent or informative negative dataset. A historical mention does not make an experiment part of a publication.

Protect the minimal complete reproducibility bundle for selected paper claims and retain data with a concrete current debugging/comparison purpose. Once an exploratory study has left the publication scope and its active purpose has ended, delete its original tables, unused plots, logs and obsolete audit output where appropriate. Keep only necessary route explanations in existing notes. Apply the same review to favorable and unfavorable studies; do not cherry-pick rows within a retained experiment.

The suggested two-round window was explicitly an example, not a rule. Use two substantive updates as one possible reassessment point, or another cadence suited to the work. It is neither automatic expiry nor a required minimum retention time; avoid new round folders or repeated whole-project archives. Publication scope and active-dependency changes are stronger review triggers than elapsed time.

An old seal or passing audit is a dependency/provenance record, not proof of permanent scientific value. Preserve required original seals and supplement them with concise intentional-retirement records; repair readers and distinguish exact deduplication from disposal of unique nonpublication data. Verify retained bytes and current consumers. Historical review summaries are not full reproducibility datasets; a retired study must be regenerated and validated before becoming paper evidence.

