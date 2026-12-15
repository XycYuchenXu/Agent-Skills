# 贡献指南

感谢你愿意改进这个技能库。本仓库的第一原则是：**一条规则只有一个主人**。

## 1. 什么内容可以进来

一个技能 = **一个对象上的一个动作**。

- ✅ 对象明确：一段文字 / 一份稿子 / 一个估计量 / 一个源码仓库 / 运行中的服务
- ✅ 动作明确：检测、修复、生成、校验、转换、测量
- ❌ 按任务打包（"帮我写论文"）、按环境打包（"NeurIPS 专用"）、按产品打包（"某 CLI 全家桶"）
- ❌ 与已有技能重复的方法论。重复的应该是**指针**，不是段落

判断方法：把它交给同事时，你能一句话说清"它作用在什么上、做什么"吗？说不清就是太宽。

## 2. 目录与命名

```
categories/<NN>_<Category_Name>/<skill-name>/SKILL.md   # 领域技能
meta/<skill-name>/SKILL.md                              # 独立元技能（治理技能库自身文档）
```

- `skill-name` 必须 **kebab-case**，且与 frontmatter 的 `name` 完全一致
- 分类只按**作用对象**选；不确定就提 issue，不要新开分类
- 可选目录：`references/`（按需加载的长文档）、`scripts/`（可执行）、`assets/`、`examples/`

## 3. frontmatter 硬性要求

```yaml
---
name: my-skill
description: "一句话说明它作用在什么对象上、做什么；Triggers on: 触发短语 A, 触发短语 B, 中文触发词."
license: CC-BY-NC-SA-4.0
description_zh: "【可选】中文概要"
tags: "tag1, tag2"
---
```

部分客户端会静默跳过无法解析的技能。以下写法一律拒绝：

| 禁止 | 后果 |
|---|---|
| 重复键（两个 `description:`） | `Map keys must be unique`，技能被丢弃 |
| 双引号内的裸引号 | `Nested mappings are not allowed` |
| `\C`、`\e` 等非法转义 | `Invalid escape sequence` |

`description` 必须单行且精炼（硬上限 `250` 字符，建议 `≤ 100` 字符以兼顾多客户端目录预算），并包含**具体的触发短语**（中英都要），不要写"可用于多种场景"。涉及可能由宿主或插件提供的通用能力（如 `arXiv`/`OpenAlex` 检索、`uv`、`credentials`）时，须采用**按关键词探测宿主能力 + 仓内自包含兜底**，禁止硬编码特定客户端插件名。

## 4. 提交前自检

按 [快速开始](../README.md#quickstart) 准备可选的 Python 维护环境。日常只修改技能文本时，重点保证 `verify_skills.py` 与 `prepublish_scan.py --check` 通过（云端 CI 每次 `push` 的阻塞门禁仅检查这两项与 `audit.py --check`）；增删技能、改动 `scripts/`/`tests/` 或发版时再跑完整维护命令：

```bash
python3 scripts/rebuild_all_skills_and_index.py        # 重建软链池与索引
python3 scripts/verify_skills.py                       # 必须全量通过
python3 scripts/audit.py --json > licenses.json
python3 scripts/audit.py --markdown > docs/license-matrix.md
python3 scripts/check_docs.py                          # 锚点/链接/表格/计数
python3 scripts/prepublish_scan.py --check             # 个人信息、专有许可、疑似密钥
python3 -m unittest discover -s tests                  # 改动 scripts/ 或 tests/ 时运行
```

若新增/删除技能，建议同步更新 `docs/CHANGELOG.md` 与受影响指针；云端 CI 中文档计数与生成物一致性检查已设为非阻塞提示，脚本单测仅在改动 `scripts/`/`tests/`/`templates/` 或手动触发时运行。

池里不得出现 `xxx 2` 这类同名副本（macOS 在目标已存在时会自动加数字后缀）：
`rebuild_all_skills_and_index.py` 现在会对「名字与链接目标不一致」或「含空格」的条目直接报错退出，
`verify_skills.py` 也会把它们判为错误。遇到时先核对来源及差异，保全独有内容，解决冲突后重跑。

## 5. 上游来源与许可

- 技能内容若来自其他项目，**必须**在目录内保留 `LICENSE` / `NOTICE`，并在
  `docs/THIRD_PARTY_NOTICES.md` 增加一行（仓库地址 + 许可 + 技能名）。
- 新增内容默认按 **CC BY-NC-SA 4.0** 提交；引入的第三方内容必须保留其原始许可与署名，并在
  `docs/THIRD_PARTY_NOTICES.md` 记录。
  实际分类见 [../docs/license-matrix.md](../docs/license-matrix.md) 与 [../licenses.json](../licenses.json)。
- **禁止引入 Proprietary（保留所有权利）内容**：这类内容无法随本仓库公开分发。
  如确需引用，只能提供安装脚本让用户自行从上游获取。
- 不要为了"整合"而删掉上游署名。许可是随内容走的。

## 5.1 安全与隐私

- 不在技能正文、示例或脚本里写真实密钥、内网地址、他人个人路径（如 `/Users/<name>/`）。
- 示例路径用 `/Users/yourname/` 或 `~/path/to/` 这类占位符。
- 涉及批量删除、覆盖、迁移的技能，必须给出基线与回滚，参见 `safe-destructive-changes`。
- 发现安全问题请走 [SECURITY.md](SECURITY.md) 的渠道，不要开公开 issue。

## 6. 改动风格

- 一个 PR 只做一件事：新增一个技能、或修一类缺陷、或一次重构
- 删除规则前，先在 PR 描述里写它现在归谁
- 不改上游数值、脚本与许可文本；要改就单独提，并说明依据
