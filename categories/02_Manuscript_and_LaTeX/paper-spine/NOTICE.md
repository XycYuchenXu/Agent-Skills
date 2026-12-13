# 第三方声明：PaperSpine CLI

本技能的 `scripts/` 目录来自上游开源项目 **PaperSpine**：

- 仓库：<https://github.com/WUBING2023/PaperSpine>
- 路径：`src/scripts/`（52 个文件，约 1.3 MB）
- 许可：**MIT**，Copyright (c) 2026 PaperSpine contributors，全文见 [`LICENSE-PaperSpine.txt`](LICENSE-PaperSpine.txt)
- 引入时间：2026-12-10。2026-12-13 本地修改 `structured_review.py`，标明只生成了提示文件并约束缺失回执的处理。

## 为什么随技能分发

`references/` 里的工作流文档（intake / build / audit / submission 等）逐条引用这些脚本，例如
`python scripts/progress_check.py --gate audit`。若脚本不随库，别人 clone 后这些步骤无法执行。
现在脚本与文档同仓，命令按文中形式即可运行。

## 使用前提与限制

- 只依赖 Python 标准库（另有 `mcp` 为可选依赖，仅少数入口用到）；`python3 scripts/<name>.py --help` 可直接查看参数。
- 少量入口（如 `paperspine5_web.py` 的 `host`/`api` 子命令）需要上游 PaperSpine 产品运行时；
  检查类脚本（progress / latex / word / citation / publication 等）可独立运行。
- 这些脚本的**许可仍是 MIT**，不因并入本仓库而改变；本仓库整体许可是 CC BY-NC-SA 4.0，
  两者并存：单独取用 `scripts/` 时按 MIT，取用本技能其它内容时按 CC BY-NC-SA。
