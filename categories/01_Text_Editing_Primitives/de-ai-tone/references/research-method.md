<!-- Evidence and method for de-ai-tone. Condensed from the upstream RESEARCH.md; ratios drive which rules exist, not how a single sentence is judged. -->

# Evidence, method, and its limits

Every rule in `rules-zh.md` exists because a measured ratio cleared a threshold.
This file records what was measured, how, what failed to replicate, and where the
method cannot reach. Read it before adding a rule.

## 1. Design

Controlled comparison. Same topic pool, model text versus real human text. The
dependent variable is the frequency of each candidate construction; the
independent variable is who wrote it.

Three confounds have to be controlled or the comparison means nothing:

- **Topic and genre.** 300 model pieces over 38 topics, genre-aligned with the
  human side. If the two sides write different kinds of text, a difference
  measures genre, not authorship.
- **Model identity.** Five models × 60 pieces, not one model. An early 2-model,
  30-piece pilot produced conclusions that mostly failed to replicate. "Em-dash
  is a Claude tic" collapsed once five models were in: DeepSeek scored higher.
- **Generation conditions.** No retrieval, no style instruction, topic only. A
  style prompt hides the model's default tendency, which is the thing being
  measured.

## 2. Corpus

| Side | Pieces | Chinese chars | Sentences | Paragraphs |
|---|---|---|---|---|
| Model | 300 | 1,179,105 | 37,642 | 14,549 |
| Human | 329 | 1,647,867 | 57,909 | 31,172 |
| Total | 629 | 2,826,972 | 95,551 | 45,721 |

Models: claude-opus-4-6, deepseek-v4-pro, gemini-3.1-pro, gpt-5.6-sol, kimi-k3.

The human side is public writing, scored **by source group** rather than pooled.
Grouping is what distinguishes a human universal from one author's habit: a
feature that spikes in one group only is style, not humanity. Function-word
density and em-dash rate were demoted this way.

## 3. Segmentation and denominators

**Sentences.** Split by line first; drop heading rows, table rows, code blocks,
block quotes, list items; then split on 。！？； and keep fragments ≥4 chars.

Dropping non-prose lines is mandatory. An early version split only on 。！？, so a
Markdown table or an unpunctuated long list counted as one sentence; one group's
sentence-length SD came out at 27× its mean, producing the claim "model sentence
length is 51× more uniform than human". After the split fix the ratio was 0.87 —
no difference.

**Paragraphs.** Split on blank lines; drop headings, tables, code, quotes, list
items, images; keep paragraphs ≥8 chars.

**Denominators.** Choosing the wrong denominator inverts conclusions.

| Denominator | Use for | Example |
|---|---|---|
| per 1k Chinese chars | lexical and punctuation features | em-dash, 顿号, 不是…而是 |
| per 100 paragraphs | paragraph-level structure | adjacent-sentence sameness, metaphor-openers |
| share of same-class elements | features attached to a structure | question subheadings ÷ all subheadings |
| share of non-first paragraphs | opener features | zero-referent comment openers |

The question-subheading case is the canonical trap. Per 1k chars it looked like
32×; per subheading it is 2.7% vs a human maximum of 3.6% — no difference. The
first number measured "models write more headings". Only the second measures
"models prefer question headings".

## 4. Decision thresholds

Ratio *R* = model frequency ÷ human frequency.

| *R* | Decision |
|---|---|
| ≥ 2.0 | admitted as a rule |
| 1.25 – 2.0 | conditional: needs group stability and enough absolute volume |
| 0.8 – 1.25 | no discrimination, excluded |
| < 0.8 | humans do it more — reverse direction may **not** be used as a deletion warrant |

Three further gates:

1. **Group stability.** Human groups must not differ by more than 5×. Em-dash
   passed the ratio test (3.0×) but failed this one (group range 0.01–1.29), so
   its rule carries an explicit caveat.
2. **Locatable operator.** The feature must resolve to a specific sentence or
   word. "Reads too even", "metaphor is inapt", "three examples feel padded" are
   excluded no matter how AI-ish they feel.
3. **Editable without violating information conservation.** Material density
   passes the ratio test in reverse (humans 2.8× more numeric), but "add numbers"
   is fabrication, so only the executable half survives: do not cover a number
   that is already present.

## 5. Results

### Admitted (11)

