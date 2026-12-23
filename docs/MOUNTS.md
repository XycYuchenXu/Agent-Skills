# 挂载点核查记录

> 核查日期：**2026-12-10**。方法：逐个客户端解析其自有代码/状态，找出**真正被扫描**的技能根；
> 目录存在与否不作为证据（旧脚本自己会创建目录，「目录在」证明不了任何事）。
>
> 两条规则：
> 1. 有代码证据才挂；
> 2. 客户端自己就读共享根 `~/.agents/skills` 的，**不再重复挂它的自有目录**，只在下表登记。

## 1. 当前挂载（7 个）

| 模式 | 客户端 | 路径 | 证据 |
|---|---|:--|:--|
| `dir` | 共享 agents 根 | `~/.agents/skills` | 见 §2，一处覆盖三个客户端 |
| `dir` | Claude Code | `~/.claude/skills` | Claude.app `join(homedir(), ".claude", "skills")`；不读 `.agents` |
| `dir` | Qoder IDE | `~/.qoder/skills` | `join(userHome, ".qoder", "skills")`；`.agents` 仅项目级 |
| `dir` | QoderWork | `~/.qoderwork/skills` | `join(homedir(), ".qoderwork", "skills")`；不读 `.agents` |
| `dir` | Antigravity | `~/.gemini/config/skills` | 原生 `language_server`：`~/.gemini/config/skills/<name>/`；`.agents` 仅 workspace 级 |
| `entries` | WorkBuddy | `~/.workbuddy/skills` | `.skill-list-cache.json` 397 条 `filePath` 全在此目录，无 `.agents` 来源 |
| `entries` | QwenWork | `~/.qwenworkcn/skills` | `skills.list` 日志确认扫描此目录；`isDirEntry()` 跟随目录软链（见 §8） |

## 2. 由共享根覆盖的客户端（不单独挂载，仅登记）

| 客户端 | 自有目录（本机已有但不再挂） | 它怎么读共享根 |
|---|:--|:--|
| OpenAI Codex | `~/.codex/skills` | 扫描脚本：`scan "$HOME/.agents/skills" user`，先于 `CODEX_HOME/skills` |
| DeepSeek Harness（原生 / TokenWorks / CLI） | `~/.dsh/skills` | `dsh-skill-filesystem` `roots()` 的 `user-agents` 根 |
| Kimi（桌面版 / Kimi Code） | `…/kimi-desktop/daimon-share/daimon/skills`、`~/.kimi-code/skills` | `@moonshot-ai/agent-core`：`USER_GENERIC_DIRS = [".agents/skills"]`（user 级） |

> 这三家都是「自有根 + 共享根」双根扫描。只挂共享根即可覆盖，且避免同一技能出现两份。
> 如果哪天上游版本去掉了对 `.agents/skills` 的支持，把对应自有目录加回 §1 的表即可。

## 3. 2026-12-10 删除的挂载（24 个）

| 批次 | 路径 | 判定 |
|---|---|---|
| 第一批（18 个） | `~/.gemini/antigravity/skills` | Antigravity 的状态目录，不是技能根（技能逻辑在原生 binary，Electron 壳里 `skill` 命中 0） |
| | `~/.cursor/skills` `~/.windsurf/skills` `~/.continue/skills` `~/.trae/skills` | 本机未安装，只有旧脚本建的软链 |
| | `~/.doubao/skills` `~/Doubao/skills` `AppSupport/Doubao/skills` | Doubao.app 全量检索 `skills` 命中 0 |
| | `~/.kimi/skills` `~/.kimi-work/skills` `AppSupport/Kimi/skills` `AppSupport/kimi-desktop/skills` | 旧 home / 仅产品命名 / 层级错误 |
| | `AppSupport/Qoder/skills` `AppSupport/QoderWork/skills` | 无任何引用 |
| | `AppSupport/dsh-desktop/harness/skills` `AppSupport/tokenworks-electron/dsh/skills` | 旧 DSH home，已被 `.agents` 覆盖 |
| | `~/.zcode/skills` `~/.copilot/skills` | 无扫描证据 |
| 第二批（6 个，被共享根覆盖） | `~/.codex/skills` | 读 `.agents`，重复 |
| | `~/.dsh/skills` | 读 `.agents`，重复 |
| | `…/daimon-share/daimon/skills` | Kimi 读 `.agents`，重复；该目录留给 Kimi 自带技能 |
| | `~/.kimi-code/skills` | Kimi 读 `.agents`，重复 |
| | `~/.codebuddy/skills` | 只在 WorkBuddy 的监视白名单里出现，不是技能扫描根，未验证 |

## 4. 有意不挂载

