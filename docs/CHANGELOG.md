# 变更记录

## 7.1 — 2026-12

- **原子化合并与去重（113 → 106 技能）**：
  - 第 5 类：将 4 个共享同一 `topic_id` 交接 schema 的统计方法论阶段碎片（`statistical-problem-formulation`、`statistical-method-design`、`statistical-theory-analysis`、`stat-result-validator`）合并为 `statistical-methodology-study`（精简路由 + 4 份 `references/*.md`）；移除与 `statistical-analysis` 高度重叠的 `statistical-reporting`。
  - 第 4 类：移除与 `scientific-critical-thinking` 重叠的 `hypothesis-formulation`（保留其触发词至 `scientific-critical-thinking`）。
  - 第 8 类：将 `nsfc-policy` 收敛进 `nsfc-write/references/policy-2026.md`；将 `nsfc-literature` 的 OpenAlex 检索脚本与说明并入 `fund-literature-review-writer`。
- **巨型技能模块化拆解**：将 `full-empirical-analysis-r`（116 KB）、`full-empirical-analysis-python`（107 KB）和 `plot-specs`（28 KB）的细则与各库配方无损拆入 `references/`，保留精简路由 `SKILL.md`。
- **预算适配与失效引用清理**：压缩第 9 类 13 个技能的 `description` 至 ≤220 字符（总目录提示词降至约 32 KB，确保 Antigravity 100% 全量加载）；批量修复 28 个 `SKILL.md` 中的历史改名/已删技能引用，重建软链池并在 WorkBuddy/Kimi Code 中清理 8 条失效软链。

## 7.0 — 2026-12

- 第 9 类按产物对象重组为 13 个技能：文件层（`word-documents` `excel-workbooks`
  `powerpoint-decks` `pdf-documents`）、转换（`document-to-markdown`）、内容层
  （`talk-decks` `paper-to-deck` `latex-posters`）、图形层（`figure-planning`
  `figure-pipeline` `plot-specs`）、图表（`diagrams-as-code`）、素材（`ai-visual-assets`）。
- 办公与 PDF 技能为独立实现，依赖 python-docx / openpyxl / python-pptx / pypdf；
  仓库体积 5.0 MB → 1.4 MB。
- 新增可运行脚本：`docx_read/build/edit`、`xlsx_read/build/edit/check`、
  `pptx_read/build/edit/transition`、`pdf_read/text/ops/forms/make`。
- 许可清单：113 个技能中 111 可公开、2 含 NC/SA、0 专有。
