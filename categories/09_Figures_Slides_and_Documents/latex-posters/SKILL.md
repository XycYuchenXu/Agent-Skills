---
name: latex-posters
description: 'MANDATORY / ALWAYS use when creating or editing academic conference posters in LaTeX (beamerposter, baposter, tikzposter): column grid, poster-size typography, overflow prevention, figure placement, colour and accessibility, compile-and-proof loop, print preparation, and the 90-second poster pitch. Triggers: latex poster, 学术海报, 会议海报, 海报排版, poster.'
description_zh: 学术海报 会议海报 海报排版 展板
license: CC-BY-NC-SA-4.0
---

# 学术海报（LaTeX）

对象是**一张海报**：版面、字号、留白、图表位置和编译产物。数据图归 `plot-specs` /
`figure-pipeline`，生成式插图归 `ai-visual-assets`。

## 何时使用

- 会议 poster session、系里展板、答辩展板
- 已有内容要压进一页 A0/A1，或已有海报要改版
- 海报投屏/印刷前的排版与校对

## 1. 选模板

| 包 | 适合 | 注意 |
|---|---|---|
| `beamerposter` | 最常用，基于 beamer，主题多 | 与 beamer 主题冲突时要清空 `\usetheme` |
| `baposter` | 想要细粒度控制框与配色 | 手工定位多，改动成本高 |
| `tikzposter` | 区块化、视觉规整 | TikZ 编译慢，复杂图会拖时间 |

先定尺寸再定模板：A0 纵向 841×1189 mm，A1 594×841 mm；会议常要求横向，按征稿通知为准。

## 2. 版面

- 2–3 栏。3 栏在 A0 上阅读动线更自然；2 栏适合图多。
- 边距 ≥ 25 mm；栏间距 ≥ 15 mm；内容离纸边 ≥ 20 mm（印刷再加 3–5 mm 出血）。
- 章节数 **5–6 个**：标题/作者、问题与动机、方法、结果（1–2 个关键结论）、结论、致谢/二维码。
- 阅读动线：左上 → 右上 → 左下 → 右下，栏内自上而下。用编号或箭头暗示顺序。

## 3. 字号（A0 纵向，取最终印刷尺寸）

| 元素 | 字号 | 说明 |
|---|---|---|
| 标题 | 72–96 pt | 远看可读 |
| 作者/单位 | 36–44 pt | |
| 一级小标题 | 36–48 pt | 与正文区分靠字号+粗细，不靠颜色 |
| 正文 | 24–32 pt | 小于 24 pt 在 1.5 m 外不可读 |
| 图注 | 18–24 pt | |
| 参考文献 | 16–20 pt | 只列 5–10 条 |

A1 按 0.7 倍缩放；横向海报按短边等比调整。

## 4. 防止溢出（海报第一杀手）

排版前先算预算，不要排完再挤：

- 正文总量 ≤ 800 词（A0，3 栏）；每栏每节 3–6 个要点。
- 每个要点 ≤ 2 行；段落 ≤ 4 行。
- 表格 ≤ 5 列 × 6 行；超出就拆或改图。
- 图宽 ≤ 栏宽；不要 `\resizebox` 缩放含文字的图（字会一起缩小）。

编译期检查：

```bash
latexmk -pdf -interaction=nonstopmode poster.tex
grep -n "Overfull \\hbox" poster.log     # 必须为 0 或仅出现在不可见处
```

- `\raggedright` 比两端对齐更不容易出现难看的间距。
- 长标题、长 URL、长公式用 `\sloppy` 或手动断行。
- 内容确实放不下时，**删内容**而不是缩字号。

## 5. 图与表

- 位图 ≥ 300 dpi；折线图/示意图优先 PDF/SVG。
- 图内文字不小于正文的 0.8 倍；图内不要重复图注已有的信息。
- 图注一句话说"这张图证明了什么"，不描述图形本身。
- 表格用 booktabs 三线表，不要竖线。
- 每张图必须在正文里被引用（"Fig. 1"），否则删掉。

## 6. 颜色与无障碍

- 正文黑/深灰，背景白或极浅色；对比度 ≥ 4.5:1。
- 分类配色用色盲安全组（Okabe-Ito：`#E69F00 #56B4E9 #009E73 #F0E442 #0072B2 #D55E00 #CC79A7`）。
- 不要用红绿对立表达正负；用形状/线型/直接标注冗余编码。
- 打印前转灰度看一遍：颜色区分消失时，信息是否还在。

## 7. 二维码与链接

- 二维码 30–40 mm，周围留白 5 mm。
- 指向 arXiv/代码库/幻灯片；链接失效比没链接更糟，投前测一遍。

## 8. 编译与校对循环

```bash
latexmk -pdf -interaction=nonstopmode poster.tex
pdfinfo poster.pdf | grep "Page size"        # 尺寸必须等于展板尺寸
pdffonts poster.pdf                          # 字体全部 emb=yes
pdftoppm -png -r 100 poster.pdf preview      # 逐页目检
```

目检清单：四边是否切字、栏底是否对齐、图是否模糊、字号是否一致、引用编号是否连续。

## 9. 印刷

- 出血 3–5 mm；裁切线问印刷方。
- 颜色模式：印刷方要 CMYK 就转 CMYK（图形软件或 `ghostscript`），RGB 直接印会偏色。
- 纸面哑光/光面影响对比度，深色背景在海报上容易脏。
- 交稿格式：PDF/X-4 或印刷方指定；嵌入字体、不压缩图片。

## 10. 海报讲稿（90 秒版）

1. 一句话问题（10 s）
2. 为什么难（15 s）
3. 我们怎么做（25 s）
4. 关键结果 2 个数字（25 s）
5. 意义与下一步（15 s）

准备三个问题的答案：和已有工作差在哪、样本/数据够不够、能不能复现。

## 11. 验收

- [ ] 尺寸与征稿要求一致，页边距合规
- [ ] 无 Overfull 警告，无内容贴边
- [ ] 正文 ≥ 24 pt，标题 ≥ 72 pt（A0）
- [ ] 图片 ≥ 300 dpi，字体全部嵌入
- [ ] 灰度下信息不丢失
- [ ] 所有图/表在正文被引用
- [ ] 二维码可扫，链接可开
- [ ] 90 秒能讲完

## 与其他技能的关系

- 数据图：`plot-specs`（规格）、`figure-pipeline`（成图与验收）
- 生成式插图：`ai-visual-assets`
- 图的叙事结构：`figure-planning`
- LaTeX 语法与编译排错：`latex-source-editing`