- **Qwen / 千问（旧桌面版）**：用户级没有技能根。App 自管 `…/Qianwen/qwen-agent/<instance>/skills`（云端清单 `.cloud-skills.json`），
  另有项目级 `<cwd>/.qwen-agent/skills` 与 `<cwd>/skills`。要加技能只能放进项目目录或走云端。
  注意：这与 2026-12-23 新增的 QwenWorkCN（`~/.qwenworkcn`）是两个产品，后者已挂载，见 §8。
- **Gemini.app**：无默认技能目录，只认用户在设置里选的文件夹与内置插件。
- **客户端内部目录**：`~/.codex/vendor_imports/skills`、`~/.vscode/extensions/**/skills` 等，属客户端自管。

## 5. 全局规则文件（共享协议层）

技能之外还有一层可共享物：全局规则文件。挂载点、证据与注意事项见
**[docs/GLOBAL-RULES.md](GLOBAL-RULES.md)**（脚本：`scripts/link_global_rules.py`，源：`~/.agents/AGENTS.md`）。
同一脚本把按需参考文档 [docs/PROJECT-CONTEXT.md](PROJECT-CONTEXT.md) 软链到
`~/.agents/references/project-context.md`。

## 6. 池的单一来源（2026-12-10 修复）

2026-12-05 有人在仓库外把 `all_skills/` 的 108 条软链全部改指向 `~/.cc-switch/skills/`（**真实目录**，内容为仓库副本）。
后果：6 个挂载点仍然"看起来正常"，但最终解析到副本而不是 `categories/`，仓库里的修改到不了客户端，
后续 9 个技能（基金/标书族）在副本里已漂移成旧版。

2026-12-10 处理：

1. 把 `~/.cc-switch/skills` 整目录移入废纸篓（可恢复），断掉副本；
2. 重跑 `scripts/rebuild_all_skills_and_index.py`，池内软链恢复为相对链 `../categories/<cat>/<name>` 与 `../meta/<name>`；
3. 当时脚本自动修复外指链接。当前版本遇到未知指向先报冲突，确认归属并处理后再重建。保留真实目录与客户端自管文件。

校验方式：`readlink all_skills/<name>` 应以 `../categories/` 或 `../meta/` 开头；
客户端侧 `os.path.realpath(~/.agents/skills/<name>/SKILL.md)` 应落在仓库的 `categories/` 内。

## 7. 维护

客户端升级可能改变扫描根。复核方法：在其 bundle/二进制里搜 `SKILL.md`/`skills` 的**路径拼接**，
只接受「代码里真的 join 出这个目录」的证据；确认后改 `scripts/link_all_agents.py` 并更新本文件。

## 8. QwenWorkCN 2.8.1（2026-12-23 补充）

- **路径**：`~/.qwenworkcn/skills`，`entries` 模式（目录内已有内置技能、17 个 `dingtalk-*` 技能及
  `.dws-skill-state.json`、`.temp`，不能整目录挂载）。
- **扫描证据**：
  - 运行日志 `~/Library/Application Support/QwenWorkCN/logs/202612221213/main.log`：
    `skills.list completed {"scanned":33,"afterProfileFilter":30,"final":30,"dir":"~/.qwenworkcn/skills"}`（日志中的家目录已缩写）。
  - `app.asar` 的 `out/main/main.js`：`getManagedSkillsDir()` 返回 `getQoderworkPath("skills")`；
    `isDirEntry()` 对 `Dirent.isSymbolicLink()` 走 `fs.stat` 跟随，故逐条目目录软链会被扫描。
  - 登录后技能 watcher 有两个根：托管目录与身份目录 `~/.qwenworkcn/v2/1/identities/<hash>/skills`（空）；
    `scanUserSkills()` 合并两者，同名时身份目录优先。
  - 项目级根另有 `<project>/.qoder/skills`；不扫描 `~/.agents/skills`（底层 CLI 的
    `loadSkillsFromAgentsDirectory` 在 SDK 模式默认关闭）。
- **运行时**：个人身份模式会把用户技能（含软链目录）按 `dereference: true` 复制进
  `~/.qwenworkcn/cache/identity-plugin-runtime/base-skills/<hash>`，再作为插件技能供 qoder-cli/opencode 读取；
  目录签名 `treeSignature` 跟随软链并取目标文件 stat，仓库内容变更可刷新缓存。
- **注意**：
  - 不要从 QwenWork 的 UI 对这些技能点禁用/编辑：`disableSkill` 会 `readFile` 后把 `disabled: true`
    写回 `~/.qwenworkcn/skills/<name>/SKILL.md`，`fs.writeFile` 会穿过软链改到本仓源文件。
  - 本仓技能缺 `name_zh`、`description_zh`、`argument-hint` 与 `.skill-metadata.yaml`，QwenWork 界面
    回退显示英文且没有推荐问法卡片，但不影响加载与调用。
  - 技能名与已装/内置技能无冲突；仅 `deep-research` 与未安装的市场技能同名，若从市场安装会冲突。
