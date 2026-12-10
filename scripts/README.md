# scripts/ —— 仓库工具说明

> 8 个脚本，按「改内容 → 建池 → 校验 → 挂载 → 审计」的顺序使用。CI 跑的就是这里的同名命令。
> 所有脚本都以仓库根为基准（由 `__file__` 推两级），可从任意目录运行，均幂等。

## 1. 一览

| 脚本 | 作用 | 何时跑 | CI |
|---|---|---|:--:|
| `rebuild_all_skills_and_index.py` | 重建 `all_skills/` 扁平软链池（相对链）+ 生成 `docs/SKILLS_INDEX.md`；含断链清理、外指软链自愈、同名副本拦截 | 增删/改名技能后 | 是 |
| `verify_skills.py` | 严格校验：frontmatter 严格 YAML、`name` kebab-case 且与目录同名、池与分类一致、无空格/异名条目 | 每次改动 | 是 |
| `audit.py` | 许可 + 来源 + 合规三合一（见 §2） | 改许可/来源/新增第三方内容后 | 是 |
| `check_docs.py` | 文档一致性：锚点、相对链接、表格、分类计数、归属覆盖 | 改文档后 | 是 |
| `prepublish_scan.py` | 开源前扫描：个人信息、邮箱、专有许可、疑似密钥、大文件 | 对外发布前 | 建议 |
| `link_all_agents.py` | 把技能池挂到各客户端 skills 目录（`dir` / `entries` 两种模式） | 换机器、加客户端、改挂载表后 | — |
| `link_global_rules.py` | 把 `~/.agents/AGENTS.md` 挂到各客户端全局规则位置 | 换机器、改协议后 | — |
| `normalize_discovery.py` | 去重同名发现项（被 `rebuild` 与 `link_all_agents` 导入，一般不单独跑） | 由上游脚本调用 | — |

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
python3 scripts/rebuild_all_skills_and_index.py && python3 scripts/verify_skills.py

# 增删技能 / 改分类（顺带刷新两个生成物）
python3 scripts/rebuild_all_skills_and_index.py
python3 scripts/audit.py --json > licenses.json
python3 scripts/audit.py --markdown > docs/license-matrix.md
python3 scripts/verify_skills.py && python3 scripts/check_docs.py

# 换机器 / 新增客户端
python3 scripts/link_all_agents.py --dry-run    # 先看会动哪些目录
python3 scripts/link_all_agents.py
python3 scripts/link_global_rules.py

# 对外发布前
python3 scripts/prepublish_scan.py --check
python3 scripts/audit.py --check
```

## 4. 约定

- **池只放指针**：`all_skills/<name>` 必须是指向 `../categories/…` 或 `../meta/…` 的相对软链，
  不得是副本。`rebuild` 会把指向仓库之外的软链自愈回来（2026-12 曾有 `.cc-switch` 副本导致所有客户端读到漂移版本）。
- **脚本不写技能内容**：所有脚本只读技能文件；唯一会写的产物是 `all_skills/`、`docs/SKILLS_INDEX.md`、
  `licenses.json`、`docs/license-matrix.md`。
- **挂载表即事实**：客户端路径必须有代码证据才能进表，核查记录见 `docs/MOUNTS.md`；
  全局规则文件的证据与坑见 `docs/GLOBAL-RULES.md`。
