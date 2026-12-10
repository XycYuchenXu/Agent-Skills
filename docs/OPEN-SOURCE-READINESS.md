# 开源就绪度

> 状态：**已公开发布**（<https://github.com/XycYuchenXu/Agent-Skills>）。
> 整仓许可为 **CC BY-NC-SA 4.0**；第三方组件保留各自许可。改状态时同步更新
> `licenses.json`、`docs/license-matrix.md` 与 README 顶部提示。

## 1. 仓库现状

- 远端 `XycYuchenXu/Agent-Skills`，默认分支 `main`，公开可见。
- 113 个技能，10 个分类；`verify_skills` 113/113、`check_docs` 通过。
- 公开历史从单一提交开始，提交者使用 GitHub noreply 邮箱。

## 2. 许可与合规

| 维度 | 值 |
|---|---|
| 整仓许可 | CC BY-NC-SA 4.0 |
| 原创技能 | 80 个（CC BY-NC-SA 4.0） |
| 第三方技能 | 33 个（MIT / Apache-2.0 / CC BY 4.0 / CC BY-NC-SA 4.0，保留原许可） |
| 专有许可 | 0 |
| 个人信息 | 0 |

- 第三方归属与原始条款：`docs/THIRD_PARTY_NOTICES.md`；逐技能状态：`docs/license-matrix.md`。
- `intro-drafter` `idea-evaluator` `pre-submission-reviewer` 来自 HKUSTDial/Supervisor-Skills
  （CC BY-NC-SA 4.0，Copyright (c) 2026 Yuyu Luo），已按原许可标注。

## 3. 发布后维护

- 增删技能：`rebuild` → `audit --json` → `audit --markdown` → `check_docs` → 提交（全部工具说明见 scripts/README.md）。
- 新增第三方内容：技能目录放 `LICENSE`/`NOTICE`，并在 `docs/THIRD_PARTY_NOTICES.md` 记一行；
  原许可不得被整仓许可替换。
- 每季度跑一次 `python3 scripts/prepublish_scan.py`（个人信息、密钥、许可漂移）。
