# 开源就绪度

> 状态：**准备中（私有仓库，尚未发布）**。改状态时同步更新 `licenses.json`、
> `docs/license-matrix.md` 与 README 顶部提示。

## 1. 仓库现状

- 远端：`XycYuchenXu/Agent-Skills`（私有），本地 `main` 与远端一致。
- 113 个技能，10 个分类；`verify_skills` 113/113、`check_docs` 通过。

## 2. 许可状态

| 维度 | 值 |
|---|---|
| 技能 | 113 |
| 可公开分发 | 112 |
| 含 NC / SA（可公开但须标注） | 1：`intro-drafter`（CC-BY-NC-SA-4.0） |
| 专有许可 | 0 |
| 个人信息 | 1 处：`nature-reader/evals` 中的他人绝对路径 |

逐技能状态见 [docs/license-matrix.md](license-matrix.md)（由 [licenses.json](../licenses.json) 生成）。

## 3. 阻塞项

| # | 阻塞 | 位置 | 解除方式 |
|:--:|---|---|---|
| B1 | 他人个人路径 | `categories/04_Literature_and_Research_Design/nature-reader/evals/evals.json:8` | 改为相对路径或占位符（1 行） |

## 4. 公开前步骤

1. 处理 B1。
2. 决策 2 个 NC/SA 组件：保留并标注，或移出到独立仓。
3. `python3 scripts/prepublish_scan.py --check` 直到 0 BLOCK。
4. 补许可全文到 `LICENSES/`（CC BY / CC BY-NC-SA / Apache / BSD）。
5. 开启 secret scanning / Dependabot，打 tag 并写 release notes。

## 5. 维护

- 增删技能：`rebuild` → `audit_licenses --json` → `--markdown` → `check_docs` → 提交。
- 新增第三方内容：技能目录放 `LICENSE`/`NOTICE`，并在 `THIRD_PARTY_NOTICES.md` 记一行。
