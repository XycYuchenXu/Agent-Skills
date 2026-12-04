# 开源就绪度

> 状态：**已公开发布**（<https://github.com/XycYuchenXu/Agent-Skills>）。
> 改状态时同步更新 `licenses.json`、`docs/license-matrix.md` 与 README 顶部提示。

## 1. 仓库现状

- 远端 `XycYuchenXu/Agent-Skills`，默认分支 `main`，公开可见。
- 113 个技能，10 个分类；`verify_skills` 113/113、`check_docs` 通过。
- 公开历史为单一提交，提交者使用 GitHub noreply 邮箱。

## 2. 许可状态

| 维度 | 值 |
|---|---|
| 技能 | 113 |
| 可自由再分发 | 110 |
| 含 NC / SA（可公开但须标注） | 3：`intro-drafter` `idea-evaluator` `pre-submission-reviewer`（CC BY-NC-SA 4.0，源自 HKUSTDial/Supervisor-Skills） |
| 专有许可 | 0 |
| 个人信息 | 0 |

逐技能状态见 [docs/license-matrix.md](license-matrix.md)（由 [licenses.json](../licenses.json) 生成）。

## 3. 发布后维护

- 增删技能：`rebuild` → `audit_licenses --json` → `--markdown` → `check_docs` → 提交。
- 新增第三方内容：技能目录放 `LICENSE`/`NOTICE`，并在 `docs/THIRD_PARTY_NOTICES.md` 记一行。
- 每季度跑一次 `python3 scripts/prepublish_scan.py`（个人信息、密钥、许可漂移）。
