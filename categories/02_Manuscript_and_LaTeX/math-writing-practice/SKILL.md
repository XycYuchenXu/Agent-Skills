---
name: math-writing-practice
description: 'MANDATORY / ALWAYS use when composing or checking mathematical prose, equations, proofs, and Cref/eqref references in LaTeX manuscripts: display vs inline rules, theorem hygiene. Triggers: math writing, cref, eqref, 数学写作规范, 公式引用, 定理证明环境.'
description_zh: 数学公式引用 定理环境 公式排版 证明编写 数学写作规范
allowed-tools: Read Write Edit Grep Glob Bash
license: CC-BY-NC-SA-4.0
---
# Math Writing Practice

Standards for mathematical prose in LaTeX manuscripts: `\Cref`/`\eqref` cross-referencing, selective equation numbering/labelling, `$...$` inline delimiters, and theorem/proof discourse structure. For visual symbol/matrix typography and inline vertical-height hygiene, see `latex-math-notation-standards`.

## Reference Rules

* Refer to labelled environments with `\Cref{label}`. This includes theorems, lemmas, propositions, assumptions, definitions, examples, algorithms, figures, tables, sections, and appendices.
* Refer to labelled equations with `\eqref{label}`.
* Avoid plain forms such as `Theorem~\ref{label}`, `Figure \ref{label}`, `Section~\ref{label}`, `Equation~\ref{label}`, and `Eq. (\ref{label})` unless the surrounding project explicitly defines a different convention.
* Do not invent labels. Reuse existing labels when they are present; add new labels only for equations or environments that are actually referenced or are central results.

## Equation Rules

* Label display equations selectively. Label an equation only when it is explicitly referenced elsewhere or is a main result, key definition, or core model.
* Avoid over-labelling routine display equations. Use `\[ ... \]` or `\begin{equation*} ... \end{equation*}` for unreferenced nonessential displays.
* Prefer inline math for short, low-importance expressions when readability is not harmed.
* Use `$...$` for inline math. Do not use `\(...\)` for inline math in manuscript edits.
* Keep display equations displayed when converting to inline would make the text hard to read, such as for long formulas, aligned systems, multi-line derivations, or important standalone results.
* Avoid unnecessary linebreaks within a paragraph or inside display-equation environments. Keep LaTeX source compact unless a linebreak improves structure, alignment, or readability.

## Inline Math

Inline math should not stretch line height or make prose visually uneven.

* Prefer `a/b` over `\frac{a}{b}` in inline math when mathematically clear.
* Prefer `x^{1/2}` or `x^{0.5}` over `\sqrt{x}` in inline math when acceptable.
* Prefer compact accents such as `\hat{x}` over taller forms such as `\widehat{x}` unless the wider accent is necessary.
* Avoid inline operators with tall limit placements. Move them to display math or rewrite compactly.

## Theoretical Results

* State theorem-like results with assumptions first, followed immediately by the conclusions.
* Keep statements concise and focused on the reusable result.
* Move derivations, explanatory prose, and intermediate steps into the proof.
* Leave intermediate claims in the statement only when their notation or sub-results are reused later or are essential to understanding the result.

## Post-Revision Check (Math)

After editing mathematical content, verify:

1. References to labelled environments use `\Cref{...}` and labelled equations use `\eqref{...}`.
2. New or retained equation labels are justified by references or importance.
3. Inline math uses `$...$` and avoids unnecessarily tall constructs.
4. Theorem-like statements are concise, assumption-first, and not carrying proof material.
