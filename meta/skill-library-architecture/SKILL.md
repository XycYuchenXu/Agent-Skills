---
name: skill-library-architecture
description: 'Standalone meta-skill for skill-library documents (SKILL.md, references/, taxonomy, symlinks): semantic atomic split/merge, vertical orthogonality, evergreen de-dating, prompt budget, YAML/CI governance. Triggers: 技能库重构, 技能拆分合并, 分类正交, 技能文档.'
description_zh: 独立于全部领域分类的技能库元技能，专用于处理技能相关文档（SKILL.md、references/、分类体系、索引、许可矩阵与跨端软链）：作用对象正交切分、原子化拆分重组（功能并集守恒）、客户端注入预算与仓库 CI 治理。
license: CC-BY-NC-SA-4.0
---
# Skill Library Architecture & Refactoring

本技能**独立于全部 10 个领域分类之外**（位于顶层 `meta/skill-library-architecture/`），专用于处理**技能相关文档与技能库治理产物**（`SKILL.md`、`references/`、`categories/` 与 `meta/` 分类体系、`all_skills/`、`docs/SKILLS_INDEX.md`、`licenses.json`、`docs/license-matrix.md`、`docs/THIRD_PARTY_NOTICES.md`、`README.md` 及跨端软链）。核心公理：**一条规则只有一个主人；一个技能只拥有一个「作用对象」上的动作。**

## Scope & Handoff

| 关注对象 | 归属技能 |
|---|---|
| 单个通用项目的目录布局与防漂移 | `project-organization` |
| 单份文档/代码在写作时的合并决策 | `content-consolidation` |
| 批量删除/迁移前的基线与回滚证明 | `safe-destructive-changes` |
| 改动后的增量验证范围与结果可信度 | `verification-scope`、`verification-trust` |
| 任务结束后的文档同步与清场 | `task-closeout` |
| 客户端内置的通用单技能脚手架 | 原生 `skill-creator` |
| **独立于领域分类、专用于技能相关文档（`SKILL.md`、`references/`、分类/索引/许可/软链）的架构设计、正交拆分合并、预算与 CI 治理** | **`skill-library-architecture`（本元技能，`meta/`）** |

---

## 七大核心原则

### 1. 独立元技能定位与目标文档契约
- **明确作用对象**：本技能只处理**技能库自身文档与治理产物**（`SKILL.md`、`references/`、分类目录、索引、许可矩阵、通知文档与软链），不直接越权替代具体领域技能执行业务任务。
- **双层手写源约定**：领域技能位于 `categories/<NN>_<Category>/<skill>/`，治理技能库本身的独立元技能位于 `meta/<skill>/`（不计入领域分类，但同样编译进 `all_skills/` 与 `docs/SKILLS_INDEX.md`）。

### 2. 按作用对象切分与垂直正交性
- **语义级原子能力分析**：不只做表层规则去重，更须深入技能文本做内部原子能力语义分析与作用对象定位，确保分类间与技能间作用范围互斥、垂直正交。
- **作用对象优先于任务/机构/产品**：分类按「这条规则作用在什么东西上」划分（一段文本、一份稿件、一个估计量、一份申报书、一个交付文档），禁止按"某任务全家桶"、"某会议专用"或"某 CLI 工具包"切分。
- **三层垂直正交**：同一领域内严格区分：
  - **Layer-1 通用底座/路由**（跨机构、跨会场共享的方法论与门禁）；
  - **Layer-2 互斥类型/机构档案**（各自持有字段、提纲、分值与政策）；
  - **Layer-3 章节/文件算子**（聚焦单一章节、图表或文件格式的执行）。
- **禁止反向依赖**：通用底座不得寄生在某个特定机构档案里（例如跨类型申报工序不得放在 NSFC 专有技能下）。

### 3. 原子化粒度与六种重构算子
根据技能体量与职责边界，使用六种标准算子（详见 [references/atomic-refactoring-playbook.md](references/atomic-refactoring-playbook.md)）：
1. **技能内原子拆分**：把"多合一"规则按正交作用对象拆成独立技能（如将文本编辑拆为词汇/句法/句链/标点/姿态/主张强度等原语；将 LaTeX 拆为源码编辑、数学符号视觉排版、表格排版、数学写作与引用）。
2. **跨类拆分重组**：把技能 A 拆成两半——一半作为独立技能归入 X 类，另一半与 Y 类的技能 B 合并。
3. **阶段碎片合并**：把共享同一上游输入、同一交接 schema 的多段薄碎片合并为一个带 `references/` 的路由器。
4. **巨型技能渐进披露拆解**：正文超过 ~20 KB 或 >600 行的技能，将可按需加载的长配方/模板/模式无损抽入 `references/*.md`，主 `SKILL.md` 保持精简路由。
5. **抽离反向依赖**：将寄生在特定机构/会场技能内的通用方法论抽离为独立 Layer-1 基础技能，由平行 Layer-2 档案共同引用。
6. **领域栈剪枝**：结合用户实际研究与工程栈，移除零重叠或不使用的领域技能，避免客户端目录过载。