| # | Feature | Model / Human | *R* |
|---|---|---|---|
| 1 | false-reversal (不是…而是) | 0.73 / 0.22 | 3.4× |
| 2 | dense 顿号 enumeration | 3.21 / 1.78 | 1.8× |
| 3 | adjacent-sentence structural sameness (per 100 ¶) | 9.41 / 4.81 | 2.0× |
| 4 | em-dash | 2.38 / 0.80 | 3.0× |
| 5 | colon abuse — cue phrase / empty runway | 0.29/0.08 · 0.29/0.03 | 3.8× / 9.4× |
| 6 | ordinal subheadings | 0.19 / 0.06 | 3.1× |
| 7 | idealised-role metaphor | 0.018 / 0.002 | 7.3× |
| 8 | abstract phrase covering existing data | numeric density 6.34 / 17.92 | reverse |
| 9 | banned openers (说白了) | 0.025 / 0.008 | 3.2× |
| 10 | five translationese structures | 0.15–0.42 per 1k | 2.6–5.3× |
| 11 | zero-referent paragraph opener (share of non-first ¶) | 0.61% / 0.14% | 4.4× |

Discriminating power concentrates at the **discourse and structural** level, not
the lexical or punctuation level. At a usable frequency, the most robust single
feature is a paragraph opening that evaluates without saying what it evaluates
(4.4×). Idealised-role metaphor scores higher (7.3×) but is rare in absolute terms,
and the study does not rank features by importance.

### Rejected (15)

| Feature | Model / Human | *R* | Note |
|---|---|---|---|
| sentence-length uniformity | CV 0.58 / 0.67 | 0.87× | the 51× claim was a segmentation artefact |
| adjacent-sentence length delta | 21.7 / 21.7 | 1.00× | none |
| paragraph-length uniformity | 0.94 / 1.00 | 0.94× | CV 3.9× came from one 19,335-char unbroken paragraph |
| function words (就/很/了) | 2.93 / 6.45 | 0.45× | direction is "add", unverifiable |
| colloquial connectives | 1.01 / 3.87 | 0.26× | same |
| repeated full nouns | 0.02 / 0.04 | 0.50× | humans repeat more |
| abstract passive | 0.09 per 1k | below threshold | 3.2% vs 4.5%, no difference |
| self-posed Q&A | 0.13 / 0.13 | 1.03× | flipped in three separate measurements |
| question subheadings | 2.7% / max 3.6% | 0.75× | denominator trap |
| questions in body | 0.10 / 1.83 | 0.05× | humans use **17×** more |
| in-sentence parallelism — same-initial two-part (更X、更X scores 0.84×) | 2.35 / 3.87 | 0.61× | humans more; only inter-sentence holds |
| metaphor markers | 0.16 / 0.38 | 0.42× | humans 2.4×; metaphor-as-paragraph 8× |
| abstract noun + concrete verb | 0.001 / 0.001 | 0.70× | both sides almost never |
| nominalised verbs | 0.003 / 0.005 | 0.52× | humans more; only abstract-suffix forms lean AI |
| ordinals in body prose | 0.06 / 0.03 | 2× | absolute volume too low |

### Colon by function

Total colon rate is useless: model 5.30 vs human 3.65 per 1k, but the human
groups split 2.39 / 6.05 — one group exceeds the model. Split by use:

| Use | Model | Human | *R* | Group range | Verdict |
|---|---|---|---|---|---|
| cue phrase (核心是：) | 0.29 | 0.08 | 3.78× | 1.8× | admitted |
| empty runway before list | 0.29 | 0.03 | 9.38× | 1.1× | admitted |
| mid-sentence 总说/分说 | 3.00 | 1.80 | 1.66× | **6.6×** | cannot attribute |
| bold heading + colon | 0.43 | 0.26 | 1.66× | 5.7× | inconsistent |
| introducing an enumeration | 0.87 | 0.62 | 1.40× | 2.9× | insufficient |
| definitional | 1.34 | 0.98 | 1.38× | 2.3× | insufficient |
| quotative | 1.44 | 1.54 | 0.93× | 2.9× | none |

Only the first two are both frequent enough and human-near-zero in every group.
The 总说/分说 colon is a GB/T 15834 usage; given one instance, its authorship is
undecidable.

## 6. Model differences

One feature can differ by two orders of magnitude across models. Do not judge
"the smell of model X" — judge the marker in front of you.

| Feature | Claude | DeepSeek | Gemini | GPT | Kimi |
|---|---|---|---|---|---|
| em-dash | 4.25 | **5.16** | 0.51 | 0.11 | 2.32 |
| cue-phrase colon | 0.38 | **0.43** | 0.22 | 0.25 | 0.32 |
| 不是…而是 | 0.61 | 0.86 | 0.29 | **1.26** | 0.51 |
| ordinal subheadings | **1.00** | 0.69 | 0.22 | 0.73 | 0.82 |
| over-long pre-modifier | 0.64 | **0.65** | 0.48 | 0.06 | 0.22 |
| question subheadings | 0.043 | 0.086 | **0.173** | 0.008 | 0.000 |

GPT's em-dash rate of 0.11 is sometimes used to argue the tell is dead. Claude's
4.25 is more than 5× the human rate, and Claude is common in writing workflows,
so the rule stays — with the note that it is model-dependent.

## 7. Six measurement failures worth remembering

