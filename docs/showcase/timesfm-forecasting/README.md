# TimesFM 示例产物（归档）

这三个目录原在 `categories/07_Statistical_Computing_and_ML/timesfm-forecasting/examples/*/output/`，
是上游示例跑出来的**生成物**（PNG / GIF / HTML / CSV / JSON，约 2 MB），放在技能目录里会随技能一起被客户端扫描。
2026-12-10 移到此处归档：技能目录只留代码与说明，产物在这里作为预期结果对照。

| 目录 | 来源示例 | 内容 |
|---|---|---|
| `global-temperature/` | `examples/global-temperature/` | 12 步预测的 JSON/CSV、可视化 PNG、动画 GIF、交互 HTML |
| `anomaly-detection/` | `examples/anomaly-detection/` | 异常检测 JSON 与双面板 PNG |
| `covariates-forecasting/` | `examples/covariates-forecasting/` | 108 行协变量销量 CSV、元数据 JSON、2×2 PNG |

需要重新生成时，按技能 `SKILL.md` 的命令在各示例目录下运行脚本，产物会重新出现在该示例的 `output/`。
