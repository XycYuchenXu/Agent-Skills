# 变更记录

## 7.2 — 2026-12

- **新增人才类项目类型档案**：新增 `08_Grants_and_Proposals/talent-program-application`（106 → 107 技能），覆盖海外优青/优青/杰青/长江学者的评分构成、字段口径、代表作五维选择、过去/未来两段结构（成果四拍 + 六层框图）、时间线与 AI 边界。
- **跨类型申报书通用工序与答辩补全**：`nsfc-write` 补充五道通用工序（评分表反推、三层读者、主张溯源、摘要最小完备结构、会评答辩四者一致门禁）；`write-grant-proposal` 补充评分表与主张溯源自检；`claim-source-verification` 新增 Grant-Dossier Mode（强主张坐标核验）；`talk-decks` 新增 §13 评审答辩（8~10 分钟结构、三层听众、视频答辩清单）。
- **单一归属去重与预算压缩**：消除 `nsfc-write` 与 `talk-decks` §13 / `claim-source-verification` 间的规则重复与页数公式冲突；修复 `talent-program-application` 中的幽灵引用（`通用工序 7.8` → `通用工序 2`、内联定义成果四拍与六层框图）及 `nsfc-write` 错字；将超长 `description`（`statistical-methodology-study`、`talent-program-application`、`nsfc-write`、`talk-decks`）全部压缩至 ≤247 字符（总目录提示词 32,364 字符），并补全 WorkBuddy / Kimi Code 软链。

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
