---
name: word-documents
description: 'MANDATORY / ALWAYS use when creating, reading, editing, or auditing Word (.docx) documents: headings and styles, lists, tables, images with alt text, headers/footers with page numbers, comments, tracked changes, and PDF export through LibreOffice. Triggers: docx, Word, Word文档, 编辑Word, 生成文档, 批注, 修订.'
description_zh: Word 文档 创建 读取 编辑 表格 批注 修订
license: CC-BY-NC-SA-4.0
---

# Word 文档（.docx）

对象是**一份 .docx 文件**。一个 .docx 就是一个 zip：`word/document.xml` 存正文，
`word/styles.xml` 存样式，`word/comments.xml` 存批注，`word/media/` 存图片。

## 何时使用

- 从结构化内容（JSON/Markdown/表格数据）生成 Word 报告、通知、方案
- 读取或抽取已有 .docx 的正文、表格、批注、修订
- 在已有文档里替换占位符、追加章节、改表格、加批注
- 需要交付 .docx 或由它导出 PDF

## 决策表

| 任务 | 做法 |
|---|---|
| 新建文档 | `scripts/docx_build.py`（JSON→docx） |
| 读取/抽取 | `scripts/docx_read.py`（→ Markdown 或 JSON） |
| 替换/追加/改单元格 | `scripts/docx_edit.py` |
| 批注 / 修订 | 见下文"批注与修订" |
| 转 PDF | LibreOffice：`soffice --headless --convert-to pdf` |

## 工作流

1. **先定结构**：标题层级、是否要目录、表格列、图的宽高。结构定了再写内容。
2. **生成**：`docx_build.py spec.json -o out.docx`。
3. **读回校验**：`docx_read.py out.docx --format json` 与 spec 对比段落数、表格行列数。
4. **导出/目检**：转 PDF 后逐页看分页、表格是否跨页断开、图片是否变形。

## 样式与排版

- 用内置样式（`Title`、`Heading 1-3`、`Normal`、`List Bullet`、`Quote`），不要手工加粗当标题——否则目录与导航都失效。
- 中文字体要同时设 `w:eastAsia`，否则会回退到默认宋体或乱码：
  `run.font.name = "Times New Roman"; rPr.rFonts.set(qn("w:eastAsia"), "宋体")`
- 行距 1.3–1.5；段前段后 6–8 pt；正文不要两端对齐（中英混排间距难看）。
- 标题不要手工编号；需要编号就用列表或样式，便于后续重排。

## 表格

- 表头行设 `tblHeader` 让跨页重复；列宽用 `cell.width` 显式设置。
- 合并单元格：`cell_a.merge(cell_b)`；合并后再写内容。
- 表格内的数字用等宽或右对齐；单位写在表头括号里。
- 表格超过 1 页时，确保表头重复且首列不折断。

## 图片

- `add_picture(path, width=Inches(w))`；只给宽或高之一，避免变形。
- 必写 alt text：`inline.docPr.set("descr", "图 1：……")`。
- 位图 ≥ 300 dpi；示意图优先 PDF/SVG 转 PNG。

## 页眉页脚与页码

页码是**域**，不是文字：

```python
run = paragraph.add_run()
fld = OxmlElement("w:fldSimple"); fld.set(qn("w:instr"), "PAGE")
```

`NUMPAGES` 给总页数。奇偶页不同要设 `section.different_first_page_header_footer` 或
`evenAndOddHeaders`（后者在 settings.xml）。

## 批注与修订

- 批注：`Document.add_comment(runs, text, author, initials)`（python-docx ≥1.2）。
  回复线程需要 `commentsExtended.xml` 与 `w15:paraId` 关联，复杂场景先做顶层批注。
- 修订：插入包在 `w:ins`，删除用 `w:del` + `w:delText`，格式变更用 `w:rPrChange`。
  必须保证 `w:id` 全局唯一、`w:date` 为 ISO8601；否则 Word 会提示文档损坏。
- 生成修订后**必须**用 LibreOffice/Word 打开验证，并在文本层确认"接受全部修订"后内容正确。

## 常见坑

| 坑 | 现象 | 修法 |
|---|---|---|
| 用加粗冒充标题 | 目录为空、导航失效 | 用 Heading 样式 |
| 未设东亚字体 | 中文回退、字距异常 | 设 `w:eastAsia` |
| 图片只给宽高之一 | 变形 | 只给一边 |
| 表格不设列宽 | 打开后列宽乱跳 | 显式设置 |
| 修订 id 重复 | Word 报"无法打开" | 全局递增 id |
| 直接改 `document.xml` 后未更新 rels | 图片/批注丢失 | 用 python-docx 或完整重打包 |

## 验收

```bash
python3 scripts/docx_read.py out.docx --format json | python3 -c "import json,sys; d=json.load(sys.stdin); print(len(d['paragraphs']), 'paras', len(d['tables']), 'tables')"
soffice --headless --convert-to pdf out.docx     # 能打开即基本通过
```

- [ ] 段落/表格数与源数据一致
- [ ] 标题使用 Heading 样式，目录可生成
- [ ] 图片有 alt text，宽高不变形
- [ ] 表格跨页表头重复
- [ ] PDF 导出后无空白页、无截断

## 与其他技能的关系

- 任意格式转文本：`document-to-markdown`
- 数据图：`plot-specs` / `figure-pipeline`
- PDF 操作：`pdf-documents`
