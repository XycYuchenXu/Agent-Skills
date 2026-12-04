---
name: latex-math-notation-standards
description: 'MANDATORY / ALWAYS use when writing, formatting, or auditing mathematical notation, equations, inline math, matrices, bold vs italic typography in LaTeX or manuscripts. Triggers: math notation, 数学公式排版, 数学符号规范, 矩阵符号.'
description_zh: 数学公式 公式排版 定理证明 数学符号 矩阵 推演 公式编号 数学表示 数学
license: CC-BY-NC-SA-4.0
---
# LaTeX Math and Notation Standards

Use this skill when composing, editing, or standardizing mathematical formulas, notation systems, equation environments, and theoretical typography in LaTeX manuscripts. This skill ensures visual cleanliness, consistent mathematical language, disciplined labelling, and minimal vertical distortion of paragraph lines.

---

## 1. Equation Labelling and Display Rules

- **Selective Labelling Discipline**:
  - Label a display equation **ONLY** if:
    1. It is explicitly referenced elsewhere in the text (e.g., via `\eqref{...}`); or
    2. It represents a central theoretical contribution, core model definition, or key theorem conclusion that readers or future authors will need to cite.
  - Do **NOT** over-label routine derivations, intermediate substitutions, or unreferenced display expressions.
- **Unnumbered Displays**:
  - Use `\[ ... \]` or `\begin{equation*} ... \end{equation*}` for unreferenced, nonessential display equations.
  - Never leave dangling unused labels (e.g., `\label{eq:step3}` that is never cited).
- **Display vs. Inline Selection**:
  - Prefer inline math for short, simple, or low-importance expressions when paragraph legibility is preserved.
  - Keep math displayed (via `\[ ... \]` or `equation`) when converting to inline would harm readability, such as for:
    - Long formulas exceeding half a line width;
    - Aligned multi-equation systems or derivations;
    - Formulas with large operators, piecewise definitions, matrices, or case distinctions;
    - Standalone foundational definitions or principal estimators.
- **Source Compactness**:
  - Avoid gratuitous linebreaks within display-equation environments unless necessary for alignment (e.g., `&` in `align`) or clean logical grouping.

---

## 2. Inline Math Typography and Vertical Hygiene

Inline math must integrate smoothly into narrative text without stretching line height, disrupting leading, or creating visually uneven paragraphs.

- **Fractions**:
  - Prefer slashed forms such as `a/b` or `(a + b)/c` over `\frac{a}{b}` in inline math whenever mathematically clear.
  - Reserve `\frac{...}{...}` for display equations or complex nested terms where a slash would cause grouping ambiguity.
- **Roots and Exponents**:
  - Prefer fractional exponents `x^{1/2}` or `x^{0.5}` over `\sqrt{x}` in inline prose when visually acceptable.
  - Avoid tall radical symbols that expand line spacing.
- **Accents (Strict Avoidance of Wide Accents)**:
  - **Strictly avoid wide accents** such as `\widehat`, `\widetilde`, and similar sprawling or tall variants. Always use standard, compact accents such as `\hat{x}`, `\tilde{x}`, and `\bar{x}`.
  - **Zero exceptions**: There are **no exceptions** to this rule (including multi-character expressions, estimators, vectors, or matrices) **unless explicitly and specifically requested by the user**.
- **Operators and Limits**:
  - In inline math, avoid operators with stacked limits (e.g., avoid `\sum\limits_{i=1}^n` or `\lim\limits_{x \to 0}`). Use the default side-subscript form (`\sum_{i=1}^n`) or move the equation to display math.
- **Inline Delimiters**:
  - **Always use `$...$` for inline math**.
  - **Do NOT use `\(...\)`** for inline math in manuscript source.

---

## 3. Notation Consistency, Operators, and Environments

- **Operators and Functions**:
  - Use `\operatorname{name}` or `\DeclareMathOperator` for multi-letter mathematical operators (e.g., `\operatorname{Var}`, `\operatorname{Cov}`, `\operatorname{diag}`, `\operatorname{tr}`, `\operatorname{argmin}`, `\operatorname{argmax}`).
  - Never write operators in raw math italics (e.g., do not write `$Var(X)$`; write `$\operatorname{Var}(X)$`).
- **Definitions and Equality**:
  - Distinguish definitions from equality. Use explicit definition symbols (e.g., `:=` or `\coloneqq` via `mathtools`) consistently.
- **Multi-Line Environments**:
  - Use `\begin{align} ... \end{align}` (or `align*`) when aligning multiple distinct equations with separate meanings or labels.
  - Use `\begin{equation} \begin{split} ... \end{split} \end{equation}` when a single long equation or derivation is split across multiple lines, so that it receives only one unified equation number.
  - Use `\begin{gather} ... \end{gather}` for multiple displays centered without alignment points.
- **Punctuation in Math Displays**:
  - Punctuate display equations as integral parts of the surrounding sentence. End the display with a comma (`,`) if the sentence continues, or a period (`.`) if the sentence terminates at the equation.

---

## 4. Post-Revision Mathematical Checklist

After editing mathematical sections, verify:
1. **Labelling Discipline**: Are unreferenced equations unnumbered (`\[ ... \]` or `equation*`), with labels reserved only for cited or principal results?
2. **Inline Delimiters**: Are all inline expressions enclosed in `$...$` (no `\(...\)`)?
3. **Vertical Hygiene & Accents**: Are inline fractions slashed (`a/b`), exponents used instead of tall radicals where appropriate, and wide accents (`\widehat`, `\widetilde`) strictly avoided in favor of compact forms (`\hat`, `\tilde`, `\bar`) with zero exceptions unless explicitly requested by the user?
4. **Operator Typography**: Are operators formatted with `\operatorname{...}` rather than italic letters?
5. **Display Punctuation**: Do display equations conclude with appropriate periods or commas according to sentence grammar?
6. **Multi-line Environments**: Is `split` used for single equations spanning lines, and `align` used for distinct relations?
