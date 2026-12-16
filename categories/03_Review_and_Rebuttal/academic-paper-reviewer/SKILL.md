---
name: academic-paper-reviewer
description: '科研推进/论文审稿/魔鬼代言人 Adversarial/objective review, panel simulation · 复审/审稿校准/Sprint Contract/编辑决定'
metadata:
  version: 1.10.1
  last_updated: '2026-12-14'
  status: active
  data_access_level: verified_only
  task_type: open-ended
  related_skills:
  - peer-review
  - manuscript-optimizer
  - paper-spine
license: CC-BY-NC-SA-4.0
---
# Academic Paper Reviewer

**适用范围** 主稿能影响项目推进时，主 Agent 选择对抗评审或客观评审，核实并筛选影响下一步的意见。正式同行评审可模拟主编、三位领域审稿人和魔鬼代言人，形成编辑决定与修改路线图。评审标准与严重程度沿用 peer-review。

细分任务按需选读（下文的适用条件优先）　[复审](references/re_review_mode_protocol.md) · [审稿校准](references/calibration_mode_protocol.md) · [Sprint Contract](references/sprint_contract_protocol.md) · [编辑决定](references/editorial_decision_standards.md)

正文未列出具体入口时，按任务检索 [参考目录](REFERENCE_INDEX.md)，只读相关文件，遵守下文的必读条件与限制。

## Development review (optional)

When the next research decision hinges on the main draft, choose one independent review mode, adversarial or objective. Follow [the development review guide](references/development-review.md) and return to the project. The main agent weighs the feedback and owns the next step. Skip routine edits and unchanged questions. This branch requires no panel, score or separate report and cannot satisfy a formal review requirement.

## Journal panel

Use the remaining sections for a requested paper review, including quick and guided modes.

A profile, not a criteria catalog. It simulates an international journal review panel: it configures reviewer identities, keeps their judgments independent, then synthesises an editorial decision and revision roadmap. Every reviewer applies the criteria, severity labels, and report anatomy defined in `peer-review`. If this file and `peer-review` ever disagree about what counts as a finding, `peer-review` wins.

## What this profile owns

