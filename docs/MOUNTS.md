# 挂载点核查记录

> 核查日期：**2026-12-10**。方法：逐个客户端解析其自有代码/状态，找出**真正被扫描**的技能根；
> 目录存在与否不作为证据（旧版脚本自己会创建目录，所以「目录在」证明不了任何事）。

## 1. 当前挂载（11 个，全部有代码证据）

| 模式 | 客户端 | 路径 | 证据 |
|---|---|:--|:--|
| `dir` | Claude Code | `~/.claude/skills` | Claude.app `join(homedir(), ".claude", "skills")`；另有项目级 `<proj>/.claude/skills` |
| `dir` | OpenAI Codex | `~/.codex/skills` | CodexCLI 扫描脚本 `scan "<CODEX_HOME 或 ~/.codex>/skills" user` |
| `dir` | 共享 agents 根 | `~/.agents/skills` | Codex 扫描 `$HOME/.agents/skills`；DSH `roots()` 的 user-agents；Kimi `USER_GENERIC_DIRS` |
| `dir` | DSH CLI | `~/.dsh/skills` | `dsh-skill-filesystem` `roots()`：`<dshHome>/skills`，`dshHome` 默认 `~/.dsh` |
| `dir` | Qoder IDE | `~/.qoder/skills` | `workbench.desktop.main.js`：`join(userHome, dataFolderName, "skills")`；项目级 `<folder>/.qoder/skills` |
| `dir` | QoderWork | `~/.qoderwork/skills` | `constants: join(homedir(), ".qoderwork", ...)`；用户级唯一根 |
| `dir` | Antigravity | `~/.gemini/config/skills` | 原生 `bin/language_server`：`~/.gemini/config/skills/<name>/`、`skills_paths`/`extra_skills_paths` |
| `dir` | CodeBuddy CLI | `~/.codebuddy/skills` | WorkBuddy 监视列表含 `~/.codebuddy/skills/` |
| `entries` | WorkBuddy | `~/.workbuddy/skills` | `.skill-list-cache.json` 的 `filePath` 指向其中 `SKILL.md`；目录内有自写 `.*_migration.json` |
| `entries` | Kimi 桌面版 | `~/Library/Application Support/kimi-desktop/daimon-share/daimon/skills` | 运行时 `config.toml`：`extra_skill_dirs`；目录内 15 个内置技能 |
| `entries` | Kimi Code CLI | `~/.kimi-code/skills` | `~/.kimi` 的 390 个技能于 2026-10-14 迁入；目录内有 `.system/` |

## 2. 2026-12-10 删除的挂载（18 个）

| 路径 | 判定 | 依据 |
|---|---|---|
| `~/.gemini/antigravity/skills` | 状态目录，非技能根 | Antigravity 技能逻辑在原生 `language_server`；Electron 壳 `skill` 命中 0 |
| `~/.cursor/skills` | 未安装 / 无证据 | 目录只有旧脚本建的软链，无客户端代码 |
| `~/.windsurf/skills` | 同上 | 同上 |
| `~/.continue/skills` | 同上 | 同上 |
| `~/.trae/skills` | 同上 | 同上 |
| `~/.doubao/skills` | 无技能目录逻辑 | Doubao.app 的 Resources 全量检索 `skills` 命中 0 |
| `~/Doubao/skills` | 同上 | 同上 |
| `~/Library/Application Support/Doubao/skills` | 同上 | 同上 |
| `~/.kimi/skills` | 已废弃的旧 home | 2026-10-14 迁移到 `~/.kimi-code`（`migration-report.json`：390 个技能） |
| `~/.kimi-work/skills` | 仅产品命名 | `kimi-work` 只出现在 IPC 通道名，从不是路径段 |
| `~/Library/Application Support/Kimi/skills` | 应用名不符 | Kimi 的 userData 是 `kimi-desktop`，无该目录引用 |
| `~/Library/Application Support/kimi-desktop/skills` | 层级错误 | 真实根是 `daimon-share/daimon/skills` |
| `~/Library/Application Support/Qoder/skills` | 无引用 | workbench 里 `Application Support` 只用于导入 Claude 配置 |
| `~/Library/Application Support/QoderWork/skills` | 无引用 | QoderWork 只用 `homedir()/.qoderwork` |
| `~/Library/Application Support/dsh-desktop/harness/skills` | 旧 home，重复 | DSH 家族统一读 `<home>/skills` 与 `~/.agents/skills`；已由后两者覆盖 |
| `~/Library/Application Support/tokenworks-electron/dsh/skills` | 同上 | 同上 |
| `~/.zcode/skills` | 未验证 | ZCode CLI 未安装、无扫描证据 |
| `~/.copilot/skills` | 未验证 | 本机 Copilot 无技能根证据 |

## 3. 有意不挂载

- **Qwen / 千问**：用户级没有技能根。App 自管 `…/Qianwen/qwen-agent/<instance>/skills`（云端清单 `.cloud-skills.json` 驱动），
  另外会读项目级 `<cwd>/.qwen-agent/skills` 与 `<cwd>/skills`。要给它加技能，只能放进项目目录或走云端。
- **Gemini.app**：没有默认技能目录，只认用户自己在设置里选的文件夹与内置插件（`BundledPlugins.bundle`）。
- **客户端内部目录**：`~/.codex/vendor_imports/skills`、`~/.vscode/extensions/**/skills`、
  `~/Library/Application Support/*/…/skills` 等，属于客户端自管，不干预。

## 4. 维护

客户端升级可能改变扫描根。复核方法：在该客户端 bundle 里搜索 `SKILL.md`/`skills` 的**路径拼接**，
只接受「代码里真的 join 出这个目录」的证据；确认后再改 `scripts/link_all_agents.py` 并更新本文件。
