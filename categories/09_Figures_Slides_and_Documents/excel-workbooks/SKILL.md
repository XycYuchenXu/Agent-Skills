---
name: excel-workbooks
description: 'MANDATORY / ALWAYS use when creating, reading, editing, or auditing Excel (.xlsx) workbooks: multi-sheet layouts, formulas instead of hardcoded results, recalculation through LibreOffice, charts, conditional formatting, data validation, defined names, freeze panes and print setup. Triggers: xlsx, Excel, 电子表格, 工作簿, 公式计算, 数据表, 财务模型.'
description_zh: Excel 工作簿 电子表格 公式 图表 重算
license: CC-BY-NC-SA-4.0
---

# Excel 工作簿（.xlsx）

对象是**一个工作簿**。.xlsx 是 zip：`xl/workbook.xml` 存表结构，`xl/worksheets/sheetN.xml` 存单元格，
`xl/sharedStrings.xml` 存共享字符串。

## 何时使用

- 从 CSV/JSON/表格数据生成规范工作簿（表头、列宽、冻结、公式）
- 读取已有工作簿的数值、公式、结构
- 批量改单元格、加公式、加格式、加条件格式
- 需要保证"公式而不是硬编码结果"

## 核心规则

1. **计算写公式，不写死结果。** 依赖其他单元格的值一律用公式（`=SUM(B2:B10)`），
   只在无表格形式可用时才在 Python 里算，并把它作为带标签的输入写入。
2. **输入与公式分离**：输入区集中、加底色；公式区不手工填数。
3. **重算必验**：写公式后必须让表格软件重算一次，再读回值比对；只写公式不重算 = 缓存值缺失。
4. **一个工作簿一种用途**：数据、计算、图表分 sheet，不要混在一张表里。

## 决策表

| 任务 | 做法 |
|---|---|
| 生成工作簿 | `scripts/xlsx_build.py`（JSON→xlsx） |
| 读取/检查 | `scripts/xlsx_read.py`（值/公式/结构） |
| 改单元格/加格式 | `scripts/xlsx_edit.py` |
| 重算 | LibreOffice：`soffice --headless --convert-to xlsx` |
| 错误扫描 | `scripts/xlsx_check.py` |

## 工作流

1. 数据结构化（列名、类型、单位）。
2. `xlsx_build.py spec.json -o out.xlsx` 生成。
3. 公式重算（LibreOffice 或 Excel）。
4. `xlsx_check.py out.xlsx` → 0 个 `#REF!`/`#VALUE!`/`#DIV/0!`。
5. `xlsx_read.py out.xlsx` 读回值与公式，与预期比对。

## 格式规范

- 表头加粗、浅灰底、冻结首行（`ws.freeze_panes = "A2"`）。
- 数字格式：金额 `0.00`、百分比 `0.0%`、计数 `0`；单位写表头。
- 列宽按内容设（不依赖自动），长文本列设 wrap。
- 合并单元格只用于标题，不用于数据区（会破坏排序与公式）。
- 条件格式：色阶/数据条/图标集表达趋势；阈值要写进注释或说明页。

## 图表

- 先有数值表再有图；图的数据区必须是连续区域或表格对象。
- 每张图一个信息；标题写结论，轴标题带单位。
- 不要在图上堆 3D 效果与装饰。

## 重算与校验

```bash
soffice --headless --convert-to xlsx out.xlsx --outdir recalc
python3 scripts/xlsx_check.py recalc/out.xlsx
```

- `openpyxl` 用 `data_only=True` 读的是**缓存值**；文件没被任何软件打开过时可能为 `None`。
- 公式字符串必须以 `=` 开头；写入后检查 `ws["A1"].data_type == "f"`。
- 跨表引用写 `'Sheet 2'!A1`，表名含空格必须加引号。

## 常见坑

| 坑 | 现象 | 修法 |
|---|---|---|
| 写死计算结果 | 改输入后结果不变 | 用公式 |
| 读 `data_only` 得 None | 未重算过 | 先用 LibreOffice 重算 |
| 合并单元格里排序 | 报错或数据错位 | 不合并数据区 |
| 表名含空格未加引号 | `#NAME?` | 加引号 |
| 数字存成文本 | 无法求和 | 写入时用数值类型 |
| 日期写成字符串 | 无法排序 | 用 `datetime` 对象 |

## 验收

- [ ] 每张 sheet 的维度、行列数符合预期
- [ ] 所有派生值都是公式（`xlsx_read.py --formulas` 抽查）
- [ ] 重算后无错误值
- [ ] 表头冻结、列宽合理、数字格式正确
- [ ] 打印区域与缩放已设（需要打印时）

## 与其他技能的关系

- 转文本：`document-to-markdown`
- 统计与计量实现：`07` 类相关技能
