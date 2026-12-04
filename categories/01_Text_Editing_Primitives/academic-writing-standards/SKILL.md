---
name: academic-writing-standards
description: 'MANDATORY / ALWAYS use when drafting, revising, polishing, reviewing, or critiquing academic manuscripts, papers, reports, or rebuttals. Enforces claim calibration, academic tone, default English/LaTeX deliverables. Triggers: 学术写作规范, 论文撰写修改, 润色评价.'
description_zh: 论文撰写 论文修改 文稿评价 论文润色 学术写作规范 批改论文 审阅文稿 措辞优化 降重改写 论文降重 论文评估 评审意见修改
allowed-tools: Read Write Edit Grep Glob Bash
license: CC-BY-NC-SA-4.0
---
# Academic Writing Standards

General standards for academic and scientific prose. These rules apply to any output format (LaTeX, Markdown, Word, plain text) and concern wording, structure, and argumentation rather than source-specific mechanics.

## Prose Posture and Sentence-Level Style

The prose primitives are separate skills, split by **text object**. Do not
restate their rules here; load the one that owns the object being edited.

- **`stance-and-posture-repair`** — authorial posture: audit voice, defensive
  voice, self-critical voice, commentary, developer voice, commitment voice.
- **`claim-calibration`** — claim strength against evidence: hedge once,
  overclaim, scope and limitation placement.
- **`punctuation-discipline`** — em-dash budget, colon and semicolon use,
  enumeration commas, emphasis marks.
- **`sentence-chain-repair`** / **`paragraph-opening-repair`** — sentence
  adjacency and paragraph openers.
- **`text-edit-contract`** — what any edit may and may not change.

Order for a full revision pass: structure (`manuscript-optimizer`) → prose
(`write-scientific-manuscript`) → posture (`stance-and-posture-repair`) → claim
calibration (`claim-calibration`) → object primitives → punctuation
(`punctuation-discipline`) → venue style.

## Deliverable Format and Language Defaults

These are the **defaults**. Apply them whenever producing a formal deliverable, and follow an explicit user instruction instead whenever one is given.

* **Formal deliverables are written in English by default.** A manuscript, paper, report, grant section, abstract, thesis chapter, rebuttal, referee response, poster, or any other formal artifact is drafted in English unless the user specifies another language or the target venue requires one.
* **Formal deliverables are authored in LaTeX by default.** Manuscripts and other formal documents are produced as LaTeX source (`.tex`) with a compile path, not as a Word file or a Markdown document that would later need converting. Venue-provided templates take precedence over this default when they exist.
* **Markdown is the format for working material, not for formal deliverables.** Notes, working logs, scratch analyses, meeting records, TODOs, exploration write-ups, and internal documentation are naturally Markdown.
* **Working material may be written in Chinese when that is more convenient.** For notes, records, and intermediate reasoning there is no language requirement; use whichever language the user is working in, or whichever makes the material faster to write and easier to reread. Do not translate working notes into English for appearance.
* **Keep the boundary visible.** When a formal deliverable is derived from Chinese working notes, the deliverable itself is still English and LaTeX. Do not let the language or format of the notes leak into the finished artifact.
* **State the convention when it matters.** If a deliverable could plausibly take more than one form, name the choice you made (language, format, location) rather than silently picking one. If the user asks for a formal deliverable in Markdown or in Chinese, follow that instruction — these are defaults, not restrictions.

This affects `content-consolidation` and `project-organization` decisions as well: notes and the deliverable they feed are different artifacts and should not be filed or merged as though they were the same thing.

## Editing Scope

The binding boundaries for any edit live in `text-edit-contract`. The academic
defaults are:

* Do not freely draft, add, or rewrite content unless the user explicitly asks for new writing or identifies existing content that must be modified.
* Keep edits bounded to the requested text, requested operation, and necessary local consistency fixes.
* Avoid adding sentences or paragraphs that read like AI conversation, filler, meta-commentary, or low-information explanation. Do not add repetitive descriptive prose that does not advance the manuscript's argument, definition, proof, result, or transition.
* Avoid adding unsolicited caveats, disclaimers, or hedging that merely protects the prose from hypothetical objections without changing the scientifically justified scope of the claim.
* When asked to copy from a source, paste the same content first, then make only the minimum context-required replacements.
* When asked to reference, imitate, or model text on another article, preserve the source structure and wording as closely as the task permits; then make the smallest necessary substitutions, such as symbols, notation, object names, assumptions, or conclusion-specific terms.
* For copied or imitated mathematical conclusions, change only what is needed for correctness in the current context.

## Scientific Claims and Non-Defensive Writing

The canonical owner is `claim-calibration`; posture is
`stance-and-posture-repair`. What follows is the academic-local view of the same
policy.

Write scientific claims at the strongest level justified by the manuscript's assumptions, theory, evidence, and stated scope. Accuracy requires appropriate qualification, but qualification should not become defensive writing.

