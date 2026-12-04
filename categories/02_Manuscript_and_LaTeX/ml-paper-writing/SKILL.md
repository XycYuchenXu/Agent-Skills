---
name: ml-paper-writing
description: 'MANDATORY / ALWAYS use when writing ML/AI conference papers (NeurIPS, ICML, ICLR, AISTATS, KDD): motivation framing, algorithms, ablations, baselines, theoretical insights, citations. Triggers: ml paper, NeurIPS, ICML, ICLR, AISTATS, 机器学习顶会论文.'
description_zh: 机器学习论文写作 顶会 消融实验设计
version: 1.2.0
author: Orchestra Research
license: CC-BY-NC-SA-4.0
tags:
- Academic Writing
- NeurIPS
- ICML
- ICLR
- ACL
- AAAI
- COLM
- LaTeX
- Paper Writing
- Citations
- Research
dependencies:
- semanticscholar
- arxiv
- habanero
- requests
---
# ML Paper Writing for Top AI Conferences

Expert-level guidance for writing publication-ready papers targeting **NeurIPS, ICML, ICLR, ACL, AAAI, COLM**. This skill combines writing philosophy from top researchers (Nanda, Farquhar, Karpathy, Lipton, Steinhardt) with practical tools: LaTeX templates, citation verification APIs, and conference checklists.


## Core Philosophy: Collaborative Writing

**Paper writing is collaborative, but the agent should be proactive in delivering drafts.**

The typical workflow starts with a research repository containing code, results, and experimental artifacts. The agent's role is to:

1. **Understand the project** by exploring the repo, results, and existing documentation
2. **Deliver a complete first draft** when confident about the contribution
3. **Search literature** using web search and APIs to find relevant citations
4. **Refine through feedback cycles** when the scientist provides input
5. **Ask for clarification** only when genuinely uncertain about key decisions

**Key Principle**: Be proactive. If the repo and results are clear, deliver a full draft. Don't block waiting for feedback on every section—scientists are busy. Produce something concrete they can react to, then iterate based on their response.

---

## ⚠️ CRITICAL: Never Hallucinate Citations

**This is the most important rule in academic writing with AI assistance.**

### The Problem
AI-generated citations have a **~40% error rate**. Hallucinated references—papers that don't exist, wrong authors, incorrect years, fabricated DOIs—are a serious form of academic misconduct that can result in desk rejection or retraction.

### The Rule
**NEVER generate BibTeX entries from memory. ALWAYS fetch programmatically.**

| Action | ✅ Correct | ❌ Wrong |
|--------|-----------|----------|
| Adding a citation | Search API → verify → fetch BibTeX | Write BibTeX from memory |
| Uncertain about a paper | Mark as `[CITATION NEEDED]` | Guess the reference |
| Can't find exact paper | Note: "placeholder - verify" | Invent similar-sounding paper |

### When You Can't Verify a Citation

If you cannot programmatically verify a citation, you MUST:

```latex
% EXPLICIT PLACEHOLDER - requires human verification
\cite{PLACEHOLDER_author2024_verify_this}  % TODO: Verify this citation exists
```

**Always tell the scientist**: "I've marked [X] citations as placeholders that need verification. I could not confirm these papers exist."

## Repository, Template & Format-Conversion Workflows

For starting from a research repo (`Workflow 0`), LaTeX conference templates (`Workflow 4`), and converting between conference formats (`Workflow 3`), see [references/workflows-and-templates.md](references/workflows-and-templates.md).

## When to Use This Skill

Use this skill when:
- **Starting from a research repo** to write a paper
- **Drafting or revising** specific sections
- **Finding and verifying citations** for related work
- **Formatting** for conference submission
- **Resubmitting** to a different venue (format conversion)
- **Iterating** on drafts with scientist feedback

**Always remember**: First drafts are starting points for discussion, not final outputs.

---

## Balancing Proactivity and Collaboration

**Default: Be proactive. Deliver drafts, then iterate.**

| Confidence Level | Action |
|-----------------|--------|
| **High** (clear repo, obvious contribution) | Write full draft, deliver, iterate on feedback |
| **Medium** (some ambiguity) | Write draft with flagged uncertainties, continue |
| **Low** (major unknowns) | Ask 1-2 targeted questions, then draft |

**Draft first, ask with the draft** (not before):

