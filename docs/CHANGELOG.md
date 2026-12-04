# 变更记录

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
