# 多 Agent 适配与仓库治理检查清单

## 1. 客户端上下文注入预算

分别度量目录字段与按需读取的正文。客户端的实际加载范围要从当次环境核对。
历史约 44 KB 的估计不能代替当前客户端的实测结果。
- **预算标准**：
  - 单条 `description` ≤ 240–250 字符，单行，包含 `Triggers:` 中英双语关键词；
  - 全部已挂载技能拼接后的目录文本控制在客户端上限的 75%–80% 以内（预留 ~10 KB 安全余量）。

## 2. 严格 YAML Frontmatter 规范

- 必须以 `---` 开头和结尾，包含非空 kebab-case `name`（与目录名一致）和 `description`。
- 禁止重复键（如出现两个 `description:`，部分客户端会直接抛 `Map keys must be unique` 并静默丢弃）。
- 禁止双引号字符串内出现未转义的 `"` 或非法反斜杠（如 `\C`、`\e`）。
- 优先使用 `yaml.safe_dump(..., allow_unicode=True, sort_keys=False, width=10000)` 序列化，并立即用 `scripts/verify_skills.py` 验证。

## 3. 跨端软链挂载规范

- **双层手写源**：`categories/<NN>_<Category>/<skill>/`（领域技能）与 `meta/<skill>/`（独立于全部领域分类的元技能）；**生成物**：`all_skills/`。
- **保护 `.system/`**：重建 `all_skills/` 时只能逐条清理指向 `categories/` 与 `meta/` 的失效软链，绝不可 `shutil.rmtree(all_skills)`。
- **两类挂载模式**：
  - `dir` 整体链接纯技能目录。扫描证据见 [挂载记录](../../../docs/MOUNTS.md)。
  - `entries` 保留客户端自管文件，只链接各个技能。
- 改动目录后重建共享池。挂载预览若提示冲突，先核对原目标和归属。只在部署范围内应用变动。
  ```bash
  python3 scripts/rebuild_all_skills_and_index.py
  python3 scripts/link_all_agents.py --dry-run
  ```
- 检查 `all_skills/` 下不得存在带空格或带数字后缀的 macOS 副本软链（如 `skill-name 2`）。
- 不得擅自安装后台定时自动更新任务或守护进程。

## 4. 许可隔离与隐私扫描

- **许可纯洁性**：`MIT` / `Apache-2.0` 技能中不得直接复制 `CC-BY-NC-SA-4.0` 正文；新增仓库原创技能默认标注 `license: CC-BY-NC-SA-4.0`。
- **禁止私人路径**：任何受版本控制的文件内不得出现真实个人家目录路径（`/Users/<username>/`），一律使用 `~/` 或 `/Users/yourname/`。

## 5. 去时效化分诊清单（Evergreen De-Dating）

| 类别 | 判定 | 处理方式 |
|---|---|---|
| 核心长效规则（结构约束、评审逻辑、通用方法论） | **直接保留** | 保持原样 |
| 有价值的近年动向、经验量级与政策范例（改革试点趋势、规模量级、五年规划示例、顶会近年材料要求） | **参考锚点 + 核验** | 以“近年动向/经验量级参考 + 当年度官方指南/CFP 核验”语态保留，搭配相对窗口 |
| 外部易变资产（年度会议 `.sty` 模板、年度项目指南） | **提供获取渠道** | 移除静态过期副本，提供官方门户、Git 仓库、检索关键词与下载后校验步骤 |
| 纯一次性过期噪音（单年精确统计、单届具体日历天、失效引用、临时备份） | **直接删除** | 彻底清理 |
| 学术引用年份、`PRISMA 2020` 等标准名、版权声明、测试样例、API 破坏性变更版本 | **豁免保留** | 保持原样，不误删 |

## 6. 发布前全量门禁（与 CI 一致）

实施后执行本地检查。发布前确认新增文件已被扫描，授权推送后用 `gh run list --limit 3` 核验远端 CI。

```bash
python3 scripts/rebuild_all_skills_and_index.py
python3 -m unittest discover -s tests
python3 scripts/audit.py --json > licenses.json
python3 scripts/audit.py --markdown > docs/license-matrix.md
python3 scripts/verify_skills.py
python3 scripts/check_docs.py
python3 scripts/audit.py --check
python3 scripts/prepublish_scan.py --check
```