* **Calibrate Claim Strength Accurately:** Avoid both overclaiming and systematic underclaiming. Claim strength must match the maximum level directly justified by evidence and stated scope. Necessary qualification is rigor; unnecessary qualification is defensive writing.
* **Do Not Add Defensive Caveats by Default:** Avoid inserting unsolicited disclaimers, limitations, or self-protective qualifications merely to make a statement appear safer. Do not routinely append phrases such as does not guarantee, should not be interpreted as, may not necessarily, cannot establish, or similar caveats unless the distinction is scientifically material in that location.
* **Criteria for Retaining Caveats:** A caveat or limitation is justified and should be retained ONLY if it satisfies at least one of the following:
  * Alters the applicable scope of a theorem, result, or estimand;
  * Alters formal identification or causal interpretation;
  * Alters inferential validity or statistical assumptions;
  * Alters the empirical evidence level;
  * Prevents readers from mistaking descriptive evidence for formal inference;
  * Prevents a conditional result from being misinterpreted as unconditional.

  Conversely, do not append boilerplate caveats expressing generic truisms (e.g., "reality is more complex", "does not guarantee all possible scenarios", "other mechanisms could exist", "future work is needed") when they do not alter the mathematical or statistical meaning of the current claim.
* **State Established Results Directly:** When a theorem, derivation, simulation, or empirical analysis supports a conclusion within its stated conditions, state that conclusion clearly. Do not weaken an established result with unnecessary modal language such as may, might, could potentially, or appears to.
* **Keep Qualifications Proportional and Local:** Include limitations when they change the interpretation, validity, scope, or use of a result. Place them where they are relevant rather than repeating them throughout the manuscript. Do not allow a secondary caveat to dominate the presentation of the primary result.
* **Distinguish Scope from Retraction:** Conditions, assumptions, and inferential scope define where a claim applies; they do not require the prose to retreat from the claim itself. For example, if a result holds under stated assumptions, present the result affirmatively under those assumptions rather than repeatedly emphasizing what is not guaranteed outside them.
* **Permit Strong Synthesis When Supported:** When several established results jointly imply a broader methodological, theoretical, or empirical conclusion, summarize that conclusion explicitly. Authors should identify meaningful contributions, consequences, and selling points rather than leaving the reader to infer them.
* **Make Claims as Strong as the Evidence Allows, Not Stronger or Weaker:** Use stronger verbs such as establishes, shows, demonstrates, identifies, characterizes, or provides when the manuscript directly supports them. Use weaker formulations such as suggests, is consistent with, or provides evidence for only when the evidence is genuinely indirect, partial, descriptive, or non-identifying.
* **Do Not Use Limitations as Patches for Unclear Reasoning:** If a sentence seems risky because its scientific target is unclear, first clarify the estimand, assumptions, comparison, or scope. Do not repair an imprecise claim by surrounding it with multiple disclaimers.
* **Preserve the Manuscript's Argumentative Priority:** Lead with the main scientific result or implication. Necessary qualifications should refine that result, not obscure it. In introductions, result summaries, discussions, abstracts, and conclusions, make the contribution visible before discussing residual limitations.

## Prose Style: Punctuation and Connectives

Punctuation is owned by `punctuation-discipline`; load it rather than applying a
regex pass. Two academic-specific notes belong here. Avoid overusing colons (`:`)
and semicolons (`;`) to join clauses, but never perform mechanical or regex-based
global replacements.

* **Connectives over Punctuation Splices:** In narrative prose, prefer subordinating conjunctions and transitional phrases (e.g., because, while, hence, on the other hand, including, such as, for instance) over bare semicolons or colon explanations.
  * Example: Rather than "need not have a centred population score at the true parameter: the usual full-band orthogonality can fail...", prefer "need not have a centred population score at the true parameter because the usual full-band orthogonality can fail...".
* **Target Patterns in Prose Reviews:**
  * `sentence: explanation` (replace with causal or explanatory connectives like because, since, or as).
  * Two full independent clauses joined by a bare semicolon (`;`) (replace with appropriate connectives or split into distinct sentences).
  * Redundant chaining such as hence ... therefore.
  * Unnecessary colon-based inline enumerations (prefer such as, including, or namely).
* **Preserve Legitimate Colons (Do Not Remove):**
  * Introducing conditions/assumptions in theorem-like environments (e.g., assumptions, lemmas, theorems).
  * Explicit lead-in formulas such as "The reasons are as follows:".
  * Compact labels/notes in table or figure captions.
  * Mathematical definitions (e.g., `A := B`, definition blocks).
* **No Regex Replacement:** Every punctuation adjustment must be evaluated semantically in context, not replaced mechanically.

## Post-Revision Check (Prose)

After revising academic text, verify:

1. Claims are neither overstated nor unnecessarily weakened; remove defensive caveats or hedging that do not materially change the scientific scope or interpretation.
2. Prose sentences do not overuse colons or semicolons; bare splices are replaced by natural connectives while legitimate colons (theorems/assumptions, definitions, captions, lead-ins) are preserved.
3. Edits do not add unrequested content, filler, AI-like explanatory language, or avoidable rewrites.
4. Copied or imitation-based text stays as close as possible to the source, with only necessary context substitutions.