### 4. 功能并集守恒、长效性与引用完整性
- **并集守恒**：合并、拆分或删除前，逐项核对原技能的每条硬规则、模板、脚本与触发词是否在新载体中完整保留；不得因"简化"而丢失边界条件与限定词。
- **去时效化与长效价值判定**：避免把阶段性年份口径写成永久硬规，但也不一刀切删空有价值的尺度感与改革敏感度。遇到含年份或年度限制的内容，按**四级分诊**决策：
  - **核心长效规则** → 直接保留；
  - **有价值的近年动向、经验量级与政策范例**（如基金改革试点趋势、项目规模量级、代表性国家五年规划示例、顶会近年材料新要求与季节节奏）→ 以**「参考锚点 + 当年度核验」**语态保留（搭配相对时间窗口 `近 N 年`、`提交前 T-k 月`、`current_year + 1`）；
  - **外部易变资产**（如年度会议 LaTeX `.sty` 模板、年度项目指南）→ 不捆绑易过期的静态副本，改提供**官方网址、Git 仓库、明确检索关键词与下载后校验步骤**；
  - **纯一次性过期噪音**（单年精确统计数字、单届具体日历天、失效引用、临时备份）→ 直接删除；学术文献引用年份、标准专有名词（如 `PRISMA 2020`）、版权年份、测试样例与软件 API 破坏性变更版本号予以豁免。
- **共享协议先救后删**：删除任何技能前，先检索全库对它的引用；若被其他保留技能依赖（如共享协议或参考表），先迁入保留技能的 `references/` 并更新所有指针。
- **零幽灵/失效引用**：定期扫描所有 `SKILL.md`，清理指向已删除/已改名技能或不存在章节编号的引用，消除跨技能规则矛盾。

### 5. 双语触发与客户端注入预算工程
- **预算即硬约束**：客户端（如 Antigravity）通常对用户技能系统提示词有总字符上限（约 ~44 KB），且在超限时按描述长度优先截断长描述技能。
- **单条描述上限**：每条 `description` 控制在 **≤ 230–250 字符**，单行输出，包含核心适用条件 + 中英双语高频触发词；中文客户端摘要放入 `description_zh`。
- **去厂商锁定**：清除提示词正文与元数据中的 `Ask Claude to`、`Codex only` 等特定客户端硬编码，统一使用中立表述（`Agent` / `Terminal`）。

### 6. 严格 Frontmatter 与跨端软链运维
- **YAML 零容错**：客户端解析 frontmatter 失败时**不会报错，只会静默丢弃整个技能**。严禁重复键、双引号内裸引号与非法转义（如 `\C`）。
- **双层手写源 + 扁平池**：手写内容只存在于 `categories/<NN>_<Category>/<skill>/` 与 `meta/<skill>/`；`all_skills/` 与索引均由脚本生成。
- **两类挂载模式**（详见 [references/multi-agent-and-governance-checklist.md](references/multi-agent-and-governance-checklist.md)）：
  - `dir` 模式：目标目录整体软链到 `all_skills/`（DeepSeek harness desktop、Claude Code、Codex、Gemini/Antigravity、Qoder、Kimi、Doubao、Cursor 等）；
  - `entries` 模式：目标目录内逐技能建软链（用于 WorkBuddy、Kimi Code 等会在 `skills/` 内写入自身状态文件或 `.system/` 的客户端）。
- **安全铁律**：严禁对 `all_skills/` 执行整体 `rmtree`（会销毁客户端写入的 `.system/`）；清理断链须用 `--purge-dangling`；禁止出现 macOS `* 2` 重复软链；删除多余临时脚本与空目录；不引入未经请求的后台定时自动更新守护进程。

### 7. 许可隔离、隐私红线与 CI/Git 治理
- **许可隔离**：严禁将 `CC-BY-NC-SA-4.0` 文本混入 `MIT` / `Apache-2.0` 技能；禁止引入 `Proprietary`（保留所有权利）技能；保留第三方 `LICENSE` / `NOTICE` 与 `docs/THIRD_PARTY_NOTICES.md` 记录。
- **零个人路径与密钥**：任何受版本控制的文件（含 `README.md`、`SKILL.md`、`references/`、`scripts/`）不得出现真实本机家目录路径（如 `/Users/<name>/`）或 API 密钥，路径示例一律使用 `~/` 或 `/Users/yourname/`。
- **全量门禁与提交**：每次重构后须通过本地全部脚本门禁，检查 `git status`，提交并推送至远端，通过 `gh run list` 确认远端 CI 全绿。

---

## 六步审计与重构工作流

1. **盘点与只读审计**：结合 `git log` / `git diff` 增量改动与全库扫描，统计各分类技能数、单条 `description` 长度、提示词总字符、巨型文件（>12–20 KB）、薄碎片（<2.5 KB）、语义级能力重叠/作用对象漂移、时效性/年份硬编码及跨技能失效引用。
2. **正交设计与预算规划**：确定拆分/合并/移类/剪枝方案，核验功能并集守恒与目标客户端预算余量。
3. **挽救共享依赖并执行原子修改**：先迁移共享 `references/` 与脚本，再执行目录移动、拆分合并、描述压缩与指针更新。
4. **重建池、软链与治理产物**：运行 `rebuild_all_skills_and_index.py`、`link_all_agents.py --purge-dangling` 与 `audit_licenses.py`（更新 `licenses.json` 与 `docs/license-matrix.md`）。
5. **同步文档与全量门禁校验**：更新 `README.md`、`docs/THIRD_PARTY_NOTICES.md`、`docs/CHANGELOG.md`，并连续跑通 `verify_skills.py`、`check_docs.py`、`audit_licenses.py --check`、`prepublish_scan.py --check` 与提示词预算断言。
6. **清场、提交与推送**：清理多余临时脚本与残留空目录，检查 `git status`，提交并推送至远程仓库，并通过 `gh run list` 核验远端 CI 状态。
