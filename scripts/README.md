# scripts/ —— 仓库工具说明

> **可选维护工具**：本目录下的 11 个脚本主要用于 macOS / Linux 多客户端软链挂载、项目上下文初始化与仓库发布前校验。如果只是直接复用单个技能文件，或让本机 Agent（含 Windows）学习本库架构并本地化，**无需运行这些脚本**。
> 所有脚本都以仓库根为基准（由 `__file__` 推两级），可从任意目录运行，均幂等。

## 1. 一览

| 脚本 | 作用 | 何时跑 | CI |
|---|---|---|:--:|
| `rebuild_all_skills_and_index.py` | 按源码创建缺失的池链接并生成索引。对冲突和残留先报告，保留现场 | 增删或改名后 | 核心（临时建池） |
| `child_topics.py` | 核对子文档主题、直达词和候选专名，`--write` 更新对照表 | 子文档或触发词变化后 | 核心阻塞 |
| `discovery.py` | 检查父子词例和技能内参考路径，`--find 关键词` 从子文档反查入口，`--write` 更新已链接的本地目录 | 改说明或参考资料后 | 核心阻塞 |
| `verify_skills.py` | 严格校验：frontmatter 严格 YAML、`name` kebab-case 且与目录同名、池与分类一致、无空格/异名条目 | 每次改动 | 核心阻塞 |
| `audit.py` | 许可 + 来源 + 合规三合一（见 §2） | 改许可/来源/新增第三方内容后 | 核心阻塞（`--check`） |
| `check_docs.py` | 文档一致性：锚点、相对链接、表格、分类计数、归属覆盖 | 改文档后 | 非阻塞提示 |
| `prepublish_scan.py` | 开源前扫描：个人信息、邮箱、专有许可、疑似密钥、大文件 | 对外发布前 | 核心阻塞（`--check`） |
| `link_all_agents.py` | 把技能池挂到各客户端 skills 目录（`dir` / `entries` 两种模式） | 换机器、加客户端、改挂载表后 | 改动脚本时单测 |
| `link_global_rules.py` | 把 `~/.agents/AGENTS.md` 挂到各客户端全局规则位置 | 换机器、改协议后 | 改动脚本时单测 |
| `project_ctx.py` | 幂等初始化/查看项目级共享上下文（`.ai/workspace.toml`、unit 状态、根 AGENTS/CLAUDE 链接） | 首次进入项目、登记新 unit | 改动脚本时单测 |
| `normalize_discovery.py` | 只读列出池冲突、缺链和原生重名，不改变共享源 | 诊断时 | — |

## 2. `audit.py` 三个视角

2026-12 之前是三个脚本（`audit_licenses.py` / `audit_provenance.py` 加手工对照），现已合并为一个入口：

```bash
python3 scripts/audit.py                # 许可摘要：ok / restricted / needs-review / blocked
python3 scripts/audit.py --json         # 写 licenses.json（CI 校验）
python3 scripts/audit.py --markdown     # 写 docs/license-matrix.md（CI 校验）
python3 scripts/audit.py --check        # 有 blocked 项时 exit 1
python3 scripts/audit.py --provenance   # 按上游来源分组报告
python3 scripts/audit.py --provenance --json   # 来源分组 JSON（机器可读）
python3 scripts/audit.py --provenance --local  # 只列无上游声明的本地技能
```

许可策略表（`SUITE_POLICY`）与上游名单（`SUITES` / `AUTHOR_RULES`）都在同一个文件里，
新增上游只需改一处。

## 3. 典型流程

```bash
# 改了技能内容
python3 scripts/discovery.py --write
python3 scripts/child_topics.py --write
python3 scripts/rebuild_all_skills_and_index.py && python3 scripts/verify_skills.py

# 增删技能 / 改分类（顺带刷新两个生成物）
python3 scripts/rebuild_all_skills_and_index.py
python3 scripts/audit.py --json > licenses.json
python3 scripts/audit.py --markdown > docs/license-matrix.md
python3 scripts/verify_skills.py && python3 scripts/check_docs.py

# 换机器 / 新增客户端
python3 scripts/link_all_agents.py --target shared --dry-run
python3 scripts/link_all_agents.py --target shared
# 可重复指定 --target，不指定时选全部六项。已有实体目录逐项挂载。
# 全局协议选装，预览后再决定是否应用
python3 scripts/link_global_rules.py --dry-run

# 项目级上下文（首次或登记新 unit）；迁移/重构细则见 docs/PROJECT-CONTEXT.md
python3 scripts/project_ctx.py ensure --cwd <项目目录> --dry-run
python3 scripts/project_ctx.py status --cwd <项目目录>
python3 scripts/project_ctx.py add-unit --cwd <项目目录> --path <相对路径>
python3 scripts/project_ctx.py prune --cwd <项目目录> [--dry-run]

# 对外发布前
python3 scripts/prepublish_scan.py --check
python3 scripts/audit.py --check
```

## 4. 约定

- **池只放指针**：`all_skills/<name>` 必须是指向 `../categories/…` 或 `../meta/…` 的相对软链，
  不得是副本。发现旧链、同名实体或外指副本时先核对归属，在已确认的范围内解决冲突再重建。
- **检查与应用分离**：预览和检查不创建目录。实际挂载只补缺失链接，Claude 保留原有正文并追加导入。冲突须单独核实。
- **清理范围**：`--purge-dangling` 只清理逐项模式中明确指向本池同名目标的断链。池内未知或过期项单独核查。
- **挂载表即事实**：客户端路径必须有代码证据才能进表，核查记录见 `docs/MOUNTS.md`；
  全局规则文件的证据与坑见 `docs/GLOBAL-RULES.md`。
