# 原子化重构操作手册（Atomic Refactoring Playbook）

本手册提供六种重构算子的判定标准、操作步骤与反模式清单。

## 1. 技能内原子拆分（Intra-Skill Atomic Split）

**触发信号**：一个技能同时管多种不同文本/代码/格式对象，导致规则互相打架或只在某个子任务上需要其中一小部分。

- **判定问句**：拆出后的每个子技能，能否用「对 `<对象>` 执行 `<动作>`」一句话说清？
- **操作**：
  1. 列出原技能内部的全部独立作用对象；
  2. 为每个对象建立独立技能目录，保留对应规则、示例与触发词；
  3. 若需要一个总入口做编排（如 `de-ai-tone` 编排 9 个文本基元），保留薄组合层并让它只做路由与顺序控制，不重述子技能细则。

## 2. 跨类拆分重组（Cross-Category Split & Recombine）

**触发信号**：技能 A 的前半段属于 X 类的作用对象，后半段属于 Y 类且与技能 B 高度重叠。

- **操作**：
  1. 将属于 X 类的前半段规则与脚本抽离为独立技能放入 X 类；
  2. 将属于 Y 类的后半段并入 Y 类的技能 B（或抽入 B 的 `references/`）；
  3. 同步更新两边的 `description` 触发词与跨技能指针。

## 3. 阶段碎片合并（Pipeline-Stage Consolidation）

**触发信号**：多个相邻技能体量很小（< 3 KB）、无独立 `references/`、共享同一份上游输入与同一套交接 schema（如 `topic_id` / `step0..step6`）。

- **操作**：
  1. 新建一个路由器技能（如 `statistical-methodology-study`），`SKILL.md` 只保留阶段路由表与核心纪律；
  2. 将各阶段原 `SKILL.md` 正文无损迁入 `references/<stage>.md`；
  3. 合并各阶段的英文与中文触发词进路由器 `description`（控制在 ≤ 240 字符）；
  4. 删除旧碎片目录并更新下游技能引用。

## 4. 巨型技能渐进披露拆解（Monolith Progressive-Disclosure Extraction）

**触发信号**：单个 `SKILL.md` 超过 ~20 KB 或 >600 行，包含大量特定领域模式、长代码示例或模板转换步骤。

- **操作**：
  1. 按 `## ` 一级章节边界，将重型分支（如 `Mode A`、`Mode B`、长 `Cookbook`、各库 `Recipes`）**原样无损**迁入 `references/*.md`；
  2. 在 `SKILL.md` 原位置替换为清晰的按需加载路由表与链接；
  3. 校验「新 `SKILL.md` 行数 + 所有新 `references/*.md` 行数 ≥ 原 `SKILL.md` 行数」，确保零信息丢失。

## 5. 抽离反向依赖（Inverting-Dependency Fix）

**触发信号**：通用方法论（如跨类型申报书工序）寄生在某个特定机构/会场技能（如 `nsfc-write`）内部，导致其他平行类型技能必须反向引用该机构技能。

- **操作**：
  1. 新建独立的 Layer-1 基础技能（如 `grant-proposal-craft`）承接通用方法论与类型路由；
  2. 让所有 Layer-2 类型档案（`nsfc-write`、`talent-program-application`、`write-grant-proposal`、`nature-proposal-writer`）平行引用 Layer-1；
  3. 从原机构技能中移除通用段落，替换为指向 Layer-1 的 2 行说明。

## 6. 领域栈剪枝（Domain-Stack Pruning）

**触发信号**：技能库总量超出客户端加载预算，或存在与用户实际工作流零重叠的领域（如未使用的编程语言、特定垂直行业/SaaS 运维）。

- **操作**：
  1. 删除前先检索全库对候选删除技能的引用；
  2. 若保留技能引用了候选删除技能的某个共享参考文件（如 `source-access-protocol.md`），先将该文件迁入保留技能的 `references/`；
  3. 删除无关目录后，批量更新受影响技能中的过期指针。