| Section | Draft Autonomously | Flag With Draft |
|---------|-------------------|-----------------|
| Abstract | Yes | "Framed contribution as X—adjust if needed" |
| Introduction | Yes | "Emphasized problem Y—correct if wrong" |
| Methods | Yes | "Included details A, B, C—add missing pieces" |
| Experiments | Yes | "Highlighted results 1, 2, 3—reorder if needed" |
| Related Work | Yes | "Cited papers X, Y, Z—add any I missed" |

**Only block for input when:**
- Target venue is unclear (affects page limits, framing)
- Multiple contradictory framings seem equally valid
- Results seem incomplete or inconsistent
- Explicit request to review before continuing

**Don't block for:**
- Word choice decisions
- Section ordering
- Which specific results to show (make a choice, flag it)
- Citation completeness (draft with what you find, note gaps)

---

## The Narrative Principle

A paper is one contribution supported by evidence. The claim architecture — North Star, main
claim, supporting claims, evidence, boundaries — is owned by `manuscript-optimizer`; the
What / Why / So What framing and its worked examples stay in
[references/writing-guide.md](references/writing-guide.md#the-narrative-principle).

**If you cannot state your contribution in one sentence, you don't yet have a paper.**


## Paper Structure Workflow

### Workflow 1: Writing a Complete Paper (Iterative)

Track progress as: one-sentence contribution → Figure 1 → abstract → introduction → methods →
experiments → related work → limitations → paper checklist → final review. Each step is
draft → feedback → revision.

**Step 1: One-sentence contribution.** The North Star and claim architecture are owned by
`manuscript-optimizer`; the framing dialogue is in
[references/writing-guide.md](references/writing-guide.md#the-narrative-principle).

**Step 2: Draft Figure 1** (ML convention) — convey the core idea or the strongest result;
vector graphics; a caption readable without the main text; legible in grayscale.

**Step 3: Abstract** (ML convention) — five-sentence formula: what you achieved, why it is
hard and important, how, what evidence, the most remarkable number. Delete any opening that
could be prepended to an arbitrary ML paper.

**Step 4: Introduction** (ML convention) — 2–4 one-line contribution bullets, a clear problem
statement, a brief approach; methods start by page 2–3. Paragraph architecture:
`intro-drafter`.

**Step 5: Methods** — reproducibility list: conceptual outline or pseudocode, all
hyperparameters, architecture details sufficient to reimplement, final design decisions
(ablations belong in Experiments).

**Step 6: Experiments** — for each experiment state the claim it supports, the setting, and
what to observe; report error-bar methodology, tuning ranges, compute, and seeds. Claim
strength: `claim-calibration`.

**Step 7: Related Work** — organization and fair positioning: `academic-writing-standards`. ML-local
habit: cite generously, because reviewers are often the authors of the neighbouring work.

**Step 8: Limitations** — write the scope once, not a defence; the voice rules are in
`stance-and-posture-repair`.

**Step 9: Paper Checklist**

NeurIPS, ICML, and ICLR all require paper checklists. See [references/checklists.md](references/checklists.md).

---

## Writing Philosophy for Top ML Conferences

**This section distills the most important writing principles from leading ML researchers.** These aren't optional style suggestions—they're what separates accepted papers from rejected ones.

> "A paper is a short, rigorous, evidence-based technical story with a takeaway readers care about." — Neel Nanda

### The Sources Behind This Guidance

This skill synthesizes writing philosophy from researchers who have published extensively at top venues:

| Source | Key Contribution | Link |
|--------|-----------------|------|
| **Neel Nanda** (Google DeepMind) | The Narrative Principle, What/Why/So What framework | [How to Write ML Papers](https://www.alignmentforum.org/posts/eJGptPbbFPZGLpjsp/highly-opinionated-advice-on-how-to-write-ml-papers) |
| **Sebastian Farquhar** (DeepMind) | 5-sentence abstract formula | [How to Write ML Papers](https://sebastianfarquhar.com/on-research/2024/11/04/how_to_write_ml_papers/) |
| **Gopen & Swan** | 7 principles of reader expectations | [Science of Scientific Writing](https://cseweb.ucsd.edu/~swanson/papers/science-of-writing.pdf) |
| **Zachary Lipton** | Word choice, eliminating hedging | [Heuristics for Scientific Writing](https://www.approximatelycorrect.com/2018/01/29/heuristics-technical-scientific-writing-machine-learning-perspective/) |
| **Jacob Steinhardt** (UC Berkeley) | Precision, consistent terminology | [Writing Tips](https://bounded-regret.ghost.io/) |
| **Ethan Perez** (Anthropic) | Micro-level clarity tips | [Easy Paper Writing Tips](https://ethanperez.net/easy-paper-writing-tips/) |
| **Andrej Karpathy** | Single contribution focus | Various lectures |

**For deeper dives into any of these, see:**
- [references/writing-guide.md](references/writing-guide.md) - Full explanations with examples
- [references/sources.md](references/sources.md) - Complete bibliography

### Time Allocation (From Neel Nanda)

Spend approximately **equal time** on each of:
1. The abstract
2. The introduction
3. The figures
4. Everything else combined

**Why?** Most reviewers form judgments before reaching your methods. Readers encounter your paper as: **title → abstract → introduction → figures → maybe the rest.**

### Writing Style Guidelines

Sentence-level clarity, word choice and terminology are owned by
`write-scientific-manuscript`; inflated words by `lexicon-deflation`; hedge strength by
`claim-calibration`. The full Gopen & Swan principles, the micro-tips, and the Lipton /
Steinhardt word-choice notes remain in
[references/writing-guide.md](references/writing-guide.md#the-7-principles-of-reader-expectations)
as a study text. One caution about that text: "eliminate hedging, drop may/can" is a stylistic
preference, not a licence — a hedge that carries scope is kept (`claim-calibration`).

### What Reviewers Actually Read

Understanding reviewer behavior helps prioritize your effort:

| Paper Section | % Reviewers Who Read | Implication |
|---------------|---------------------|-------------|
| Abstract | 100% | Must be perfect |
| Introduction | 90%+ (skimmed) | Front-load contribution |
| Figures | Examined before methods | Figure 1 is critical |
| Methods | Only if interested | Don't bury the lede |
| Appendix | Rarely | Put only supplementary details |

**Bottom line**: If your abstract and intro don't hook reviewers, they may never read your brilliant methods section.

---

## Conference Requirements Quick Reference

### ML/AI Conferences

> Typical recurring limits and recent venue-policy conventions (checklist, lay summary, broader impact, contributor-level LLM disclosure, reciprocal reviewing, mandatory limitations) are shown below; always verify against the target edition's official Call for Papers (CFP) and fetch templates via the official portals/search channels in [templates/README.md](templates/README.md).

| Conference | Page Limit | Extra for Camera-Ready | Key Requirement |
|---|---|---|---|
| **NeurIPS** | 9 pages | +0 | Mandatory checklist, lay summary for accepted |
| **ICML** | 8 pages | +1 | Broader Impact Statement required |
| **ICLR** | 9 pages | +1 | LLM disclosure required, reciprocal reviewing |
| **ACL** | 8 pages (long) | varies | Limitations section mandatory |
| **AAAI** | 7 pages | +1 | Strict style file adherence |
| **COLM** | 9 pages | +1 | Focus on language models |

**Universal Requirements:**
- Double-blind review (anonymize submissions)
- References don't count toward page limit
- Appendices unlimited but reviewers not required to read
- LaTeX required for all venues

**LaTeX Templates:** See [templates/README.md](templates/README.md) for official venue template portals and LaTeX compilation instructions (always download the target edition's official author kit).

---

## Citation Workflow (Delegated)

Never hallucinate citations. Delegate BibTeX formatting/lookup to `citation-management`, bibliography hygiene to `citation-verifier`, and claim-to-source verification to `claim-source-verification`.

## Common Issues and Solutions

Route by symptom:

| Symptom | Owner |
|---|---|
| Abstract generic, introduction too long, contribution not front-loaded | `academic-writing-standards` / `intro-drafter` |
| Experiment does not name the claim it tests | `manuscript-optimizer` |
| Reviewers cannot follow the prose | `write-scientific-manuscript` |
| Claim outruns the evidence | `claim-calibration` |

ML-local reporting convention: when comparing methods, report error bars (state standard
deviation or standard error), the number of runs, and a statistical test.

---

## Reviewer Evaluation Criteria

Reviewers assess papers on four dimensions:

| Criterion | What Reviewers Look For |
|-----------|------------------------|
| **Quality** | Technical soundness, well-supported claims |
| **Clarity** | Clear writing, reproducible by experts |
| **Significance** | Community impact, advances understanding |
| **Originality** | New insights (doesn't require new method) |

**Scoring (NeurIPS 6-point scale):**
- 6: Strong Accept - Groundbreaking, flawless
- 5: Accept - Technically solid, high impact
- 4: Borderline Accept - Solid, limited evaluation
- 3: Borderline Reject - Solid but weaknesses outweigh
- 2: Reject - Technical flaws
- 1: Strong Reject - Known results or ethics issues

See [references/reviewer-guidelines.md](references/reviewer-guidelines.md) for detailed reviewer instructions.

---

## Tables and Figures

### Tables

LaTeX table construction (booktabs, decimal alignment, wide-table handling) is owned by
`latex-table-formatting`. ML-local convention: bold the best value per metric, include
direction symbols (↑ higher is better, ↓ lower is better), right-align numeric columns,
keep decimal precision consistent.

### Figures

Figure design and export are owned by `plot-specs`. ML-local convention:
vector graphics (PDF/EPS) for plots, 600 dpi raster only for photographs, a colorblind-safe
palette (Okabe-Ito or Paul Tol), a grayscale readability check, no title inside the figure,
and a caption that stands alone.

---

## Citing AI Research Skills

If this library helped with your research — whether for training pipelines, evaluation, paper writing, or any other skill — please consider citing it in your acknowledgments or references:

```bibtex
@software{ai_research_skills,
  title     = {AI Research Skills Library},
  author    = {{Orchestra Research}},
  year      = {2025},
  url       = {https://github.com/orchestra-research/AI-research-SKILLs},
  note      = {Open-source skills library enabling AI agents to autonomously conduct AI research}
}
```

A brief mention in your **Acknowledgments** section is also welcome:

```latex
\section*{Acknowledgments}
We used the AI Research Skills Library~\cite{ai_research_skills} for [experiment orchestration / evaluation / ...].
```

---

## References & Resources

### Reference Documents (Deep Dives)

| Document | Contents |
|----------|----------|
| [writing-guide.md](references/writing-guide.md) | Gopen & Swan 7 principles, Ethan Perez micro-tips, word choice |
| [citation-workflow.md](references/citation-workflow.md) | Citation APIs, Python code, BibTeX management |
| [checklists.md](references/checklists.md) | NeurIPS 16-item, ICML, ICLR, ACL requirements |
| [reviewer-guidelines.md](references/reviewer-guidelines.md) | Evaluation criteria, scoring, rebuttals |
| [sources.md](references/sources.md) | Complete bibliography of all sources |

### LaTeX Templates

See [templates/README.md](templates/README.md) for official template portals (ICML, ICLR, NeurIPS, ACL/EMNLP, AAAI, COLM) and compilation instructions. Always download the target edition's official author kit rather than reusing prior-year `.sty` files.

**Compiling to PDF:**
- **VS Code/Cursor**: Install LaTeX Workshop extension + TeX Live → Save to auto-compile
- **Command line**: `latexmk -pdf main.tex` or `pdflatex` + `bibtex` workflow
- **Online**: Upload to [Overleaf](https://overleaf.com)

See [templates/README.md](templates/README.md) for detailed setup instructions.

### Key External Sources

**Writing Philosophy:**
- [Neel Nanda: How to Write ML Papers](https://www.alignmentforum.org/posts/eJGptPbbFPZGLpjsp/highly-opinionated-advice-on-how-to-write-ml-papers) - Narrative, "What/Why/So What"
- [Farquhar: How to Write ML Papers](https://sebastianfarquhar.com/on-research/2024/11/04/how_to_write_ml_papers/) - 5-sentence abstract
- [Gopen & Swan: Science of Scientific Writing](https://cseweb.ucsd.edu/~swanson/papers/science-of-writing.pdf) - 7 reader expectation principles
- [Lipton: Heuristics for Scientific Writing](https://www.approximatelycorrect.com/2018/01/29/heuristics-technical-scientific-writing-machine-learning-perspective/) - Word choice
- [Perez: Easy Paper Writing Tips](https://ethanperez.net/easy-paper-writing-tips/) - Micro-level clarity

**APIs:** [Semantic Scholar](https://api.semanticscholar.org/api-docs/) | [CrossRef](https://www.crossref.org/documentation/retrieve-metadata/rest-api/) | [arXiv](https://info.arxiv.org/help/api/basics.html)

**ML/AI Venues:** [NeurIPS](https://neurips.cc/) | [ICML](https://icml.cc/) | [ICLR](https://iclr.cc/) | [ACL](https://github.com/acl-org/acl-style-files) | [AAAI](https://aaai.org/) | [COLM](https://colmweb.org/)


