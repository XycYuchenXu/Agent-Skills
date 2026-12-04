---
name: rebuttal-guidance
description: 'MANDATORY / ALWAYS use to decide strategic stance (concede, clarify, defend) per reviewer concern using conditional persuasion before drafting rebuttal prose. Triggers: rebuttal strategy, OpenReview rebuttal, 答辩策略, 应对审稿意见.'
description_zh: 答辩策略的决策层：每条审稿意见先定立场（让步 / 澄清 / 反驳），再给所需证据、风险与优先级；不写成品回复。条件说服 P(Z|X,Y)：识别审稿人心态 X，推荐策略 Y，可选用稿件证据与历史成功对子支撑。触发词：答辩策略, 策略, 应对审稿意见, 审稿答辩指南, rebuttal guidance, rebuttal strategy, conference rebuttal, how to reply to R1.W2, Op...
license: CC-BY-NC-SA-4.0
---
# Rebuttal Guidance — decision layer

This skill answers one question per concern: **concede, clarify, or defend?** It stops there. Once the stance is chosen, the prose, alignment matrix, quoted changes, and final audit belong to `rebuttal-response`. The journal package (cover letter, redline, LaTeX) belongs to `rebuttal-response`.

## What this skill owns

- Concern inventory and type classification
- Reviewer-mindset signals and the conditional-persuasion model
- The stance decision and the evidence each stance requires
- Per-concern priority, risk, and drafting handoff
- Conference-specific rebuttal constraints (space, deadline, visibility)

## What it does not own

| Object | Owner |
|---|---|
| Reply prose, point-by-point alignment, quoted changes, audit | `rebuttal-response` |
| Revision package, cover letter, redline, LaTeX | `rebuttal-response` |
| Claim strength and hedge calibration | `claim-calibration` |
| Review criteria and severity | `peer-review` |

## The model

Conditional persuasion: **P(Z = 1 | X, Y)** — the probability of a favourable outcome given reviewer mindset **X** and rebuttal strategy **Y**. Infer X from the review text, choose Y for that concern, and use the historical statistics as a prior, not a prediction.

- **X**: behavior cluster from openness, severity, constructiveness, specificity, skepticism, harshness, actionability.
- **Y**: which tactics to emphasize for this concern — evidence, clarification, scope narrowing, new analysis, concession.
- A high up-rate cluster does not make a weak argument work; a harsh cluster does not justify giving up a correct point.

## Process

1. **Inventory.** Extract every numbered weakness and question. If only one reviewer's block was pasted, ask whether other reviewers exist. Table: ID, type, one-line summary.
2. **Classify.** Tag each item as `misunderstanding | evidence_gap | novelty | baseline_fairness | scope_claim | writing_clarity | theory | efficiency | other` using `references/concern-classification.md`.
3. **Match mindset.** Score the review on five to seven behavior signals and map to a cluster using `references/mindset-matching-heuristics.md` and `references/mindset-library.md`. State the cluster, confidence (high / medium / low), and the exact phrases that triggered it.
4. **Choose the stance.** Use the decision rules below; record the evidence the stance needs.
5. **Emit one decision card per concern**, not a prose template.
6. **Set global priorities.** Three to five tactics for this reviewer, drawn from `references/strategy-dimensions.md`; do not list every dimension.

## Decision rules

| Situation | Stance | Required evidence |
|---|---|---|
| The reviewer misread the manuscript | Clarify | The exact passage that caused the misreading; rewrite it, do not blame the reviewer |
| The concern is correct and fixable | Concede | The change, its location, and the result |
| The concern is correct but the requested work is impossible | Concede the gap | The constraint, the closest analysis actually done, and a limitation where it binds |
| The concern is valid but the claim is broader than the evidence | Narrow | The narrower claim and the evidence that still supports it |
| The concern is factually wrong and the evidence exists | Defend | A result, citation, proof, definition, or artifact the reviewer can check |
| The concern is a preference about framing | Clarify or decline | The manuscript's stated scope and the venue's expectations |

- Concede when the concern is correct, or when defending costs more than revising and adds no scientific value.
- Clarify when the science is right but the text failed to show it: fix the manuscript, not only the reply.
- Defend only with a verifiable artifact. Never defend from authority, seniority, or the paper's importance.
- Never defend a factual error, and never concede a point you can evidence without saying why.
- When the reviewer ignored a previous rebuttal, first check whether the answer was findable: restate it in one sentence with a location, then stop. Volume is not a strategy.

## Decision card

```text
R?.W?: [short title]
- Concern type:
- Stance: concede / clarify / defend / narrow
- Why this stance (one sentence):
- Evidence to cite (or [TO VERIFY]):
- Risk if the stance is wrong:
- Handoff: draft in rebuttal-response; cite the manuscript location
```

Mark every unverified number or claim `[TO VERIFY]`. Do not fabricate results, citations, or revisions, and do not promise an experiment the authors have not agreed to run.

## Reference map

| Purpose | File |
|---|---|
| Concern type to response priority | `references/concern-classification.md` |
| Reviewer signal to mindset cluster | `references/mindset-matching-heuristics.md` |
| Mindset clusters with statistics and patterns | `references/mindset-library.md` |
| Strategy dimensions | `references/strategy-dimensions.md` |
| Optional prose scaffolds (drafting belongs to rebuttal-response) | `references/response-templates.md` |
| Pre-submit integrity checklist | `references/checklist.md` |

## Output

A `## Rebuttal Guidance` section: reviewer-mindset summary (cluster, confidence, trigger phrases), global strategy priorities, one decision card per weakness and question, and a short integrity line naming any `[TO VERIFY]` items. No finished rebuttal prose.
