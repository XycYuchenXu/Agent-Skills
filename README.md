<!-- 全量索引由 scripts/rebuild_all_skills_and_index.py 生成 -->
<div align="center">

# 🧠 Universal Agent Skills

**108 个技能 · 10 个对象分类 + 1 项独立元技能 (`meta/`) · 一处维护，全机客户端共享的精简技能中枢**

[![Skills](https://img.shields.io/badge/skills-108-4f8cff?style=flat-square)](#categories)
[![Categories](https://img.shields.io/badge/categories-10%2Bmeta-7c5cff?style=flat-square)](#categories)
[![Verified](https://img.shields.io/badge/frontmatter-108%2F108%20passing-2ecc71?style=flat-square)](#verify)
[![Mounts](https://img.shields.io/badge/mount_points-30-ff9f43?style=flat-square)](#mounts)
[![Metadata](https://img.shields.io/badge/metadata-~27.0%20KB-e67e22?style=flat-square)](#why)
[![Python](https://img.shields.io/badge/python-3.9%E2%80%943.13-3776ab?style=flat-square&logo=python&logoColor=white)](#quickstart)
[![License](https://img.shields.io/badge/license-CC%20BY--NC--SA%204.0-lightgrey?style=flat-square)](LICENSE)
[![Status](https://img.shields.io/badge/status-open--source%20prep-d97706?style=flat-square)](docs/OPEN-SOURCE-READINESS.md)

[为什么](#why) · [快速开始](#quickstart) · [架构](#arch) · [挂载](#mounts) · [分类](#categories) · [来源](#provenance) · [开源状态](#readiness) · [致谢](#ack)

</div>

---

> [!TIP]
> **一条规则只有一个主人。** 技能按「这条规则作用在什么东西上」切分——一段文字、一份稿子、一个估计量、
> 一份申报书、一次代码审查——而不是按任务或产品打包。因此同一条规则只写一次，跨任务复用，
> 也不会因为新增一个场景就要复制一份技能。

> [!IMPORTANT]
> **已公开发布**：<https://github.com/XycYuchenXu/Agent-Skills>。
> **整仓许可是 CC BY-NC-SA 4.0**（不可商用；改编须同许可；须署名）。
> 部分第三方技能保留各自的 MIT / Apache-2.0 / CC BY 4.0 许可，单独使用这些组件时按其自身条款；明细见 [docs/license-matrix.md](docs/license-matrix.md)。

## <a id="why"></a>🎯 为什么是 108 个

108 个技能由 **10 个按作用对象分层的领域分类（107 项）** 与 **1 项独立元技能 `meta/skill-library-architecture`** 构成，覆盖从文本编辑原语到交付件的完整科研链路：
文本 → 稿件与 LaTeX → 审稿与回复 → 文献与研究设计 → 统计与数学理论 → 计量因果推断 →
统计计算与机器学习 → 基金申报 → 交付件与视觉产物 → 代码与工作流纪律，外加专用于治理技能库自身文档的独立元技能。

技能目录只读 frontmatter，`name` + `description` 合计约 27.0 KB，全量加载不会被客户端截断。

<details>
<summary><b>更细的预算口径</b>（点击展开）</summary>

| 口径 | 实测 |
|---|---|
| `name` + `description` 文本 | ≈ 27.0 KB（客户端目录开销的主体） |
| 完整 frontmatter（含 `license` / `tags` / `allowed-tools` / `description_zh`） | ≈ 70.7 KB |
| 技能正文（108 个 `SKILL.md`） | ≈ 1.20 MB，全部按需加载、不进目录 |

正文不占目录预算：客户端只读 frontmatter 建目录，正文在技能被调用时才读取。
</details>

## <a id="quickstart"></a>🚀 快速开始

```bash
git clone https://github.com/XycYuchenXu/Agent-Skills.git "Agent Skills"
cd "Agent Skills"

python3 scripts/rebuild_all_skills_and_index.py   # 1) 生成软链池 + 索引
python3 scripts/verify_skills.py                  # 2) 校验（应 108/108 通过）
python3 scripts/link_all_agents.py                # 3) 挂到本机各 Agent（幂等）
```

交互式挂载（菜单选择单个生态）：

```bash
bash scripts/link_to_agents.sh     # 4) DSH / Qoder / Kimi / 豆包 / 编辑器 … 逐项选择
```

> [!IMPORTANT]
> 客户端解析 frontmatter 失败时**不会报错，只会静默丢弃整个技能**。
> 重复键、双引号内裸引号、`\C` 这类非法转义都会让技能消失——提交前务必跑 `verify_skills.py`。

<details>
<summary><b>依赖与环境</b></summary>

- Python 3.9+，唯一第三方依赖是 `PyYAML`（缺失时校验器退回启发式解析并给出提示）。
- 挂载只创建**软链**，不复制内容；删除软链即可卸载，技能本体不受影响。
- `all_skills/` 是纯生成物，被 `.gitignore` 忽略，可随时重建；`docs/SKILLS_INDEX.md` 已入库以便直接在 GitHub 浏览，其新鲜度由 CI 校验。
</details>

## <a id="arch"></a>🏗 架构：一份手写源，两种挂载方式

```mermaid
flowchart LR
    subgraph SRC["双层手写源"]
        C["categories/<br/>10 类 × 107 技能"]
        M["meta/<br/>1 项独立元技能"]
        S["scripts/<br/>rebuild · verify · link · audit"]
    end
    subgraph GEN["生成物"]
        A["all_skills/<br/>扁平软链池"]
        I["docs/SKILLS_INDEX.md"]
    end
    C --> S
    M --> S
    S -->|rebuild| A
    S -->|rebuild| I
    A -->|"dir × 28"| D1["Claude Code · Codex · DSH<br/>Qoder · Kimi · Cursor · ZCode …"]
    A -->|"entries × 2"| D2["WorkBuddy · Kimi Code<br/>（自带状态文件的客户端）"]
```

`categories/`（领域技能）与 `meta/`（独立元技能）是手写源；`all_skills/` 是生成物，客户端只需把自己的 skills 目录指向它。

## <a id="mounts"></a>🔌 挂载覆盖

`scripts/link_all_agents.py` 是唯一的挂载实现，**30 个挂载点**，两种模式：

| 模式 | 做法 | 用在 |
|---|---|---|
| `dir` | 把 `<root>` 整体软链到 `all_skills/` | 客户端把该目录当作纯技能目录 |
| `entries` | 在 `<root>` 内逐技能建软链，目录里其余文件原样保留 | 客户端在 skills 目录内保存自身状态 |

> [!NOTE]
> `entries` 不是可选项：WorkBuddy 会往 `~/.workbuddy/skills/` 写 `.*_migration.json`，Kimi Code 在
> `~/.kimi-code/skills/.system/` 保留内置技能。整目录软链会把这两处状态挤进 `all_skills/` 污染共享池。

<details>
<summary><b>全部 30 个挂载点</b>（点击展开）</summary>

| 模式 | 客户端 | 路径 |
|---|:--|:--|
| `dir` | Claude Code | <code>~/.claude/skills</code> |
| `dir` | OpenAI Codex | <code>~/.codex/skills</code> |
| `dir` | Gemini CLI | <code>~/.gemini/config/skills</code> |
| `dir` | Antigravity | <code>~/.gemini/antigravity/skills</code> |
| `dir` | DSH Desktop | <code>~/Library/Application Support/dsh-desktop/harness/skills</code> |
| `dir` | DSH TokenWorks Desktop | <code>~/Library/Application Support/tokenworks-electron/dsh/skills</code> |
| `dir` | DSH CLI Default | <code>~/.dsh/skills</code> |
| `dir` | DeepSeek Harness Root | <code>~/Documents/deepseek-harness/skills</code> |
| `dir` | DeepSeek Harness Workspace | <code>~/Documents/deepseek-harness/default-workspace/skills</code> |
| `dir` | Qoder Home | <code>~/.qoder/skills</code> |
| `dir` | Qoder AppSupport | <code>~/Library/Application Support/Qoder/skills</code> |
| `dir` | QoderWork Home | <code>~/.qoderwork/skills</code> |
| `dir` | QoderWork AppSupport | <code>~/Library/Application Support/QoderWork/skills</code> |
| `dir` | Kimi Home | <code>~/.kimi/skills</code> |
| `dir` | Kimi Work | <code>~/.kimi-work/skills</code> |
| `dir` | Kimi AppSupport | <code>~/Library/Application Support/Kimi/skills</code> |
| `dir` | Kimi Desktop AppSupport | <code>~/Library/Application Support/kimi-desktop/skills</code> |
| `dir` | Doubao Home | <code>~/.doubao/skills</code> |
| `dir` | Doubao AppSupport | <code>~/Library/Application Support/Doubao/skills</code> |
| `dir` | Cursor IDE | <code>~/.cursor/skills</code> |
| `dir` | Windsurf IDE | <code>~/.windsurf/skills</code> |
| `dir` | Continue Extension | <code>~/.continue/skills</code> |
| `dir` | Trae IDE | <code>~/.trae/skills</code> |
| `dir` | ZCode | <code>~/.zcode/skills</code> |
| `dir` | Shared agents root | <code>~/.agents/skills</code> |
| `dir` | CodeBuddy CLI | <code>~/.codebuddy/skills</code> |
| `dir` | GitHub Copilot CLI | <code>~/.copilot/skills</code> |
| `dir` | Doubao CLI home | <code>~/Doubao/skills</code> |
| `entries` | WorkBuddy | <code>~/.workbuddy/skills</code> |
| `entries` | Kimi Code | <code>~/.kimi-code/skills</code> |

</details>

常用命令：

```bash
python3 scripts/link_all_agents.py                  # 全量，幂等
python3 scripts/link_all_agents.py --group extra    # 只补挂后加入的客户端
python3 scripts/link_all_agents.py --dry-run        # 只报告，不动文件系统
python3 scripts/link_all_agents.py --purge-dangling # entries 模式顺带清理断链
```

<details>
<summary><b>客户端调研结论</b>（Qwen 为何不挂、哪些路径被明确排除）</summary>

**Qwen 桌面版（实测 5.2.0.298）不挂载。** 它的 Agent 技能来自
`~/Library/Application Support/Qianwen/qwen-agent/<instance>/skills/`，由云端清单驱动
（`.cloud-skills.json` 含 `lastSync` / `marketDiff` / `recordRevisionCounter`）。
探针实验：放入 `zz-probe-qwen-skills/SKILL.md` 并重启后，探针目录存活、云端清单不变，
但客户端**没有读取任何 `SKILL.md`**（atime 未更新），日志里 `skill.localList` 也没有它——
该目录不是「放进去就会被加载」的投放根。原三条候选路径 2026-09-29 建链后从未被解析，已删除。

**明确不挂载**：`~/.vscode/extensions/**/skills`（第三方扩展自带）、`~/.codex/vendor_imports/skills`
与 `~/.codex/memories/skills`（Codex 内部）、`~/.gemini/antigravity/builtin/skills`（内置）、
`~/.vscode/agent-plugins/**`（同步缓存）、`~/Library/Application Support/*/…/skills`（客户端内部嵌套）、
`~/.taobao/*/skills`（非 Agent）。

**已清除的旧残留**：`~/.config/agents/skills`（2026-07-31 创建）曾装一份 `latex-editing-standards`，
2026-11-11 复核无客户端发现根、无引用、无进程持有，且规则已被池内技能覆盖，整目录移入废纸篓。
</details>

## <a id="categories"></a>🗂 分类：按作用对象切分

| # | 分类 | 作用对象 | 技能数 |
|:--:|:--|:--|--:|
| 01 | [`Text_Editing_Primitives`](categories/01_Text_Editing_Primitives) | 一段既有文本（词 / 句 / 段 / 标题 / 标点 / 语域 / 主张强度） | 14 |
| 02 | [`Manuscript_and_LaTeX`](categories/02_Manuscript_and_LaTeX) | 一份学术稿件与 LaTeX 源码（结构、章节、公式、表格与排版机制） | 10 |
| 03 | [`Review_and_Rebuttal`](categories/03_Review_and_Rebuttal) | 被评审的稿件、同行评议报告与逐条答辩回复信 | 6 |
| 04 | [`Literature_and_Research_Design`](categories/04_Literature_and_Research_Design) | 文献检索、引文核查、Zotero、立项构思与批判性检验 | 12 |
| 05 | [`Statistics_and_Math_Theory`](categories/05_Statistics_and_Math_Theory) | 统计方法论、蒙特卡洛仿真、公式推导、定理证明、SymPy | 8 |
| 06 | [`Econometrics_and_Causal_Inference`](categories/06_Econometrics_and_Causal_Inference) | 因果估计量（DID / IV / RDD / SCM / 事件研究 / R 与 Python 实证） | 11 |
| 07 | [`Statistical_Computing_and_ML`](categories/07_Statistical_Computing_and_ML) | 统计建模、时间序列、贝叶斯、PyTorch、并行与 GPU 加速 | 9 |
| 08 | [`Grants_and_Proposals`](categories/08_Grants_and_Proposals) | 基金申报书与开题报告（通用工序 / NSFC / 人才类 / 重点研发 / 章节算子） | 10 |
| 09 | [`Figures_Slides_and_Documents`](categories/09_Figures_Slides_and_Documents) | 交付件与视觉产物（Word / Excel / PPT / PDF、文档转换、海报、幻灯片、数据图、图表、生成式插图） | 13 |
| 10 | [`Code_and_Workflow_Discipline`](categories/10_Code_and_Workflow_Discipline) | 代码审查、任务规划、运行前检查、增量验证、安全与收尾纪律 | 14 |

**独立元技能（`meta/`，不计入以上 10 个领域分类）：**

| 目录 | 技能 | 作用对象 | 技能数 |
|:--:|:--|:--|--:|
| `meta` | [`skill-library-architecture`](meta/skill-library-architecture) | 技能库自身文档（`SKILL.md`、`references/`、分类、索引、许可与跨端软链） | 1 |

<details>
<summary><b>为什么这样切（而不是按任务打包）</b></summary>

每条规则只作用在一种产物上，因此同一条规则只有一个主人。
会场、机构、平台、语种这类环境差异降级为分类内部的「剖面」，不单独成类。
</details>

## <a id="structure"></a>📦 仓库结构

```text
Agent Skills/
├── categories/                # 领域技能手写源：10 个分类 × 107 个技能
│   ├── 01_Text_Editing_Primitives/
│   ├── …
│   └── 10_Code_and_Workflow_Discipline/
├── meta/                      # 独立元技能（不计入领域分类）：1 个技能
│   └── skill-library-architecture/
├── all_skills/                # 生成物：扁平软链池（.gitignore）
├── scripts/
│   ├── rebuild_all_skills_and_index.py   # 池 + 索引
│   ├── verify_skills.py                  # 严格校验
│   ├── link_all_agents.py / .sh          # 客户端挂载
│   ├── normalize_discovery.py            # 同名发现项去重
│   ├── audit_provenance.py               # 来源分组
│   ├── audit_licenses.py                 # 逐技能许可分类
│   ├── prepublish_scan.py                # 开源前扫描
│   └── check_docs.py                     # 文档一致性
├── docs/
│   ├── SKILLS_INDEX.md        # 生成物：全量索引（CI 校验新鲜度）
│   ├── THIRD_PARTY_NOTICES.md # 上游仓库、许可、逐技能归属
│   ├── CHANGELOG.md
│   ├── license-matrix.md      # 生成物：许可矩阵
│   └── OPEN-SOURCE-READINESS.md
├── .github/
│   ├── CONTRIBUTING.md · CODE_OF_CONDUCT.md · SECURITY.md
│   ├── ISSUE_TEMPLATE/
│   └── workflows/
├── LICENSES/                  # 许可文本位置 + 第三方许可副本
├── licenses.json              # 生成物：逐技能许可清单（CI 校验）
└── CITATION.cff · LICENSE · README.md
```

单个技能的最小形态：

```text
categories/07_Statistical_Computing_and_ML/statsmodels/
├── SKILL.md          # 必需：YAML frontmatter + 规则正文
├── references/       # 可选：按需加载的长文档
├── scripts/          # 可选：可执行脚本
└── LICENSE / NOTICE  # 可选：上游许可
```

## <a id="verify"></a>🔍 校验与维护

```bash
python3 scripts/rebuild_all_skills_and_index.py   # 增删技能后重建软链与索引
python3 scripts/verify_skills.py                  # 必须 108/108 通过
python3 scripts/audit_provenance.py               # 抽查来源分组
python3 scripts/audit_licenses.py                 # 逐技能许可分类（--json / --markdown / --check）
python3 scripts/check_docs.py                     # 锚点、相对链接、表格、计数
python3 scripts/prepublish_scan.py                # 个人信息 / 专有许可 / 疑似密钥
```

<details>
<summary><b>`verify_skills.py` 具体检查什么</b></summary>

- 软链是否断裂；`SKILL.md` 是否存在
- frontmatter 能否被严格 YAML 解析（重复键、裸引号、非法转义）
- `name` 是否 kebab-case 且与目录同名；`description` 是否非空字符串
- 分类中的技能是否都已挂载；池里是否有空目录残留
- 池条目名是否含空格或与其链接目标名不一致——macOS「同名保留」产生的 `xxx 2` 副本会在此报错

</details>

> [!WARNING]
> 池里出现 `xxx 2` 一类条目时不要直接忽略：它们不会被重建逻辑认领，也会被客户端按非法技能名丢弃。
> `rebuild_all_skills_and_index.py` 现在会直接报错并列出这些条目，确认后手工删除再重跑。

## <a id="provenance"></a>📚 来源与许可

> 完整逐技能归属（作者、许可原文、历史上游）见 **[docs/THIRD_PARTY_NOTICES.md](docs/THIRD_PARTY_NOTICES.md)**。
> 107 个领域技能中 **33 个**可核实到公开上游或署名作者、**74 个**为本仓库原创 / 整理；另有 1 项独立元技能 `skill-library-architecture`（本地原创）。

| # | 分类 | 上游来源（技能数） |
|:--:|:--|:--|
| 01 | `Text_Editing_Primitives` | [skill-deslop](https://github.com/stephenturner/skill-deslop) 8 · [anti-defensive-writing](https://github.com/Kiterlin/anti-defensive-writing) 1 · [lieflat-less-ai-tone](https://github.com/larashero3-dotcom/lieflat-less-ai-tone) 1 · 本地 4 |
| 02 | `Manuscript_and_LaTeX` | [HKUSTDial](https://github.com/HKUSTDial/Supervisor-Skills) 1 · 本地 9 |
| 03 | `Review_and_Rebuttal` | [scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) 1 · [HKUSTDial](https://github.com/HKUSTDial/Supervisor-Skills) 1 · 本地 4 |
| 04 | `Literature_and_Research_Design` | [scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) 5 · [nature-skills](https://github.com/ftdq/nature-skills) 1 · [HKUSTDial](https://github.com/HKUSTDial/Supervisor-Skills) 1 · 本地 5 |
| 05 | `Statistics_and_Math_Theory` | [scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) 2 · 本地 6 |
| 06 | `Econometrics_and_Causal_Inference` | 本地原创 11 |
| 07 | `Statistical_Computing_and_ML` | [scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) 5 · 署名作者 1 · 本地 3 |
| 08 | `Grants_and_Proposals` | 本地原创 10 |
| 09 | `Figures_Slides_and_Documents` | [scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) 3 · [nature-skills](https://github.com/ftdq/nature-skills) 1 · 署名作者 1 · 本地 8 |
| 10 | `Code_and_Workflow_Discipline` | 本地原创 14 |
| meta | `meta`（独立元技能） | 本地原创 1 |

| 上游 | 许可 | 技能数 | 说明 |
|:--|:--|--:|:--|
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | MIT | 16 | 统计 / 机器学习 / 文献工具 |
| [stephenturner/skill-deslop](https://github.com/stephenturner/skill-deslop) | MIT | 8 | 文本编辑基元的原始规则集 |
| [ftdq/nature-skills](https://github.com/ftdq/nature-skills) | MIT | 2 | Nature 系列读写 |
| Clayton Young / Superior Byte Works | 署名 | 2 | 无公开仓库，只署名 |
| [lieflat-less-ai-tone](https://github.com/larashero3-dotcom/lieflat-less-ai-tone) | MIT | 1 | 去 AI 味证据层 |
| [HKUSTDial/Supervisor-Skills](https://github.com/HKUSTDial/Supervisor-Skills) | **CC BY-NC-SA 4.0** | 3 | 引言架构、想法评估、投稿前自审（不可商用） |
| [anti-defensive-writing](https://github.com/Kiterlin/anti-defensive-writing) | MIT | 1 | 去防御性写作 |
| 本仓库原创 / 整理 | **CC BY-NC-SA 4.0** | 75 | 方法与流程类技能（含 `meta/`） |

随时核对当前分组：

```bash
python3 scripts/audit_provenance.py           # 全部按来源分组
python3 scripts/audit_provenance.py --local   # 只看无上游声明的技能
```

## <a id="license"></a>📜 许可

- **整个仓库**（分类体系、脚本、文档与原创技能）：**CC BY-NC-SA 4.0**，全文见 [LICENSE](LICENSE)。
  可以自由分享与改编，但不可商用，且改编作品须以相同许可发布、保留署名。
- **第三方技能**：保留各自上游许可（MIT / Apache-2.0 / CC BY 4.0 / CC BY-NC-SA 4.0 等），
  逐条列在 [docs/THIRD_PARTY_NOTICES.md](docs/THIRD_PARTY_NOTICES.md)。单独使用某个 MIT 组件时，
  该组件仍按其自身许可可用；整仓的 NC 限制不外溢到这些组件。

> [!CAUTION]
> **不可商用成分**（当前仍在本库中，均 MIT-NC）：`register-conversion` 的语体表
> （源自 [humanize-chinese](https://github.com/voidborne-d/humanize-chinese)）与
> `de-ai-tone/references/detection-scoring-zh.md`（源自
> [lieflat-less-ai-tone](https://github.com/larashero3-dotcom/lieflat-less-ai-tone)）。
> 打进商业产品或服务前必须先取得授权或替换。


## <a id="readiness"></a>🔓 开源状态

| 项 | 状态 |
|---|---|
| 整仓许可 | **CC BY-NC-SA 4.0**（不可商用；改编须同许可；须署名） |
| 原创技能 | 75 个，按 CC BY-NC-SA 4.0 |
| 第三方技能 | 33 个：MIT / Apache-2.0 / CC BY 4.0 / CC BY-NC-SA 4.0，逐个保留原许可 |
| 专有许可 | **0** |
| 个人信息 | **0**（他人路径已替换为公开 DOI） |
| 工程就绪 | 许可清单、扫描器、CI、治理文件、引用信息均已就位 |

逐技能状态见 [docs/license-matrix.md](docs/license-matrix.md)（由 [licenses.json](licenses.json) 生成），
阻塞项与解除步骤见 **[docs/OPEN-SOURCE-READINESS.md](docs/OPEN-SOURCE-READINESS.md)**。

```bash
python3 scripts/audit_licenses.py            # 许可分类摘要
python3 scripts/prepublish_scan.py           # 开源前扫描（BLOCK / WARN / INFO）
python3 scripts/check_docs.py                # 文档一致性
```

## <a id="contributing"></a>🤝 贡献

见 [.github/CONTRIBUTING.md](.github/CONTRIBUTING.md)。三条硬规则：

1. **一个技能只拥有一个对象上的一个动作**——说不清「作用在什么上、做什么」就是太宽。
2. **`description` 必须含可触发的具体短语**（中英都要），否则发现不了。
3. **提交前 `verify_skills.py` 全绿**，并且不得引入未标注的 NC / 无许可内容。


## <a id="ack"></a>🌟 致谢与引用

技能与方法整合自下列公开工作。逐技能归属与许可原文见
[docs/THIRD_PARTY_NOTICES.md](docs/THIRD_PARTY_NOTICES.md)，此处只作致谢，不重复罗列作者名单。

| 贡献 | 上游工作 |
|:--|:--|
| 文本编辑基元（8 项） | [stephenturner/skill-deslop](https://github.com/stephenturner/skill-deslop) |
| 去 AI 味的语料与证据层 | [larashero3-dotcom/lieflat-less-ai-tone](https://github.com/larashero3-dotcom/lieflat-less-ai-tone) |
| 语体划分思路参考（无原文再分发） | [voidborne-d/humanize-chinese](https://github.com/voidborne-d/humanize-chinese) |
| 引言架构 · 想法评估 · 投稿前自审（3 项，CC BY-NC-SA 4.0） | [HKUSTDial/Supervisor-Skills](https://github.com/HKUSTDial/Supervisor-Skills) |
| 去防御性 / 审计式写作 | [Kiterlin/anti-defensive-writing](https://github.com/Kiterlin/anti-defensive-writing) |
| 学术写作 · 文献 · 统计计算（16 项） | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) |
| Nature 系列读写（2 项） | [ftdq/nature-skills](https://github.com/ftdq/nature-skills) |
| 时序与图表方法论（2 项，仅署名） | Clayton Young / Superior Byte Works |

**引用**：在论文、报告或产品中引用本仓库时，请连同实际用到的上游一并引用。

> Universal Agent Skills (2026). *通用 Agent 技能库：108 个面向学术研究与统计计算的技能*.
> 仓库根目录即本目录（相对路径引用）。



---

<div align="center">

**108 skills (107 in 10 categories + 1 standalone meta) · 30 mount points · verified 108/108**

本仓库的分类体系、去重与维护脚本由维护者编写；技能内容的知识产权归各上游作者所有。

</div>
