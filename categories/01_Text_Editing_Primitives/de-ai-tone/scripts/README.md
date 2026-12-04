# Measurement scripts

Three dependency-free Python 3 scripts. They read `.md` files from the directories
you pass, contain no corpus, and do not label output by directory name (corpus
folders often carry source identity).

They exist so a rule can be re-derived on your own corpus instead of believed.
They are **not** an AI detector: they report frequencies of locatable markers, and
a frequency describes a corpus, not a document.

## Ratio convention — read this first

The published tables in `../references/research-method.md` use
**AI ÷ human** (so 3.0× means AI uses it three times as often).

`compare-human-ai.py` and `check-structure.py` print
**human ÷ AI** (so 0.33 means AI uses it three times as often, and the script
labels it "AI 明显更多"). The two conventions are reciprocal. Do not compare a
script number directly against a published ratio — invert one of them first.

## 1. `compare-human-ai.py` — sentence level

```bash
python3 scripts/compare-human-ai.py --human <dir...> --ai <dir...>
```

Per rule: human rate, AI rate (per 1k Chinese chars), human÷AI ratio, a stability
note, and a plain-language verdict. Rows prefixed `(已删)` are retained
deliberately: they are the rejected features, kept so the rejection can be
re-measured rather than taken on faith.

## 2. `check-structure.py` — paragraph level

```bash
python3 scripts/check-structure.py --human <dir...> --ai <dir...>
```

Four paragraph-level indicators per 100 paragraphs: adjacent two-sentence
structural sameness, adjacent three-sentence sameness, zero-referent comment
openers as a share of non-first paragraphs, and metaphor openers as a control.
The denominator is paragraphs, not characters — for structural elements, the
denominator must be the count of that element.

## 3. `check-translationese.py` — model side only

```bash
python3 scripts/check-translationese.py <dir...>
```

Frequency per 1k chars for every translationese candidate, plus four `[基准]`
lines for rules already known to discriminate. The baseline gives the inclusion
threshold on the same corpus: a candidate below the baseline's own rate cannot
be a usable detector feature, however translated it sounds.

## Smoke test

```bash
cd <this skill dir>
python3 scripts/compare-human-ai.py --human scripts/fixtures/human --ai scripts/fixtures/ai
python3 scripts/check-structure.py  --human scripts/fixtures/human --ai scripts/fixtures/ai
python3 scripts/check-translationese.py scripts/fixtures/ai
```

`scripts/fixtures/` is a **synthetic two-file pair written to exercise the code
paths**, not evidence. Expected direction: the AI side hits 翻案腔, 破折号,
提示性冒号 and 意味着 in `compare-human-ai.py`; 段首零主语评论 in
`check-structure.py`; and the `[基准]` lines in `check-translationese.py` — while
the human side does not. If it does not, the scripts are broken, not the rules.

**Two known script artefacts, inherited from upstream and left unedited:**

- The printed rule labels use an older numbering. Map them as follows:
  `2 翻案腔` = rule 1; `9 动词名词化` = rule 8; `11 这意味着` = rule 10e;
  `11 过长前置定语` = rule 10a. Trust the label text, not the number.
- A 0/0 row prints `∞` and the verdict "人类明显更多 → 方向是补". That is a
division artefact on two empty counters, not a finding. Rows that matter have a
non-zero denominator on at least one side.
- 起手式 (说白了 / 说穿了 / 先说结论) is **not** a standalone rule in
  `compare-human-ai.py`; only its colon-bearing variants are folded into the
  cue-phrase-colon regex. Do not expect a 起手式 row.

## Editing a rule

1. Change the regex at the top of the script.
2. Run it on your corpus.
3. **Read 20 hits before looking at any frequency.**
4. Only then compare frequencies.
5. If the rule's wording and the operator have drifted apart, fix the operator,
   not the number.

Every one of the study's six measurement failures came from step 3 being skipped
or done after the number was already believed. For structural indicators (heading,
paragraph, list), the denominator must be the count of that element, never
characters.

## What these scripts cannot do

- Judge whether a metaphor is apt, whether three examples are padding, or whether
  a question is a real question.
- Say whether a document was AI-generated.
- Reproduce the published ratios without the original corpus, which is not
  redistributed (copyright, privacy). What is reproducible is the segmentation,
  the denominators, the thresholds and the operators.
