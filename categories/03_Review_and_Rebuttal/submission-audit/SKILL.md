---
name: submission-audit
description: 'Run a resubmission preflight on a revised manuscript, response letter, and delta: claim support, figure-panel coverage, legend sync, methods refs, terminology stability. Triggers: resubmission preflight, 返修检查, 重投核查.'
description_zh: 有上轮意见的返修终检，核对承诺、版本差异、图号和回信。首投的主张支撑、图表面板覆盖、图注同步、方法引用、术语稳定和期刊风险由 pre-submission-reviewer 第 6 步处理。附带图表引用检查脚本。触发词：投稿前检查, 终检, 返修检查, 图表覆盖, 图注同步, 术语稳定, 投稿风险.
license: CC-BY-NC-SA-4.0
---
# Submission Audit — resubmission delta preflight

A thin entry for one situation: the manuscript has already been reviewed once and is coming back. The full cross-component audit and the five writing dimensions live in `pre-submission-reviewer`; this skill adds only what changes when there is a prior round.

For a first submission, route to `pre-submission-reviewer` only. When called during that review, return just the delta findings to the caller. On direct invocation, reuse or request the common checks once for the same manuscript version.

## What this skill owns

- The prior-round closure ledger
- The delta check against the previous version
- The figure and numbering delta
- The response-letter-to-manuscript agreement check
- The figure-citation script (`scripts/check_figure_refs.py`)

## What it delegates

| Check | Owner |
|---|---|
| Claim support, figure-panel coverage, legend sync, methods anchoring, terminology, venue preflight | `pre-submission-reviewer` Step 6 |
| Five writing dimensions and severity taxonomy | `pre-submission-reviewer` + `peer-review` |
| Comment-level response alignment, quoted changes, evidence reuse | `rebuttal-response` |
| Journal revision package, cover letter, redline | `rebuttal-response` |

## Resubmission-specific checks

1. **Prior-round closure ledger.** One row per reviewer request: request ID, what was promised, what was done, where it appears, and whether it is closed or explicitly declined. An item is closed only when the revised manuscript or SI contains the promised change, not when the response says it does.
2. **Delta against the previous version.** Every promised change exists; untouched sections did not regress; any new claim introduced during revision has evidence behind it. If only a clean copy exists, reconstruct the delta from the response letter and state the limitation.
3. **Figure and numbering delta.** New panels exist and are cited; removed panels are no longer referenced; legends describe the current plot; figure, table, and note numbers stayed stable or every cross-reference was updated.
4. **Response–manuscript agreement.** Numbers, units, metric names, seed counts, datasets, splits, comparators, and aggregation match exactly across response, manuscript, and SI. Quoted revised text is verbatim. A challenged claim that was not changed must carry its evidence in the response.
5. **Metadata and cover letter.** Title, abstract, keywords, availability statements, and author list match the latest manuscript; the cover letter is one page and points to the detailed response rather than repeating it.

If a requested change is absent, say so in the finding rather than in the readiness sentence: a resubmission can be complete in tone and incomplete in fact.

## Running it

1. Build the closure ledger and the delta list first. These are cheap and catch the failures that survive a full re-read.
2. Run `python3 scripts/check_figure_refs.py path/to/manuscript.md` for a fast citation pass on Fig. or Figure labels. Check TeX macros, other languages and unsupported ranges separately.
3. If this is a nested delta pass, return findings to the ongoing review. Otherwise hand the manuscript to `pre-submission-reviewer` for the five dimensions and the cross-component preflight; do not duplicate those checks here.
4. Report findings with the severity levels defined in `peer-review`. End with a one-sentence readiness assessment, the top remaining risk, and the next highest-leverage fix.
