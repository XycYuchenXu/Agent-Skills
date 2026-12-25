# 全机共享的 Agent 协议

> 全局规则源为 `~/.agents/AGENTS.md`。各端直接读取、通过软链读取或由 Claude 导入。修改源文件，保留客户端入口。
> 规则和技能的挂载方式见 Agent Skills 仓库的 `docs/GLOBAL-RULES.md` 与 `docs/MOUNTS.md`。

## 0. 全局约定

- 共享技能入口为 `~/.agents/skills/`，客户端也可通过各自的挂载点访问同一来源。不要另建同名技能副本，也不要把技能内容抄进本文件。
- 修改文件前检查项目根到目标目录的适用指令。同一层优先采用客户端支持的覆盖文件，更具体的项目约定优先。
- 同一层不要放两份内容不同的 `AGENTS.md` 与 `CLAUDE.md`（有的客户端会两份都加载）；需要时用相对软链 `CLAUDE.md -> AGENTS.md`，客户端会按相同内容去重。

## 1. 项目自举与共享上下文

进入项目目录（有 `.git` / 项目标记）后，回答前先运行 `python3 ~/.agents/bin/project_ctx.py ensure --cwd "$PWD"`；它幂等创建根 `AGENTS.md`、`CLAUDE.md -> AGENTS.md`、`.ai/workspace.toml` 与当前执行 unit 的 state，不覆盖已有文件。先读共享上下文（不存在的文件跳过），再决定是否扫描目录：

1. `.ai/index.md` — 文件地图（章节、标签、函数签名、行号），存在先读。
2. 当前执行 unit 的 `.ai/state/<unit>/handoff.md` — 上一个 Agent 留下的交接（< 40 行）。
3. `.ai/state/<unit>/decisions.md` — 已定结论（只追加）；`dead_ends.md` — 已失败的做法（不要重试），按需读。

- 当前执行子项目按 `.ai/workspace.toml` 中最长路径匹配（任意深度、可嵌套）；`projects/`、`relation-induced-geometry/` 这类多层工作区里，程序级与方向级各有 state。跨共享目录归父级／程序级 unit。
- 未登记的 unit 用 `python3 ~/.agents/bin/project_ctx.py add-unit --path <相对路径> --parent <父 unit>` 登记。除 `ensure` 生成的骨架外，不要自行补空 state 文件。
- 迁移旧状态/handoff、目录重构或 `ensure` 识别不符时，按需读 `~/.agents/references/project-context.md`；正常推进不需要读。

### 项目推进中的主动评审

每次开发或推进项目时，主 Agent 主动判断现有主稿（如 TeX、Word、Markdown）的独立评读能否改变下一步决策。若能，例如需要取舍研究方向、证明、实验或核心叙事，直接调用 `academic-paper-reviewer` 的 **Development review** 分支，无需用户点名或另行确认。宿主允许时请一位无历史上下文的只读子 Agent 评读，主 Agent 核实取舍后继续推进。无主稿、常规小改、同一问题无新证据或用户要求单独工作时跳过。评审子 Agent 不递归委派。

## 2. 读文件纪律（混合 .tex / .md / R / Python 项目）

- 先用 `rg -n` 或 `.ai/index.md` 定位，再按行号读片段；不要整篇读入上千行的 `.tex`、`.md` 或分析脚本。
- LaTeX：用 `\label{...}`、`\section` 当锚点；改公式优先最小 diff，别整段重排。
- R / Python：先看函数签名与 `source()`、`import` 关系，再决定读哪个函数体。
- 默认跳过构建产物、缓存和大数据。按用户要求或为验收交付件、排障，只查看相关图件、必要日志片段或小样本。

## 3. 收工交接（触发词：handoff）

用户要求 `handoff` 或项目成果达到里程碑时，在授权范围内写回当前 unit 的 `.ai/state/`。只读巡检、临时输出和仅限项目外的计划不触发交接。

- **覆盖** `.ai/state/<unit>/handoff.md`（< 40 行）：当前目标 / 改动的文件 / 跑过的检查 / 未决问题 / 下一步。
- **追加** `.ai/state/<unit>/decisions.md`：每条以 `## YYYY-MM-DD ...` 开头，写清定下来的写法与理由；被推翻的旧决定标 `superseded`。跨 unit／共享资产的结论追加到父级 unit；仍长期有效的标题加 `[长期]`。
- **追加** `.ai/state/<unit>/dead_ends.md`：同上日期格式，记录失败的尝试与原因，避免下一个 Agent 重试。
- **清理** 交接时运行 `python3 ~/.agents/bin/project_ctx.py prune --cwd "$PWD"`：保留最近 7 天全部记录与最近 10 条中较多者，`[长期]` 和无日期条目始终保留且不计入上限；非长期项最多 50 条。清理前把仍有效的旧结论并入 handoff 或标 `[长期]`。

其余时机不要往 `.ai/` 写东西；不得覆盖其他 unit 的状态。

## 4. 多 Agent 并发安全

- 假定同一目录还有别的 Agent 在跑：未经用户明确确认，不要 `git stash`、`git clean`、`git reset --hard`、`git checkout -- .`。
- 不要回滚不属于本次会话的未提交改动，也不要整文件重写别人刚改过的文件。
- 大改动拆成小步提交，写清范围。推送、发布或对外发送须有用户授权。

## 5. 本机个人约定

- LaTeX 学术稿：行内公式用 `$...$`，不用 `\(...\)`。
- 段落内与公式环境内不要无必要换行；LaTeX 源码保持紧凑，除非换行能改善结构或可读性。