All six shared one structure: the operator was wider than the rule's definition,
and the frequency number was believed before the hits were read.

| First result | Defect | Corrected |
|---|---|---|
| over-long pre-modifier 3.04 | operator counted ordinary sentences | 0.35 |
| coordinating conjunction 0.26 | rule required "twice in one clause", operator counted single occurrences | 0.00 |
| nested 的…的…的 0.25 | operator crossed 顿号, counting normal enumeration | 0.06 |
| cue-phrase colon: no difference | 6,431 hits were headings, lists, dialogue — all explicitly exempt | *R* = 3.8 |
| question subheadings 32× | denominator was chars, not subheadings | no difference |
| metaphor 0.000 | fixed 11-word list; real metaphors used none of the words | *R* = 0.42, direction reversed |

Operating rule: **before trusting a frequency, read 20 hits.** For anything
attached to a structural element (heading, paragraph, list), the denominator must
be the count of that element, never characters.

## 8. Limitations (the real ones)

1. **Human corpus is finite.** Between-group variance is already large (em-dash
   ±100×, function-word density 3×). More data could move conclusions again.
2. **Model side has no matched human control for some features.** High absolute
   frequency on the model side does not imply humans never do it.
3. **Regex approximates form, not meaning.** Semantic judgments — whether a
   question is real, whether examples are padding, whether a metaphor is apt —
   are structurally unreachable. Do not smuggle them in as rules.
4. **Topics not strictly paired.** Model text is one topic batch; human text spans
   years and topics. Some difference may be topic, not authorship.
5. **Numbers expire.** Models converge on human style. GPT went from roughly one
   em-dash per sentence to 0.11 in under a year.
6. **Corpus not redistributed.** Copyright and privacy. Third parties cannot
   verify the numbers; what is reproducible is the segmentation rules,
   denominators, thresholds and operators, all shipped in `scripts/`.

This is a substantive weakness, not a disclaimer. The honest use of the numbers is
"these markers are worth looking at", not "this document is 83% AI".

## 9. Reproducing it on your own corpus

```bash
# sentence level: per-rule hit rates, human vs AI
python3 scripts/compare-human-ai.py --human <dir...> --ai <dir...>

# paragraph level: adjacent-sentence sameness, zero-referent openers
python3 scripts/check-structure.py --human <dir...> --ai <dir...>

# model side only: translationese frequency per structure
python3 scripts/check-translationese.py <dir...>
```

All three read `.md` files from the directories passed, contain no corpus, and do
not label output by directory name (corpus directories often carry source
identity). Regex definitions sit at the top of each script and are meant to be
edited.

**Ratio convention.** The tables in this file use *AI ÷ human*. The scripts print
*human ÷ AI* (reciprocal). A script value of 0.33 means the same thing as a table
value of 3.0×. `scripts/README.md` repeats this warning on purpose.

The verbatim rule text in `rules-zh.md` follows the upstream draft in one place:
rule 2 quotes "0.56" for the 顿号 feature, which is human ÷ AI. The corresponding
AI ÷ human figure is 1.8× (3.21 vs 1.78 per 1k chars). Do not treat the two numbers
as a contradiction; they are reciprocals.

**Workflow for changing a rule:** edit the regex → run on your corpus → read 20
hits → only then look at the frequency → if the rule's wording and the operator
have drifted apart, fix the operator, not the number.

## 10. What the rebuild changed

- The upstream rule set is reproduced byte-for-byte in `rules-zh.md`; nothing was
  added to or removed from its eleven rules. This file is the evidence record, not
  an execution checklist.
- The execution rules were split by **text object** into sibling skills
  (`de-ai-tone` (`references/primitives/lexicon-deflation.md`), `de-ai-tone` (`references/primitives/rhetoric-repair.md`), `de-ai-tone` (`references/primitives/sentence-syntax-repair.md`),
  `de-ai-tone` (`references/primitives/sentence-chain-repair.md`), `de-ai-tone` (`references/primitives/punctuation-discipline.md`),
  `de-ai-tone` (`references/primitives/paragraph-opening-repair.md`), `de-ai-tone` (`references/primitives/heading-and-list-hygiene.md`),
  `stance-and-posture-repair`, `claim-calibration`). Each states which rule it
  owns and links back here for the ratio.
- The upstream corpus study is Chinese-only. Nothing here establishes English
  frequencies. The English pattern material now lives in the object skills and is
  labelled [consensus] / [preference] / [register-dependent] there; Chinese ratios
  are never imported into English rules.
- The upstream genre note ("read the style reference first; it overrides the
  rules") and the precedence order across this library's writing skills are owned
  by `academic-writing-standards` (`references/text-edit-contract.md`).
- Former library material that contradicted these ratios was reclassified or
  removed at the object level; the per-item decisions are recorded in
  `analysis/atomic-rule-inventory.md` in the workspace.
