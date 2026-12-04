---
name: pdf-documents
description: 'MANDATORY / ALWAYS use when reading, extracting, splitting, merging, rotating, generating, or form-filling PDF (.pdf) files: text and table extraction with page anchors, page-level operations, AcroForm field enumeration and filling with flattening, encryption, metadata, and OCR escalation for scanned files. Triggers: pdf, 读取PDF, 提取PDF内容, PDF表格, 合并PDF, 拆分PDF, 填表, 加水印.'
description_zh: PDF 读取 抽取 合并 拆分 表单 水印
license: CC-BY-NC-SA-4.0
---

# PDF 文档（.pdf）

对象是**一份 PDF 文件**。PDF 是页对象 + 内容流 + 可选表单字典（AcroForm）。

## 何时使用

- 抽取正文/表格/元数据，做后续分析
- 合并、拆分、旋转、抽取页面
- 生成 PDF（报告、通知、单页摘要）
- 填写/扁平化 AcroForm 表单，加水印/页眉
- 扫描件需要 OCR 时给出升级路径

## 决策表

| 任务 | 工具/脚本 |
|---|---|
| 读结构、页数、字段 | `scripts/pdf_read.py` |
| 抽文本（带页锚点） | `scripts/pdf_text.py` |
| 合并/拆分/旋转/抽页/加密 | `scripts/pdf_ops.py` |
| 表单枚举/填写/扁平化 | `scripts/pdf_forms.py` |
| 生成 PDF | `scripts/pdf_make.py`（优先 reportlab，缺失时纯文本兜底） |
| 表格抽取 | `pdfplumber`（若已安装），否则按文本块人工重建 |
| OCR | `ocrmypdf` + `tesseract`（外部 CLI） |

## 工作流

1. `pdf_read.py in.pdf` 看页数、元数据、是否有表单、文本是否为空。
2. 文本为空 → 判定扫描件 → 走 OCR，不要直接"抽取失败"。
3. 抽取：`pdf_text.py in.pdf -o out.md`，保留 `## p.N` 页锚点便于回溯。
4. 操作：`pdf_ops.py merge a.pdf b.pdf -o c.pdf` 等。
5. 校验：页数、可打开、文本可抽取、表单值回读。

## 文本与表格抽取

- `pypdf` 的 `extract_text()` 快但会丢版面；需要版面信息用 `pdfplumber` 的 `chars/rects`。
- 表格：`pdfplumber` 的 `extract_tables()` 对线框表有效；无线框表靠 `chars` 对齐重建。
- 多栏排版要先按 x 区间切列，否则阅读顺序会串。
- 抽取结果必须带回页锚点：后续引用要能指回原页。
- 表格跨页时合并表头，不要把第二页当新表。

## 页面操作

- 合并：保持书签与表单字段名不冲突；冲突时给字段加前缀（`reader.add_form_topname`）。
- 拆分：按页区间，命名带原文件名与区间。
- 旋转：只改 `/Rotate`，不重画内容。
- 抽页：保留元数据与书签中仍有效的部分。

## 表单

```bash
python3 scripts/pdf_forms.py list form.pdf
python3 scripts/pdf_forms.py fill form.pdf --data data.json --flatten -o filled.pdf
```

- 先 `list` 拿字段名（不要猜），再填。
- `flatten` 后内容不可再编辑，交付前再确认一遍。
- XFA 动态表单不支持（pypdf 只处理 AcroForm）；遇到时提示改用原始表单工具。

## 生成

- 中文 PDF：用 reportlab 并注册中文字体（`TTFont`），否则中文变方块/被替换。
- 无 reportlab 时兜底版只支持 ASCII；脚本会明确警告，不静默降级。
- 更复杂版式（多栏、页眉页脚、目录）建议先用 Word/LaTeX 生成再转 PDF。

## 水印与页眉

- 半透明文字/图片用 reportlab 生成 overlay，再 `page.merge_page(overlay)`。
- 水印不要遮挡正文关键信息；位置避开页边距内的文字。

## 常见坑

| 坑 | 现象 | 修法 |
|---|---|---|
| 扫描件直接抽取 | 空文本 | 先 OCR 或判定为图片型 |
| 加密 PDF 直接读 | 抛异常 | 先解密或提示用户提供口令 |
| 表单字段名猜错 | 填了不生效 | 先 list 再填 |
| 合并后字段冲突 | 表单值串页 | 字段加前缀 |
| 中文生成乱码 | 方块/问号 | 注册 CJK 字体 |
| 只抽文本不看版面 | 阅读顺序错 | 按栏切分 |

## 验收

- [ ] 页数与预期一致，能正常打开
- [ ] 抽取文本非空且带页锚点
- [ ] 表单：字段全部列出、写入值可回读、flatten 后无字段
- [ ] 合并/拆分后书签与页码正确
- [ ] 生成物中文正常（如涉及）

## 与其他技能的关系

- 转 Markdown：`document-to-markdown`
- Word 生成后转 PDF：`word-documents`
