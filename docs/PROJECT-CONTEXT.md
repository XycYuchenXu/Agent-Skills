# 项目级共享上下文维护参考（`project_ctx.py`）

> **按需读取**：仅在新项目/工作区初始化、迁移旧状态或 handoff 文档、目录或 unit 重构、`ensure` 识别不符、或需要手工登记/归档 unit 时阅读。正常推进项目只需按 `~/.agents/AGENTS.md` §1 运行 `ensure` 并读当前 unit 的 state。

## 1. 布局与解析

工作区根（任一层，支持嵌套）包含：

- `AGENTS.md` — 根指令 + 受管路由表（`<!-- project_ctx:managed:begin -->` 块）；已有自定义 `AGENTS.md` 原样保留，只替换受管块。
- `CLAUDE.md -> AGENTS.md` — 相对软链；已存在的 `CLAUDE.md` 不覆盖。
- `.ai/workspace.toml` — 显式 unit 表：`id`、`path`、`parent`，可选 `globs`；`[workspace]` 可用 `ignore = [...]` 排除不是执行单元的目录。
- `.ai/state/<id>/{handoff,decisions,dead_ends}.md`；`_workspace` 为工作区级 state。

unit 按工作区根下的最长路径匹配，路径任意深度、可嵌套；支持 `projects/foo`、`relation-induced-geometry/foo` 等任意布局。若上层工作区 manifest 明确把当前目录列为 unit，则从嵌套目录/嵌套 git 仓库进入时仍解析到上层工作区（避免嵌套 `.ai` 抢根）。旧项目遗留 `.ai/state/{handoff,decisions,dead_ends}.md` 会按 `ensure` 迁移并清理。

## 2. 旧状态与 handoff 迁移策略

`ensure` 每次都会扫描并执行以下幂等迁移：

- 根或 unit 内 `.ai/state/{handoff,decisions,dead_ends}.md`（以及曾初始化过的 unit 内 `.ai/state/_workspace/*.md`）并入 `.ai/state/<unit>/`：目标缺失或为骨架时直接接收；目标已有实质内容时追加（带迁移标记）；随后删除源文件并清理空旧目录。
- 仅处理精确文件名 `AGENT_HANDOFF.md`、`HANDOFF.md`（大小写不敏感、排除符号链接与隐藏/归档/数据/缓存等跳过目录）。按文件所在路径解析到 unit：
  - 目标 `handoff.md` 缺失或为骨架 → 吸收为 `handoff.md`；
  - 目标已有实质交接 → 以分隔标记并入 `handoff.md`。
  - 无论哪种情况，**旧文件直接删除**：不生成 `handoff_details.md` 之类副本，不留软链指针，不做备份。
- `STUDENT_RESEARCH_HANDOFF.md` 等非精确命名不自动迁移；若它承担项目交接职责，手工把内容归入 `handoff.md` / `decisions.md` / `dead_ends.md` 后再删除。
- 若旧文档含不属于 state 三类的内容（稳定项目说明、协议、公开文档），先迁入项目自身文档，再删除旧文档。
- 已存在的旧版符号链接或 `handoff_details.md` 不会被自动扫描；需手工把内容归并进 state 三类后删除。
- 新建 git 环境时把 `/.ai/`、`/AGENTS.md`、`/CLAUDE.md` 加入 `.gitignore`，让上下文/状态只留在本地；已有 git 仓库可用 `.git/info/exclude` 做同样的本地忽略，不改动已跟踪的 `.gitignore`。项目实际变更用有意义的 commit message 提交。

限制：`handoff.md` 长期应保持 < 40 行；`decisions.md`、`dead_ends.md` 只追加。自动合并只保证不丢信息，归并后的压缩和分类由 Agent 完成。

## 3. 目录重构协调

每次 `ensure` 调用 `reconcile_manifest`，重算并写回 manifest 与根 `AGENTS.md` 路由表：

1. **平移**：manifest 中路径不存在，但检测到唯一一个未认领、同名（basename 相同）的新目录 → 更新该 unit 的 `path`，state 跟随 unit id 不动。
2. **归档**：路径消失且无唯一同名候选 → 该 unit 的 state 目录移动到 `.ai/state/_archived/<id>`（重名加 `-2` 等序号），并从 manifest 移除。
3. **新增**：检测到未登记、且看起来像 unit 的目录（含 `.git` / `.ai`，或 README + 约定信号/代码文件）→ 自动登记，id 取目录名（冲突则加路径 slug），初始 parent 为 `_workspace`。匹配 `[workspace].ignore` 的目录及其子树不会登记。
4. **非 unit 排除**：背景资料、参考实现、教学材料、归档、只读材料或子组件目录不要当 unit；把相对路径加入 `[workspace].ignore`（如 `ignore = ["background", "slides", "simulations"]`），同时从 `units` 和 `.ai/state/` 删除即可，后续 `ensure` 不会重建。
5. **父级与路由**：按最长路径前缀重算 `parent`；根 `AGENTS.md` 受管块同步更新。
6. **嵌套 git 仓库**：仅把顶层目录作为工作区并用 manifest 登记嵌套仓库为 unit 时，不移动/不修改其 `.git`；嵌套目录中的旧 `.ai` 状态会迁入外层 state，旧空目录清理；嵌套仓库原本的未提交变更不由 `ensure` 处理。

自动检测只到工作区下两层（`max_depth=2`）且排除常见非 unit 目录名。若自动判断不符：

- 直接编辑 `.ai/workspace.toml` 修正 `path` / `parent` / `globs`，或运行 `add-unit --path <相对路径> --parent <父 unit>`；
- 想手工合并/恢复归档 state 时操作 `.ai/state/_archived/` 后重跑 `ensure`。

## 4. 常用命令

```bash
python3 ~/.agents/bin/project_ctx.py ensure --cwd "$PWD" [--dry-run] [--json]
python3 ~/.agents/bin/project_ctx.py status --cwd "$PWD" [--json]
python3 ~/.agents/bin/project_ctx.py add-unit --cwd <根> --path <相对路径> [--id ID] [--parent ID] [--glob PATTERN ...]
```

`ensure` 不覆盖已有 `AGENTS.md`、`CLAUDE.md` 和已有实质 state 文件（仅迁移/补骨架）；`--dry-run` 只列出计划动作。
