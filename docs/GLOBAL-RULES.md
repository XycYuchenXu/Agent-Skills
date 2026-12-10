# 全局规则文件（共享协议层）

> 技能之外的第二类共享物：**一份全局规则文件**，软链进各客户端的「全局自动加载」位置。
> 安装脚本：`scripts/link_global_rules.py`（幂等，支持 `--dry-run` / `--check`）。
> 手写源：`~/.agents/AGENTS.md`；仓库内同内容模板：`templates/AGENTS.md`。

## 1. 挂载点与证据

| 模式 | 客户端 | 挂载点 | 证据 |
|---|---|---|:--|
| 无需挂载 | DeepSeek Harness | `~/.dsh/AGENTS.md`、`~/.agents/AGENTS.md` | `dsh-agent-instructions`：用户级根含 `dshHome` 与 `agentsHome`，两处都读 |
| `symlink` | Codex | `~/.codex/AGENTS.md` | 二进制：`codex-home/src/instructions/mod.rs`、`Failed to read global AGENTS.md instructions from` |
| `symlink` | Antigravity | `~/.gemini/config/rules/00-shared.md` | `language_server`：全局 customization root 下的 `rules/`，或独立 `AGENTS.md` / `GEMINI.md` |
| `symlink` | WorkBuddy | `~/.codebuddy/rules/00-shared.md` | asar：`renderProjectRulesXml` —「Project and user rules discovered under .codebuddy/rules/」|
| `import` | Claude Code | `~/.claude/CLAUDE.md` 内一行 `@/…/.agents/AGENTS.md` | Claude 只读 `CLAUDE.md`（支持 `@path` include），不读 `AGENTS.md` |

## 2. 与技能挂载的差别

- 技能是**目录被 glob 扫**，所以整目录软链；规则是**文件按固定路径读**，所以是单文件软链或一行 include。
- 客户端不会写这些全局文件（它写的是项目级 `CODEBUDDY.md`、项目 `AGENTS.md`），所以软链安全。
- 项目层 `AGENTS.md` 仍然按项目写，**不要软链**——它本来就该随项目走。
- 同机语义一致：技能共享根是 `~/.agents/skills/`，规则源是 `~/.agents/AGENTS.md`，都归在 `~/.agents`。

## 3. 注意

- **同一目录别同时放 `AGENTS.md` 和 `CLAUDE.md`**：DSH 候选表是 `[AGENTS.md, CLAUDE.md]`，两份都会加载。
- 体积上限不同：Antigravity 超 20k tokens 会降级为按需指针；DSH 有 `maxBytes` 与单源 1 MB 上限。源文件控制在 60 行内。
- Claude 若某版本不认 `@` include，改成软链即可：`ln -sf ~/.agents/AGENTS.md ~/.claude/CLAUDE.md`。
- 升级后复核：在客户端 bundle 里找「全局根 + AGENTS.md / rules」的路径拼接，只认代码证据（与技能根同法）。

## 4. 使用约定（源文件内容）

`~/.agents/AGENTS.md` 定义的是**跨 Agent 的协作协议**，不是项目知识：

1. 开工先读项目根 `.ai/index.md` 与 `.ai/state/{handoff,decisions,dead_ends}.md`；
2. 混合 `.tex` / `.md` / `R` / `.py` 项目按行号读片段，不整篇灌；
3. 用户说 `handoff` 时写回交接（`handoff.md` 覆盖、`decisions.md` 与 `dead_ends.md` 追加）；
4. 多 Agent 同目录时禁用 `git stash` / `git clean` / `git reset --hard` / `git checkout -- .`；
5. 4+ Agent 长跑再考虑上本地 MCP 记忆服务。

项目专属内容（入口文件、编译命令、数据路径）写进各项目自己的 `AGENTS.md`，不要塞进全局文件。
