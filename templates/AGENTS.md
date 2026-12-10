# 全机共享的 Agent 协议

> 唯一手写源：`~/.agents/AGENTS.md`。本机各 AI Agent 通过软链读同一份，改这里即可，别去改软链目标。
> 挂载关系由 `Agent Skills` 仓库的 `scripts/link_global_rules.py` 维护，核查记录见 `docs/MOUNTS.md`。

## 0. 全局约定

- 本机所有 Agent 共用同一技能池：`~/.agents/skills/`（约 110 个技能）。不要另建同名技能副本，也不要把技能内容抄进本文件。
- 项目根若有 `AGENTS.md`，其内容优先于本文件；子目录 `AGENTS.md` 按需生效。
- 同一个项目目录里不要同时放 `AGENTS.md` 与 `CLAUDE.md`——有的客户端会两份都加载，等于双倍 token。

## 1. 开工先读共享上下文

若项目根存在下列文件，先读它们，再决定是否扫描目录：

1. `.ai/index.md` — 文件地图（章节、标签、函数签名、行号）
2. `.ai/state/handoff.md` — 上一个 Agent 留下的交接（< 40 行）
3. `.ai/state/decisions.md` — 已定结论（只追加）
4. `.ai/state/dead_ends.md` — 已失败的做法（不要重试）

不存在就跳过，不要为了"补齐结构"自行创建空文件。

## 2. 读文件纪律（混合 .tex / .md / R / Python 项目）

- 先用 `rg -n` 或 `.ai/index.md` 定位，再按行号读片段；不要整篇读入上千行的 `.tex`、`.md` 或分析脚本。
- LaTeX：用 `\label{...}`、`\section` 当锚点；改公式优先最小 diff，别整段重排。
- R / Python：先看函数签名与 `source()`、`import` 关系，再决定读哪个函数体。
- 不读构建产物与大数据：`*.aux`、`*.log`、`*.rds`、`*.png`、`figures/`、`cache/`，除非用户明确要求。

## 3. 收工交接（触发词：handoff）

用户说 `handoff`，或完成一个里程碑时，写回 `.ai/state/`：

- **覆盖** `.ai/state/handoff.md`（< 40 行）：当前目标 / 改动的文件 / 跑过的检查 / 未决问题 / 下一步。
- **追加** `.ai/state/decisions.md`：定下来的写法与理由；被推翻的旧决定标 `superseded`。
- **追加** `.ai/state/dead_ends.md`：失败的尝试与原因，避免下一个 Agent 重试。

其余时机不要往 `.ai/` 写东西。

## 4. 多 Agent 并发安全

- 假定同一目录还有别的 Agent 在跑：未经用户明确确认，不要 `git stash`、`git clean`、`git reset --hard`、`git checkout -- .`。
- 不要回滚不属于本次会话的未提交改动，也不要整文件重写别人刚改过的文件。
- 大改动拆成小步提交，提交信息写清范围。

## 5. 本机个人约定

- LaTeX 学术稿：行内公式用 `$...$`，不用 `\(...\)`。
- 段落内与公式环境内不要无必要换行；LaTeX 源码保持紧凑，除非换行能改善结构或可读性。

## 6. 何时再升级

- 4 个以上 Agent 长跑、需要跨会话记忆 → 再引入本地 MCP 记忆服务（SQLite / Mem0 等）。
- 纯文本项目：`.ai/index.md` + `rg` 足够，不必上 tree-sitter 索引。
