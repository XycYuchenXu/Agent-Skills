---
name: latex-table-formatting
description: 'MANDATORY / ALWAYS use when creating or formatting academic LaTeX tables: booktabs rules, siunitx decimal alignment, tabularx auto-wrapping, threeparttable notes, no vertical lines or resizebox. Triggers: latex table, booktabs, 三线表, 表格排版.'
description_zh: 表格 三线表 表格对齐 表格排版 表格超宽 表格微调
tags:
- LaTeX
- Tables
- Booktabs
- Typesetting
- Academic Formatting
version: 1.0.0
license: CC-BY-NC-SA-4.0
---
# Academic LaTeX Table Formatting Guide

Standards, templates, and best practices for creating publication-quality academic tables in LaTeX.

## 1. The Golden Rules of Academic Tables

1. **Rule 1: NEVER Use Vertical Lines**: Vertical lines (`|`) are strictly prohibited in professional academic typesetting (IEEE, ACM, Springer, Elsevier, Nature). Data separation should rely on whitespace, alignment, and horizontal rules.
2. **Rule 2: ALWAYS Use `booktabs`**: Use `\toprule`, `\midrule`, and `\bottomrule`. Never use `\hline` repeatedly.
3. **Rule 3: NEVER Use `\resizebox{\textwidth}{!}{...}`**: Scaling tables with `\resizebox` distorts font size, producing unreadable tiny text or bloated massive headers that violate conference camera-ready guidelines. Use `tabularx` with auto-wrapping `X` columns instead.
4. **Rule 4: Align Numerical Data**: Use the `siunitx` package (`S` column descriptor) to align numbers on decimal points and standard errors.

## 2. Standard Table Templates

### 2.1 Standard Benchmark Comparison Table (Full Textwidth)
```latex
\usepackage{booktabs}
\usepackage{tabularx}
\usepackage{amsmath}

\begin{table*}[t]
\centering
\caption{Comparative performance on benchmark datasets. Best results are in \textbf{bold}; second best are \underline{underlined}.}
\label{tab:main_results}
\begin{tabularx}{\textwidth}{l ccc ccc}
\toprule
& \multicolumn{3}{c}{\textbf{MS COCO Detection}} & \multicolumn{3}{c}{\textbf{ADE20K Segmentation}} \\
\cmidrule(lr){2-4} \cmidrule(lr){5-7}
\textbf{Method} & \textbf{AP} & \textbf{AP}$_{50}$ & \textbf{AP}$_{75}$ & \textbf{mIoU} & \textbf{Params (M)} & \textbf{FPS} \\
\midrule
Baseline & 42.1 & 62.4 & 45.8 & 44.2 & 28.5 & 35.2 \\
Method A & 44.5 & 64.8 & 48.2 & 46.1 & 31.2 & 32.0 \\
Method B & \underline{46.2} & \underline{66.5} & \underline{50.1} & \underline{47.8} & 34.0 & 28.4 \\
\midrule
\textbf{Ours} & \textbf{48.7} & \textbf{69.1} & \textbf{53.0} & \textbf{49.5} & 32.8 & 30.6 \\
\bottomrule
\end{tabularx}
\end{table*}
```

### 2.2 Table with Decimal Alignment and Footnotes (`siunitx` + `threeparttable`)
```latex
\usepackage{booktabs}
\usepackage{siunitx}
\usepackage{threeparttable}

\begin{table}[htbp]
\centering
\begin{threeparttable}
\caption{Quantitative ablation of hyperparameter $\lambda$ on validation accuracy.}
\label{tab:ablation_lambda}
\begin{tabular}{l S[table-format=2.2] S[table-format=2.2] S[table-format=3.1]}
\toprule
\textbf{Setting} & {\textbf{Accuracy (\%)}} & {\textbf{F1 Score}} & {\textbf{Latency (ms)}} \\
\midrule
$\lambda = 0.01$ & 81.25 & 79.40 & 12.4 \\
$\lambda = 0.10$ & 83.70 & 82.15 & 12.5 \\
$\lambda = 0.50$ & 85.42\tnote{a} & 84.10 & 12.4 \\
$\lambda = 1.00$ & 84.10 & 82.60 & 12.6 \\
\bottomrule
\end{tabular}
\begin{tablenotes}
\small
\item[a] Indicates the optimal trade-off setting chosen for all subsequent experiments.
\end{tablenotes}
\end{threeparttable}
\end{table}
```

## 3. Handling Wide or Multi-Page Tables
- For wide tables fitting across two columns in double-column papers, use `\begin{table*} ... \end{table*}`.
- If a table has long descriptive text in cells, use `tabularx` with column specification `X` or `>{\raggedright\arraybackslash}X`.
- For multi-page tables (usually in appendices), use the `longtable` or `xltabular` package with repeating headers (`\endhead`, `\endfirsthead`).