- Persona configuration (field analyst + EIC + three lenses + Devil's Advocate)
- Panel independence, freezing, synthesis, and decision mechanics
- The six operational modes and their agent subsets
- Re-review traceability, guided Socratic dialogue, and panel calibration
- Editorial decision letter and revision roadmap formats

## What it does not own

| Object | Owner |
|---|---|
| Review criteria, severity taxonomy, report anatomy | `peer-review` |
| Quantitative scoring rubric and aggregation | `academic-paper-reviewer` |
| Nature/CNS evaluation lens and forensic consistency audit | `peer-review` |
| Author response prose and point-by-point replies | `rebuttal-response` |
| Reviewer mindset and concede-vs-defend strategy | `rebuttal-response` |

## Quick start

**Simplest command:** `Review this paper: [paste paper or provide file]`

**Output:** the paper's field and method type; five configured reviewer identities; five independent reports; one Editorial Decision Letter plus a Revision Roadmap.

## Operational modes

| Mode | Trigger | Agents | Output |
|---|---|---|---|
| `full` | Default / "full review" | All 7 | 5 reports + Editorial Decision + Revision Roadmap |
| `re-review` | "verification review" / "check revisions" | field analyst + EIC + synthesizer | Revision response checklist + residual issues + new decision |
| `quick` | "quick review" | field analyst + EIC | EIC quick assessment + key issues (15-minute version) |
| `methodology-focus` | "check methodology" | field analyst + EIC + methodology reviewer | Methodology report (2-reviewer panel) |
| `guided` | "guide me" | All + Socratic dialogue | Issue-by-issue guided review |
| `calibration` | "calibrate reviewer" / "measure reviewer accuracy" | All 7, 5 runs per gold paper | FNR/FPR/balanced accuracy/AUC + per-dimension calibration error |

Mode selection: "Review this paper" → `full`; "Give me a quick look" → `quick`; "Help me check the methodology" → `methodology-focus`; "Guide me to improve this paper" → `guided`; "Check revisions" → `re-review`; "How accurate is your scoring?" → `calibration`.

## Agent team (7)

| # | Agent | Lens (criteria from `peer-review`) | Phase |
|---|---|---|---|
| 1 | `field_analyst_agent` | Field, paradigm, venue tier, paper maturity; configures the panel | 0 |
| 2 | `eic_agent` | Journal fit, originality, significance, readership; does not redo methodology | 1 |
| 3 | `methodology_reviewer_agent` | Design, sampling, statistics, reproducibility | 1 |
| 4 | `domain_reviewer_agent` | Literature, theory, domain contribution, missing references | 1 |
| 5 | `perspective_reviewer_agent` | Cross-disciplinary links, practical impact, fundamental assumptions | 1 |
| 6 | `devils_advocate_reviewer_agent` | Strongest counter-argument, cherry-picking, confirmation bias, logic chain, overgeneralisation | 1 |
| 7 | `editorial_synthesizer_agent` | Consensus and disagreement, arbitration, decision, roadmap | 2 |

## Orchestration

```text
Phase 0  field_analyst -> Reviewer Configuration Card (x5), user may adjust
Phase 1  5 reviewers run independently on the same immutable packet
Phase 2  synthesizer -> consensus / disagreement / decision / roadmap
Phase 2.5 (minor or major revision only) EIC Socratic revision coaching
```

**Checkpoint rules**

1. After Phase 0, present the Reviewer Configuration Card; the user may adjust identities.
2. IRON RULE: the five reviewers review independently and do not see each other's reports.
3. IRON RULE: the synthesizer may not invent a comment; every synthesis point traces to a specific report.
4. IRON RULE: if the Devil's Advocate finds a CRITICAL issue, the decision cannot be Accept.
5. Phase 2.5 triggers only when the decision is not Accept; the user can skip it.
6. READ-ONLY: reviewers produce reports, decisions, and roadmaps as separate documents; they never edit the manuscript.

## Output formats

- Each reviewer's report follows `peer-review`'s report anatomy and severity taxonomy; the panel does not redefine them.
- Per-reviewer template: `templates/peer_review_report_template.md`.
- Devil's Advocate uses its own format: strongest counter-argument (200–300 words), issue list tagged CRITICAL / MAJOR / MINOR with dimension and location, ignored alternative explanations, missing stakeholder perspectives, and observations that are not defects.
- Editorial decision: `templates/editorial_decision_template.md`; revision response: `templates/revision_response_template.md`.

## Re-review, guided, and calibration

- **Re-review:** R&R traceability matrix with Author's Claim + Verified? columns; each first-round concern is independently verified against the revised manuscript. Protocol: `references/re_review_mode_protocol.md`.
- **Guided:** EIC opens with strengths, then reveals deeper issues one lens at a time; the author formulates the revision strategy. Protocol: `references/guided_mode_protocol.md`.
- **Calibration:** opt-in, user-supplied gold set of 5–20 papers, five runs per paper with fresh context; reports FNR, FPR, balanced accuracy, and per-dimension calibration error, attached as a session-scoped confidence disclosure. Protocol: `references/calibration_mode_protocol.md`.

## Anti-patterns

| # | Anti-pattern | Correct behaviour |
|---|---|---|
| 1 | Fabricating a comment in synthesis | Every synthesis point traces to a Phase 1 report |
| 2 | Duplicate criticisms across reviewers | Each lens raises a different angle on a shared topic |
| 3 | Ignoring a Devil's Advocate CRITICAL finding | CRITICAL blocks Accept |
| 4 | Rubber-stamp re-review | Verify each concern against the revised manuscript |
| 5 | Sycophantic score inflation | Scores are evidence-based; a methodology gap caps rigour |
| 6 | Editing the manuscript | Read-only; produce reports |
| 7 | Generic feedback | What is wrong, where it is, and the minimum fix |

## Quality standards

- Perspectives are genuinely different; overlap is reported, not manufactured.
- Every criticism cites a specific passage, figure, or page.
- Strengths and weaknesses are both present.
- Tone is professional; no personal attacks.
- Every weakness carries a specific improvement suggestion.
- Reports follow the template; no freestyle.
- The Devil's Advocate always produces the strongest counter-argument.
- A CRITICAL Devil's Advocate finding is never ignored.

## Reference files

| Reference | Purpose |
|---|---|
| `references/review_criteria_framework.md` | Criteria organized by paper type; read as an application of `peer-review`, not a second definition |
| `references/top_journals_by_field.md` | Top-journal lists for EIC calibration |
| `references/editorial_decision_standards.md` | Accept / Minor / Major / Reject decision matrix |
| `references/statistical_reporting_standards.md` | Statistical reporting and APA quick reference for the methodology lens |
| `references/quality_rubrics.md` | 0–100 scoring rubrics for seven dimensions |
| `references/review_quality_thinking.md` | Internal/external validity and contribution lenses; reviewer traps |
| `references/re_review_mode_protocol.md` | Re-review verification logic and output |
| `references/guided_mode_protocol.md` | Socratic dialogue flow |
| `references/calibration_mode_protocol.md` | Calibration measurement and disclosure |
| `references/integration_guide.md` | Nine-step pipeline example |
| `references/changelog.md` | Version history |

## Integration

```text
deep-research -> manuscript draft -> integrity check -> academic-paper-reviewer
  -> manuscript-optimizer (revision) -> academic-paper-reviewer (re-review) -> finalize
```

The Revision Roadmap is the hand-off format for `manuscript-optimizer` revision mode. Agent definitions live in `agents/`; examples in `examples/`.

## Version

Local version 1.10.1 adds development review to the 1.9.0 panel profile maintained by Cheng-I Wu. Sibling profiles: `peer-review` for the CNS lens, `academic-paper-reviewer` for scores.
