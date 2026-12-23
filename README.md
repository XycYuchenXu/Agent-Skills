<!-- 全量索引由 scripts/rebuild_all_skills_and_index.py 生成 -->
<div align="center">

# 🧠 Universal Agent Skills

**63 个技能 · 10 个对象分类 + 1 项独立元技能 (`meta/`) · 一处维护，全机客户端共享的精简技能中枢**

[![Skills](https://img.shields.io/badge/skills-63-4f8cff?style=flat-square)](#categories)
[![Categories](https://img.shields.io/badge/categories-10%2Bmeta-7c5cff?style=flat-square)](#categories)
[![Verified](https://img.shields.io/badge/frontmatter-63%2F63%20passing-2ecc71?style=flat-square)](#verify)
[![Mounts](https://img.shields.io/badge/mount_points-6-ff9f43?style=flat-square)](#mounts)
[![Metadata](https://img.shields.io/badge/metadata-~9.3%20KiB-e67e22?style=flat-square)](#why)
[![Python](https://img.shields.io/badge/python-3.9%E2%80%943.13-3776ab?style=flat-square&logo=python&logoColor=white)](#quickstart)
[![License](https://img.shields.io/badge/license-CC%20BY--NC--SA%204.0-lightgrey?style=flat-square)](LICENSE)
[![Status](https://img.shields.io/badge/status-published-2ea44f?style=flat-square)](#readiness)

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

## <a id="why"></a>🎯 为什么是 63 个

63 个技能由 **10 个按作用对象分层的领域分类（62 项）** 与 **1 项独立元技能 `meta/skill-library-architecture`** 构成，覆盖从文本编辑原语到交付件的完整科研链路：
文本 → 稿件与 LaTeX → 审稿与回复 → 文献与研究设计 → 统计与数学理论 → 计量因果推断 →
统计计算与机器学习 → 基金申报 → 交付件与视觉产物 → 代码与工作流纪律，外加专用于治理技能库自身文档的独立元技能。

63 个技能的 `name` 与双语 `description` 合计 **9,556 字节**（约 9.3 KiB）。完整说明放在各技能正文开头，详细资料按任务读取。查看[发现机制、预算及验收方法](docs/DISCOVERY.md)、[完整技能索引](docs/SKILLS_INDEX.md)和[子文档主题与入口对照](docs/CHILD_TOPICS.md)。实际可见范围还取决于客户端、路径和其他插件。

## <a id="quickstart"></a>🚀 快速开始

### 方式一：直接复用技能或作为本地化参考（推荐 · 全平台 Windows / macOS / Linux，零脚本依赖）

本仓库中的所有技能均采用跨客户端自包含的纯文本 + 配套资源目录组织，**不要求执行任何安装脚本**：

1. **按需直接复用单个技能**：浏览 [`categories/`](categories)（按作用对象分 10 类）或 [`meta/skill-library-architecture/`](meta/skill-library-architecture)，将需要的技能文件夹复制到你所用 Agent 客户端（Codex / Claude Code / Antigravity / Cursor / Qoder 等）的技能目录即可使用。
2. **让本机 AI Agent 学习架构并本地化**：直接让你的 Agent 阅读 [README.md](README.md)、[meta/skill-library-architecture/SKILL.md](meta/skill-library-architecture/SKILL.md) 与 [templates/AGENTS.md](templates/AGENTS.md)，结合你的操作系统（含 Windows）和实际工作流，参考本库的正交切分原则与路由结构生成适合自己的本地技能体系。

### 方式二：可选的整库软链挂载脚本（仅 macOS / Linux 多客户端维护用）

<details>
<summary><b>展开可选的软链挂载命令</b>（不运行也不影响直接使用仓库内全部技能文件）</summary>

```bash
git clone https://github.com/XycYuchenXu/Agent-Skills.git "Agent Skills"
cd "Agent Skills"

python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/rebuild_all_skills_and_index.py
python scripts/verify_skills.py
python scripts/link_all_agents.py --target shared --dry-run
python scripts/link_all_agents.py --target shared
```

以上命令适用于支持目录软链的 macOS / Linux 环境。`shared` 挂到 `~/.agents/skills`，供 Codex 等读取；全局协议单独选装，先阅读 [模板](templates/AGENTS.md) 和 [规则说明](docs/GLOBAL-RULES.md)，按需运行 `python scripts/link_global_rules.py --dry-run`。

- Python 3.9+，索引生成和严格校验依赖 `PyYAML`；挂载只创建**软链**，不复制内容，删除软链即可卸载。
- 保留 `all_skills/.system/` 及未知条目，禁止清空目录。

</details>

> [!IMPORTANT]
> 若你手动修改了 `SKILL.md` 的 YAML frontmatter，注意部分客户端会静默跳过解析失败的技能（重复键、双引号内裸引号、`\C` 等非法转义）。可用 `verify_skills.py` 自检，或让本机 Agent 核对 YAML 语法。

## <a id="arch"></a>🏗 架构：一份手写源，两种挂载方式

```mermaid
flowchart LR
    subgraph SRC["双层手写源"]
        C["categories/<br/>10 类 × 62 技能"]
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
    A -->|"dir × 5"| D1["共享根 · Claude Code<br/>Qoder IDE · QoderWork · Antigravity"]
    A -->|"entries × 2"| D2["WorkBuddy · QwenWork"]
```

`categories/`（领域技能）与 `meta/`（独立元技能）是手写源；`all_skills/` 是生成物，客户端只需把自己的 skills 目录指向它。

## <a id="mounts"></a>🔌 挂载覆盖

`scripts/link_all_agents.py` 是唯一的挂载实现，**7 个挂载点**，两种模式：

| 模式 | 做法 | 用在 |
|---|---|---|
| `dir` | 把 `<root>` 整体软链到 `all_skills/` | 目标目录尚不存在且允许整目录挂载 |
| `entries` | 在 `<root>` 内逐技能建软链，目录里其余文件原样保留 | WorkBuddy、QwenWork 或已有的实体目录 |

> [!NOTE]
> `entries` 不是可选项：WorkBuddy 会往 `~/.workbuddy/skills/` 写 `.*_migration.json`，QwenWork 在
> `~/.qwenworkcn/skills/` 存放内置技能与 `.dws-skill-state.json`，Kimi 桌面版在
> `daimon-share/daimon/skills/` 放 15 个内置技能，Kimi Code 在 `~/.kimi-code/skills/.system/` 保留系统技能。
> 整目录软链会把这些状态挤进 `all_skills/` 污染共享池。

> [!IMPORTANT]
> 每个挂载点都要能在客户端自身代码里找到扫描证据，逐项核查记录见 [docs/MOUNTS.md](docs/MOUNTS.md)。
> 2026-12-10 复核后从 30 个收敛到 6 个：删掉了 18 个「按命名推测、代码里根本不存在」的路径，
> 以及 6 个「客户端自己就读共享根、重复挂载」的目录（Codex / DSH / Kimi / CodeBuddy）。
> 2026-12-23 新增 QwenWork（`~/.qwenworkcn/skills`，逐条目软链），共 7 个。

<details>
<summary><b>全部 7 个挂载点 + 由共享根覆盖的客户端</b>（点击展开）</summary>

| 模式 | 客户端 | 路径 | 扫描证据 |
|---|:--|:--|:--|
| `dir` | 共享 agents 根 | `~/.agents/skills` | 一处覆盖 Codex / DSH / Kimi |
| `dir` | Claude Code | `~/.claude/skills` | `join(homedir(), ".claude", "skills")` |
| `dir` | Qoder IDE | `~/.qoder/skills` | `join(userHome, ".qoder", "skills")` |
| `dir` | QoderWork | `~/.qoderwork/skills` | `join(homedir(), ".qoderwork", "skills")` |
| `dir` | Antigravity | `~/.gemini/config/skills` | `language_server`: `~/.gemini/config/skills/<name>/` |
| `entries` | WorkBuddy | `~/.workbuddy/skills` | `.skill-list-cache.json` 397 条记录全在此 |
| `entries` | QwenWork | `~/.qwenworkcn/skills` | `skills.list` 日志确认扫描此目录；`isDirEntry()` 跟随目录软链 |

**不单独挂载**（它们自己就读共享根，重复挂会让同一技能出现两份）：

| 客户端 | 自有目录（已存在，不再挂） |
|:--|:--|
| OpenAI Codex | `~/.codex/skills` |
| DeepSeek Harness | `~/.dsh/skills` |
| Kimi 桌面版 / Kimi Code | `…/daimon-share/daimon/skills`、`~/.kimi-code/skills` |

</details>

技能之外还有第二类共享物：**一份全局规则文件** `~/.agents/AGENTS.md`（跨 Agent 协作协议：开工先读项目 `.ai/`
状态、按项目决策需要自动触发主稿评审、混合 `.tex`/`.md`/`R`/`.py` 按行号读、`handoff` 交接格式、多 Agent 并发禁令）。
`scripts/link_global_rules.py` 把它挂到各家全局位置：Codex `~/.codex/AGENTS.md`、Antigravity
`~/.gemini/config/rules/00-shared.md`、WorkBuddy `~/.codebuddy/rules/00-shared.md`、Claude 用 `@` include；
DSH 原生读 `~/.agents/AGENTS.md`，无需挂载。证据与坑见 [docs/GLOBAL-RULES.md](docs/GLOBAL-RULES.md)。

常用命令：

```bash
python3 scripts/link_all_agents.py                  # 全量，幂等
python3 scripts/link_all_agents.py --dry-run        # 只报告，不动文件系统
python3 scripts/link_all_agents.py --purge-dangling # 仅清理指向本池同名目标的逐项断链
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
| 01 | [`Text_Editing_Primitives`](categories/01_Text_Editing_Primitives) | 一段既有文本（词 / 句 / 段 / 标题 / 标点 / 语域 / 主张强度） | 6 |
| 02 | [`Manuscript_and_LaTeX`](categories/02_Manuscript_and_LaTeX) | 一份学术稿件与 LaTeX 源码（结构、章节、公式、表格与排版机制） | 6 |
| 03 | [`Review_and_Rebuttal`](categories/03_Review_and_Rebuttal) | 开发中的主稿、同行评议报告与逐条答辩回复信 | 4 |
| 04 | [`Literature_and_Research_Design`](categories/04_Literature_and_Research_Design) | 文献检索、引文核查、Zotero、立项构思与批判性检验 | 9 |
| 05 | [`Statistics_and_Math_Theory`](categories/05_Statistics_and_Math_Theory) | 统计方法论、蒙特卡洛仿真、公式推导、定理证明、SymPy | 5 |
| 06 | [`Econometrics_and_Causal_Inference`](categories/06_Econometrics_and_Causal_Inference) | 因果估计量（DID / IV / RDD / SCM / 事件研究 / R 与 Python 实证） | 4 |
| 07 | [`Statistical_Computing_and_ML`](categories/07_Statistical_Computing_and_ML) | 统计建模、时间序列、贝叶斯、PyTorch、并行与 GPU 加速 | 8 |
| 08 | [`Grants_and_Proposals`](categories/08_Grants_and_Proposals) | 基金申报书与开题报告（通用工序 / NSFC / 人才类 / 重点研发 / 章节算子） | 5 |
| 09 | [`Figures_Slides_and_Documents`](categories/09_Figures_Slides_and_Documents) | 交付件与视觉产物（Word / Excel / PPT / PDF、文档转换、海报、幻灯片、数据图、图表、生成式插图） | 9 |
| 10 | [`Code_and_Workflow_Discipline`](categories/10_Code_and_Workflow_Discipline) | 代码审查、任务规划、运行前检查、增量验证、安全与收尾纪律 | 6 |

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
├── categories/                # 领域技能手写源：10 个分类 × 62 个技能
│   ├── 01_Text_Editing_Primitives/
│   ├── …
│   └── 10_Code_and_Workflow_Discipline/
├── meta/                      # 独立元技能（不计入领域分类）：1 个技能
│   └── skill-library-architecture/
├── all_skills/                # 生成物：扁平软链池（.gitignore）
├── scripts/                   # 全部工具与用法见 scripts/README.md
│   ├── rebuild_all_skills_and_index.py   # 池 + 索引
│   ├── verify_skills.py                  # 严格校验
│   ├── link_all_agents.py                # 技能挂载
│   ├── link_global_rules.py              # 全局规则挂载
│   ├── audit.py                          # 许可 + 来源 + 合规门禁
│   ├── prepublish_scan.py                # 开源前扫描
│   ├── check_docs.py                     # 文档一致性
│   └── normalize_discovery.py            # 只读盘点源码、冲突与原生同名项
├── docs/
│   ├── SKILLS_INDEX.md        # 生成物：全量索引（CI 校验新鲜度）
│   ├── THIRD_PARTY_NOTICES.md # 上游仓库、许可、逐技能归属
│   ├── CHANGELOG.md
│   ├── license-matrix.md      # 生成物：许可矩阵
│   └── MOUNTS.md / GLOBAL-RULES.md   # 挂载与全局规则核查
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

## <a id="verify"></a>🔍 校验与维护（可选 · 仓库维护者用）

云端 CI 检查发现词例、预算、参考路径、技能索引新鲜度、许可与发布风险。其他文档检查为非阻塞提示，脚本单测仅在改动 `scripts/`、`tests/` 或 `templates/` 时触发。

完整维护命令（详细参数见 [scripts/README.md](scripts/README.md)）：

```bash
python3 scripts/rebuild_all_skills_and_index.py   # 增删技能后重建软链池与索引
python3 scripts/child_topics.py --write          # 刷新子文档主题与词例对照
python3 scripts/discovery.py                     # 词例与参考目录
python3 scripts/verify_skills.py                  # 必须 63/63 通过
python3 scripts/audit.py                          # 许可摘要；--json/--markdown 出产物，--check 做门禁
python3 scripts/check_docs.py                     # 锚点、相对链接、表格、计数
```

<details>
<summary><b>`verify_skills.py` 具体检查什么</b></summary>

- 软链是否断裂；`SKILL.md` 是否存在
- frontmatter 能否被严格 YAML 解析（重复键、裸引号、非法转义）
- 技能名与目录一致，描述单行、非空且不超过 250 字符
- 分类中的技能是否都已挂载；池里是否有空目录残留
- 池条目名是否含空格或与其链接目标名不一致——macOS「同名保留」产生的 `xxx 2` 副本会在此报错

</details>

> [!WARNING]
> 池里出现 `xxx 2` 一类条目时不要直接忽略：它们不会被重建逻辑认领，也会被客户端按非法技能名丢弃。
> `rebuild_all_skills_and_index.py` 现在会直接报错并列出这些条目，确认后手工删除再重跑。

## <a id="provenance"></a>📚 来源与许可

> 完整逐技能归属（作者、许可原文、历史上游）见 **[docs/THIRD_PARTY_NOTICES.md](docs/THIRD_PARTY_NOTICES.md)**。
> 62 个领域技能中 **26 个**可核实到公开上游或署名作者、**36 个**为本仓库原创 / 整理；另有 1 项独立元技能 `skill-library-architecture`（本地原创）。

| # | 分类 | 上游来源（技能数） |
|:--:|:--|:--|
| 01 | `Text_Editing_Primitives` | [skill-deslop](https://github.com/stephenturner/skill-deslop) 1（另 7 项表层原语并入 `de-ai-tone`） · [anti-defensive-writing](https://github.com/Kiterlin/anti-defensive-writing) 1 · [lieflat-less-ai-tone](https://github.com/larashero3-dotcom/lieflat-less-ai-tone) 1 · 本地 3 |
| 02 | `Manuscript_and_LaTeX` | [HKUSTDial](https://github.com/HKUSTDial/Supervisor-Skills) 1 · 本地 5 |
| 03 | `Review_and_Rebuttal` | [scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) 1 · [HKUSTDial](https://github.com/HKUSTDial/Supervisor-Skills) 1 · 本地 2 |
| 04 | `Literature_and_Research_Design` | [scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) 5 · [nature-skills](https://github.com/ftdq/nature-skills) 1 · [HKUSTDial](https://github.com/HKUSTDial/Supervisor-Skills) 1 · 本地 2 |
| 05 | `Statistics_and_Math_Theory` | [scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) 2 · 本地 3 |
| 06 | `Econometrics_and_Causal_Inference` | 本地原创 4 |
| 07 | `Statistical_Computing_and_ML` | [scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) 5 · 署名作者 1 · 本地 2 |
| 08 | `Grants_and_Proposals` | 本地原创 5 |
| 09 | `Figures_Slides_and_Documents` | [scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) 3 · [nature-skills](https://github.com/ftdq/nature-skills) 1 · 署名作者 1 · 本地 4 |
| 10 | `Code_and_Workflow_Discipline` | 本地原创 6 |
| meta | `meta`（独立元技能） | 本地原创 1 |

| 上游 | 许可 | 技能数 | 说明 |
|:--|:--|--:|:--|
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | MIT | 16 | 统计 / 机器学习 / 文献工具 |
| [stephenturner/skill-deslop](https://github.com/stephenturner/skill-deslop) | MIT | 1 | `claim-calibration`（其余 7 项表层原语无损并入 `de-ai-tone`） |
| [ftdq/nature-skills](https://github.com/ftdq/nature-skills) | MIT | 2 | Nature 系列读写 |
| Clayton Young / Superior Byte Works | 署名 | 2 | 无公开仓库，只署名 |
| [lieflat-less-ai-tone](https://github.com/larashero3-dotcom/lieflat-less-ai-tone) | MIT | 1 | 去 AI 味证据层 |
| [HKUSTDial/Supervisor-Skills](https://github.com/HKUSTDial/Supervisor-Skills) | **CC BY-NC-SA 4.0** | 3 | 引言架构、想法评估、投稿前自审（不可商用） |
| [anti-defensive-writing](https://github.com/Kiterlin/anti-defensive-writing) | MIT | 1 | 去防御性写作 |
| 本仓库原创 / 整理 | **CC BY-NC-SA 4.0** | 37 | 方法与流程类技能（含 `meta/`） |

随时核对当前分组（完整参数见 [scripts/README.md](scripts/README.md)）：

```bash
python3 scripts/audit.py --provenance           # 全部按来源分组
```

## <a id="license"></a>📜 许可

- **整个仓库**（分类体系、脚本、文档与原创技能）：**CC BY-NC-SA 4.0**，全文见 [LICENSE](LICENSE)。
  可以自由分享与改编，但不可商用，且改编作品须以相同许可发布、保留署名。
- **第三方技能**：保留各自上游许可（MIT / Apache-2.0 / CC BY 4.0 / CC BY-NC-SA 4.0 等），
  逐条列在 [docs/THIRD_PARTY_NOTICES.md](docs/THIRD_PARTY_NOTICES.md)。单独使用某个 MIT 组件时，
  该组件仍按其自身许可可用；整仓的 NC 限制不外溢到这些组件。

> [!CAUTION]
> **整仓禁止商业使用**（CC BY-NC-SA 4.0）。库内唯一额外带 Non-Commercial 的第三方文本是
> `de-ai-tone/references/LICENSE-humanize-chinese.txt`（MIT Non-Commercial，源自
> [humanize-chinese](https://github.com/voidborne-d/humanize-chinese)），其限制与该文件同行。
> 需要商用某段 MIT / Apache-2.0 内容时，请单独取用该上游原件，本仓库不作授权代理。


## <a id="readiness"></a>🔓 开源状态

| 项 | 状态 |
|---|---|
| 整仓许可 | **CC BY-NC-SA 4.0**（不可商用；改编须同许可；须署名） |
| 原创技能 | 37 个，按 CC BY-NC-SA 4.0 |
| 第三方技能 | 26 个：MIT / Apache-2.0 / BSD-3-Clause / CC BY 4.0 / CC BY-NC-SA 4.0，逐个保留原许可 |
| 专有许可 | **0** |
| 隐私检查 | 发布前运行扫描，另行复查新增内容及二进制文件 |
| 工程就绪 | 许可清单、扫描器、CI、治理文件、引用信息均已就位 |

**已公开发布**：<https://github.com/XycYuchenXu/Agent-Skills>（默认分支 `main`，公开历史从单一起点开始，
提交者使用 GitHub noreply 邮箱）。逐技能状态见 [docs/license-matrix.md](docs/license-matrix.md)
（与 [licenses.json](licenses.json) 均由 audit.py 生成），第三方归属见 [docs/THIRD_PARTY_NOTICES.md](docs/THIRD_PARTY_NOTICES.md)。

发布后维护（完整工具链见 [scripts/README.md](scripts/README.md)）：

- 增删技能：`rebuild` → `audit --json` → `audit --markdown` → `check_docs` → 提交；
- 新增第三方内容：技能目录放 `LICENSE` / `NOTICE`，并在 `docs/THIRD_PARTY_NOTICES.md` 记一行，原许可不得被整仓许可替换；
- 每季度跑一次 `python3 scripts/prepublish_scan.py`（个人信息、密钥、许可漂移）。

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
| 文本编辑基元（1 独立 + 7 项并入 `de-ai-tone`） | [stephenturner/skill-deslop](https://github.com/stephenturner/skill-deslop) |
| 去 AI 味的语料与证据层 | [larashero3-dotcom/lieflat-less-ai-tone](https://github.com/larashero3-dotcom/lieflat-less-ai-tone) |
| 语体划分思路与中文对照材料（许可原文随 `de-ai-tone` 保留） | [voidborne-d/humanize-chinese](https://github.com/voidborne-d/humanize-chinese) |
| 引言架构 · 想法评估 · 投稿前自审（3 项，CC BY-NC-SA 4.0） | [HKUSTDial/Supervisor-Skills](https://github.com/HKUSTDial/Supervisor-Skills) |
| 去防御性 / 审计式写作 | [Kiterlin/anti-defensive-writing](https://github.com/Kiterlin/anti-defensive-writing) |
| 学术写作 · 文献 · 统计计算（16 项） | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) |
| Nature 系列读写（2 项） | [ftdq/nature-skills](https://github.com/ftdq/nature-skills) |
| 时序与图表方法论（2 项，仅署名） | Clayton Young / Superior Byte Works |

**引用**：在论文、报告或产品中引用本仓库时，请连同实际用到的上游一并引用。

> Universal Agent Skills (2026). *通用 Agent 技能库：63 个面向学术研究与统计计算的技能*.
> 仓库根目录即本目录（相对路径引用）。



---

<div align="center">

**63 skills (62 in 10 categories + 1 standalone meta) · 6 mount points · verified 63/63**

本仓库的分类体系、去重与维护脚本由维护者编写；技能内容的知识产权归各上游作者所有。

</div>
