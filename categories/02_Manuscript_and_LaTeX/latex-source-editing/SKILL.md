---
name: latex-source-editing
description: 'LaTeX排版/编译错误/交叉引用/公式表格 .tex debugging, math, booktabs · 数学符号/向量粗体/三线表'
allowed-tools: Read Write Edit Grep Glob Bash
license: CC-BY-NC-SA-4.0
---
# LaTeX Source Editing

**适用范围** 排版 修改 编写 报错 编译错误 交叉引用 论文排版 宏包

细分任务按需选读（下文的适用条件优先）　[数学符号/向量粗体](references/math-notation-standards.md) · [三线表](references/table-formatting.md)

Mechanics for editing `.tex` source files. This skill covers source-level discipline that does not belong to content standards (math or prose) but to the LaTeX format itself.

## Bundled Reference Modules

| Scope | Guide |
|---|---|
| Mathematical notation, operators, delimiters, theorem formatting | [references/math-notation-standards.md](references/math-notation-standards.md) |
| Academic LaTeX tables (`booktabs`, alignment, `siunitx`, multi-column) | [references/table-formatting.md](references/table-formatting.md) |
| Mathematical prose, equation framing, notation consistency | [references/math-writing-practice.md](references/math-writing-practice.md) |

## Source Hygiene

* Do not use Markdown-only syntax in `.tex` files or LaTeX-targeted output.
* Preserve existing macro style, theorem environment names, citation style, and local formatting conventions unless the user asks for normalization.
* Make minimal source changes needed for the requested edit. Avoid broad reformatting that obscures the substantive revision.

## Source Formatting

* Avoid unnecessary linebreaks within a paragraph or inside display-equation environments. Keep LaTeX source compact unless a linebreak improves structure, alignment, or readability.
* Use `$...$` for inline math. Do not introduce `\(...\)` in manuscript edits.
* Do not introduce Markdown emphasis (`**bold**`, `*italic*`) or inline code backticks in LaTeX-targeted text.

## Post-Revision Source Check

After editing any `.tex` content, review at least the changed sections:

1. No Markdown-only syntax was introduced.
2. No unnecessary source linebreaks were added.
3. Existing macro names, environment names, and citation commands are preserved.
4. The diff is minimal — no broad reformatting obscures the substantive edit.
5. Cross-references use `\Cref{...}` for environments and `\eqref{...}` for equations (not raw `\ref`).
6. Inline math uses `$...$` (not `\(...\)`).
