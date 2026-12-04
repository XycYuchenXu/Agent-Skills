---
name: powerpoint-decks
description: 'MANDATORY / ALWAYS use when creating, reading, editing, or auditing PowerPoint (.pptx) files: slide and layout enumeration, text and speaker notes, tables, native charts, images with alt text, slide transitions, and PDF/PNG rendering. Triggers: pptx, PowerPoint, PPT, 幻灯片文件, 演示文稿, 演讲备注, 转PDF.'
description_zh: PowerPoint 文件 幻灯片 备注 图表 转图
license: CC-BY-NC-SA-4.0
---

# PowerPoint 演示文稿（.pptx）

对象是**一个 .pptx 文件**。叙事与节奏归 `talk-decks`，这里只管文件本身：
读结构、写内容、加图表、加备注、加切换、渲染验收。

## 何时使用

- 从结构化内容生成 deck（标题、要点、图、表、备注）
- 读取已有 deck 的文字/表格/备注/版式
- 批量替换文字、改备注、加切换
- 需要把 deck 转 PDF 或逐页 PNG 做目检

## 决策表

| 任务 | 做法 |
|---|---|
| 生成 deck | `scripts/pptx_build.py` |
| 读取结构 | `scripts/pptx_read.py` |
| 替换文字/备注 | `scripts/pptx_edit.py` |
| 加切换 | `scripts/pptx_transition.py` |
| 渲染 | LibreOffice：`soffice --headless --convert-to pdf` |

## 工作流

1. 先在 `talk-decks` 里定叙事与页数预算。
2. 写 spec（每页 layout + title + bullets/image/table + notes）。
3. `pptx_build.py spec.json -o deck.pptx`。
4. `pptx_read.py deck.pptx` 读回页数、文字、备注，与 spec 比对。
5. 转 PDF/PNG 逐页目检：溢出、糊图、字号。

## 版式与占位符

- 用版式（layout）而不是手工画文本框：`prs.slide_layouts[1]`（Title and Content）自带标题与正文占位符。
- 占位符有"提示文字"与"实际文字"两态；写入用 `slide.shapes.title.text` / `placeholders[1].text`。
- 空白版式（`[6]`）适合整页图；但整页图不可编辑，学术 deck 尽量保留文字层。
- 母版（master）改一次影响全局；需要统一字体/配色就改母版而不是逐页改。

## 文本

- 每页 ≤ 6 个要点、≤ 2 级缩进、≤ 40 词。
- 字号：标题 32–40 pt，正文 ≥ 24 pt；同一层级字号一致。
- 中文字体要同时设西文与东亚字体，否则数字与汉字字重不一致。

## 表格与图表

- 表格 ≤ 3 列 × 5 行；超过就拆页或改图。
- 原生图表用 `shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, ...)`，数据放在 `ChartData` 里；原生图表在 PowerPoint 里可编辑数据。
- 图表标题写结论，轴标题带单位；不要 3D。

## 图片与媒体

- 插入后设 alt text：`shape._element.nvPicPr.cNvPr.set("descr", "...")`。
- 裁剪用 `shape.crop_left/crop_top...`（0–1 比例），不要用"先裁图再插入"。
- 视频/音频：`shapes.add_movie(path, ...)`；导出 PDF 会丢媒体，现场用原文件。

## 备注

- 讲稿写进 notes：`slide.notes_slide.notes_text_frame.text = "..."`。
- 备注是提词器与无障碍通道，不是正文的垃圾桶。

## 切换与动画

- 切换：往 `slide.element` 里插入 `<p:transition>`（schema 顺序：cSld → clrMapOvr → transition → timing）。
  脚本 `pptx_transition.py` 已封装 fade/push/wipe。
- 动画：python-pptx 无 API，需要注入 `<p:timing>`；只在必须分步解释时使用，默认不加。
- 切换与动画在 PDF 导出后全部丢失，验收要在 PowerPoint/LibreOffice 放映里看。

## 常见坑

| 坑 | 现象 | 修法 |
|---|---|---|
| 用空白版式手画文本框 | 无法套用母版、页码错位 | 用版式占位符 |
| 文字超出形状 | 放映时溢出 | 关自动调整、手动缩字号或删字 |
| 图片拉伸 | 变形 | 锁定纵横比 |
| 字体缺失 | 换机器后错位 | 用常见字体或嵌入 |
| 整页截图 | 不可编辑、不可检索 | 保留文字层 |
| 备注为空 | 讲稿丢失 | 与 talk-decks 联动写 notes |

## 验收

```bash
python3 scripts/pptx_read.py deck.pptx | head -40
soffice --headless --convert-to pdf deck.pptx && pdftoppm -png -r 100 deck.pdf page
```

- [ ] 页数与 spec 一致，每页标题存在
- [ ] 备注已写入且与讲稿一致
- [ ] 图片有 alt text、未变形
- [ ] 表格行列数正确
- [ ] 渲染后无文字溢出、无糊图
- [ ] 字体在目标机器存在

## 与其他技能的关系

- 叙事与节奏：`talk-decks`
- 论文→中文组会 deck：`paper-to-deck`
- 数据图：`plot-specs` / `figure-pipeline`
- 生成式插图：`ai-visual-assets`
