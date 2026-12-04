---
name: ai-visual-assets
description: 'Use when a poster, slide deck, or manuscript needs a generated illustration, concept diagram, or abstract visual (not a data chart): plan the element, write a provider-agnostic prompt, lock a consistent style across images, review the output for fabricated text and wrong science, and integrate it into LaTeX, PPTX, or DOCX. Triggers: AI 配图, 生成示意图, 概念图, 海报配图, 幻灯片配图, scientific schematic, conceptual illustration.'
description_zh: 生成 示意图 概念图 配图
license: CC-BY-NC-SA-4.0
---

# AI 视觉素材

对象是**一张被生成出来的视觉素材**（示意图、概念图、流程插画、抽象背景），不是数据图。
数据图归 `plot-specs`（绘图规格）与 `figure-pipeline`（成图管线），排版归 `latex-posters` / `talk-decks`。

## 三条硬规则

1. **不得冒充数据。** 生成图只能表达概念、流程或结构。任何看起来像测量结果、统计量、显微图像、实验照片的生成物都必须明确标注为示意图，且不得放进 results 面板。
2. **文字不要烘焙进图。** 图像模型写不对长文本、符号和数字。图内只保留无文字或极短标签；真正的标题、编号、坐标轴、图例由 LaTeX/PPTX 排版，保证可编辑、可检索、可无障碍阅读。
3. **必须可追溯。** 每张生成图记录：prompt、模型/版本、日期、后处理步骤、在哪个文件里使用。放进项目 notes 或 manifest，随交付物一起走。

## 工作流

1. **列清单**：需要哪几张、每张承担什么信息、放在哪个版面位置、目标尺寸与纵横比。
2. **写风格锁**（见下），整套图共用同一段风格描述。
3. **逐张生成**，一次只改一个变量（构图/配色/主体），避免整套风格漂移。
4. **审查**（见清单）：文字、科学准确性、风格一致性、版权风险。
5. **集成**：按目标版面尺寸缩放，设置 DPI 与 alt text。
6. **记录**：prompt + 版本 + 用途写进 manifest。

## 风格锁模板

```text
Style lock: <flat vector / semi-realistic / watercolor / isometric>; palette <#hex,#hex,#hex>;
line weight <x> pt; background <white/transparent>; light source <none/top-left>;
no text, no letters, no numbers; composition <centered/left-weighted>; aspect <16:9 / 3:4>.
```

整套图只改"主体"字段，其余保持逐字一致——这是跨图一致性的唯一可靠手段。

## 提示词模板

```text
<主体：一句话说清这张图要表达什么机制/流程/结构>
<构图：分几栏、从左到右的阅读顺序、箭头方向>
<风格锁>
<禁止项：不要文字、不要水印、不要真实人脸、不要品牌标识、不要伪造数据曲线>
```

## 审查清单

**生成前**
- [ ] 这张图表达的是概念还是数据？若是数据，改走 `plot-specs`
- [ ] 版面尺寸与纵横比确定，且与目标栏宽匹配
- [ ] 风格锁已写好，整套图共用

**生成后**
- [ ] 图中无乱码文字、无错数字；如有，改为纯图形或自行排版文字
- [ ] 科学内容正确：箭头方向、层级、因果顺序、标签含义
- [ ] 与同组其他图风格一致（线宽、配色、视角）
- [ ] 无他人肖像、商标、受保护角色/风格
- [ ] 已在 manifest 记录 prompt 与模型版本

## 集成

- **LaTeX**：`\includegraphics[width=\linewidth]{fig.png}`；≥300 dpi；提供 PDF/SVG 时优先矢量。
- **PPTX**：插入后设置 alt text；不要把整页做成一张图（保留可编辑文字层）。
- **DOCX**：内联图片 + 图注；alt text 必填。
- **透明背景**：导出 PNG alpha，避免白底套在白底版面上出现灰边。

## 版权与披露

- 生成图的使用受图像提供方服务条款约束；商用前核对条款。
- 组会/答辩/论文中如使用生成示意图，图注写明"示意图（AI 生成，非测量数据）"。
- 不得用生成图替代实验中应当真实拍摄或绘制的证据。

## 参考

- [references/legacy-workflows.md](references/legacy-workflows.md)：从早期版本保留的"整页生成 + PDF 幻灯片"工作流与提示词细则（仅在你有对应图像模型时使用）
