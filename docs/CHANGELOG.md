# 变更记录

## 未发布

- [技能发现与预算](DISCOVERY.md)整理了 63 个双语入口。原 `description_zh` 全文迁入正文，索引保留完整说明。[扫描 625 份子文档](CHILD_TOPICS.md)，从中反推 226 条短语直达路径，补充技能内参考目录和反查命令。CI 检查词例、目录预算和索引一致性。

## 8.1 — 2026-12

- **开源复用与跨平台本地化指引重构（`README.md`、`scripts/README.md`、`.github/CONTRIBUTING.md`）**：将「直接复用单个技能文件 / 让本地 Agent 学习架构并跨平台（含 Windows）本地化」前置为主路径，将 `scripts/` 明确为可选的 macOS/Linux 维护脚本。
- **轻量化 CI（`.github/workflows/ci.yml`）**：日常 `push` 仅保留单机 Ubuntu + Python 3.12 核心门禁（`verify_skills.py`、`audit.py --check`、`prepublish_scan.py --check`），文档与生成物一致性改为非阻塞提示，`unittest` 仅在改动 `scripts/`/`tests/`/`templates/` 或手动触发时运行，macOS ZIP 校验改为按需手动触发。

## 8.0 — 2026-12

- **全量加载瘦身与无损同对象收口（108 → 63 技能，客户端目录字符降幅 ~68%）**：
  - **移除 4 项与常见插件重名且无独有内容的本地镜像**：比对后删除 `credentials`、`uv`、`literature-search-arxiv`、`literature-search-openalex`，相关引用统一收口至 `paper-lookup`（原生覆盖 arXiv/OpenAlex 等 10 个学术 REST API）及其 `references/source-access-protocol.md`（内置自包含 `uv` 安装核查与 `.env`/API key 安全规范，零外部客户端插件依赖）。
  - **15 项同对象、同许可无损合并（保留 100% 功能并集与 `MIT`/`CC-BY-NC-SA-4.0` 隔离）**：
    - 第 1 类（14→6）：`de-ai-tone`（MIT）收口 7 项 `stephenturner/skill-deslop` 表层原语至 `references/primitives/`；`academic-writing-standards` 收口 `text-edit-contract`。
    - 第 2 类（10→6）：`latex-source-editing` 收口数学符号/表格/数学写作；`manuscript-optimizer` 收口 `draft-marker-discipline`。
    - 第 3 类（6→4）：`rebuttal-response` 收口 `rebuttal-guidance` 与 `submission-audit`。
    - 第 4 类（12→9）：`claim-source-verification` 收口 `citation-verifier`。
    - 第 5 类（8→5）：`proof-architect` 收口 `proof-writer` 与 `formula-derivation`；`statistical-methodology-study` 收口 `statistical-experimental-evaluation`。
    - 第 6 类（11→4）：`causal-inference-mixtape` 收口 6 项单估计量模块；新建 `empirical-analysis-workflows` 合并 R/Python 实证全流程。
    - 第 7 类（9→8）：`parallel-computing` 收口 `optimize-for-gpu`。
    - 第 8 类（10→5）：`nsfc-write` 收口 5 项 NSFC 专有 Layer-3 模块。
    - 第 9 类（13→9）：新建 `office-documents` 合并 Word/Excel/PowerPoint/PDF；`figure-pipeline` 收口 `figure-planning`。
    - 第 10 类（14→6）：新建 `verification-discipline` 合并 4 项验证纪律技能；`project-organization` 收口 `content-consolidation` 与 `task-closeout`；`code-review` 收口 `karpathy-guidelines`。
  - **宿主能力关键词探测 + 仓内自包含兜底**：在 `paper-lookup`、`literature-review`、`citation-management`、`claim-source-verification`、`source-access-protocol.md` 与 `meta/skill-library-architecture` 中建立两级解析机制——先按能力关键词探测当前运行环境可读的宿主/插件能力，未命中时落回仓内自包含兜底方案，并清理遗留的 `research-lookup` 指针。
  - **双语 `description` 压缩**：63 项技能的 `description` 统一压缩至 ≤90 字符（均值 ~77.7 字符），本地技能总注入降至 ~10.5K 字符，使本地 + 内置 + 全部已装插件在 Antigravity 下实现零截断全量加载。

## 未发布

- 共享协议在项目推进中主动判断主稿评审的价值，满足条件时无需用户点名即可调用开发评审分支。
- `academic-paper-reviewer` 增加可选的项目开发评审。主 Agent 从主稿出发选择对抗评审或客观评审，核实影响下一步的意见。论文推进、结构重写和统计方法设计按需引用，正式评审流程保持独立。
- 新增按客户端安装、隔离安装测试、Python 依赖清单和本地产物检查。共享协议明确交接、验收与发布范围。
- 远程转换和配图脚本新增显式参数 `--allow-remote`，直接调用 Python 接口需传 `allow_remote=True`。原生工具已完成的配图直接复用。两个同内容的 `_talk.py` 脚本改成兼容入口。
- PaperSpine 的 `--dispatch` 生成提示后返回 `prompts_prepared` 和 `reviewers_launched: false`，缺失回执须如实标明。正式评审仍需真实证据。

- 分离预览、重建和客户端挂载。系统同名技能不再遮蔽库内入口，保留第三方文件和链接。增加隔离回归测试。
- 保留 108 个入口。将 14 个入口的实现示例与专项章节移至各自参考目录，修复图表模板链接、投稿轮次和申报类型分流。
- 为文档、图像、转换与文献库任务明确可复用的宿主步骤和不能省略的检查。

## 7.10 — 2026-12-10

- **补齐“引用了却拿不到”的能力**（此前只有声明，现已真正可执行）：
  - `paper-spine`：并入上游 MIT 项目 [PaperSpine](https://github.com/WUBING2023/PaperSpine) 的 52 个 CLI 脚本（`src/scripts/`，1.3 MB），
    附 `NOTICE.md` 与 `LICENSE-PaperSpine.txt`；132 条命令现在可在技能目录直接运行。
  - `planning-with-files`：新增 `templates/{task_plan,findings,progress,loop}.md`，SKILL.md 中原本断掉的模板链接恢复有效。
  - `aer-replication`：新增 `examples/replication-package-skeleton/`（14 个文件：README、LICENSE、`run_all.do`、`code/00-03`、source-register、exhibit-register 等）。
  - `full-empirical-analysis-python`：新增 `scripts/assemble_manuscript_docx.py`（仅依赖 python-docx，把 Markdown 正文＋CSV 表＋图片拼成提交用 docx），已实测可用。
- **修复更早的断链**：`full-empirical-analysis-python/-r` 的 cookbook 内链接层级错误、`talk-decks` 的上游脚本路径、
  `fund-literature-review-writer` 的 `search/scripts` 相对层级、`pre-submission-reviewer` 误称自有脚本、`deep-research` 指向已移除套件的链接。
- **去重**：删除复制进 5 个无关技能的 `generate_schematic*.py`（保留在唯一引用它的 `ai-visual-assets`）。

## 7.9 — 2026-12-10

- **工具层合并与瘦身**：`audit_licenses.py` 与 `audit_provenance.py` 合并为单一入口 `audit.py`
  （`--json` / `--markdown` / `--check` / `--provenance`），许可策略表与上游名单同处一文件；
  三个脚本 514 行 → 1 个 312 行文件，输出逐字节不变。
- **删除过时脚本**：`link_to_agents.sh`（交互式 shell 版挂载器，客户端名单已失效，与 `link_all_agents.py` 重复）。
- **简化 CLI**：`link_all_agents.py` 去掉 `--group core|extra` 分组开关（当前只有 6 个挂载点，分组已无意义）。
- **新增 `scripts/README.md`**：8 个脚本的用途、何时跑、CI 对应关系、典型流程与约定集中到一份文档，
  README 的重复命令块收敛为一条流程 + 指向该文档。

## 7.8 — 2026-12

- **第 8 类（基金与申报）深度去重、去专业化重构与逻辑升级**：
  - **`grant-proposal-craft`**：补入「选题从已有成熟研究“长”出来三步法」与「新颖 × 积累 × 兴趣」交集（工序 0）、逻辑省力与节尾铺路 + 交付前逻辑自查六问（工序 2），并正式纳入「证据时点 A/B/C/D/E/F/X」前期基础门槛（工序 3）。
  - **`nsfc-write`（去重瘦身）**：消除 `SKILL.md` 与 `references/writing-guide.md`/`policy-and-compliance.md` 间重复段落，确立单一权威维护点；补充五层漏斗收窄、多维对照表差异论证、多机制交互桥、同类已立项项目增量对比、题目禁概念乱嫁接/生造新词、研究基础「核心发现→学术递进」、代表作席位合理排满与忌简写“无”；`policy-and-compliance.md` 升级科研失信全流程红线（填报 7 条 + 提交 4 条）；`writing-guide.md` 补入逻辑省力与逻辑自查六问。
  - **`fund-background-writer`**：修正过时四类科学问题属性为现行两类研究属性（自由探索类/目标导向类）；补充五层漏斗、多维对照表、多机制交互桥及理论/实践意义具实化。
  - **`fund-literature-review-writer`**：Step 8 补充近 3~5 年同类已立项项目增量对比与综述末段三问落回本课题。
  - **`fund-research-content-writer` & `fund-technical-route-writer`**：清除 `SKILL.md` 与 4 个参考文件中的管理科学硬编码（「管理科学属性」→「所属学科属性」等）；补充模块—挑战对应、清晰区分度及正向「支撑」/反向「完善」双向显性关联。
  - **`nsfc-figure`**：§2 新增去专业化通用版式「双向支撑—完善型」与「三栏式研究框架图」。
  - **`write-grant-proposal` & `nature-proposal-writer`**：补充匿名评审隐性归属词（「本校」「我院」「导师」「某省」）排查，并统一清洗第 8 类 7 个技能 `description_zh` 的冗余空格。

## 7.7 — 2026-12

- **基金与人才答辩体系升级与去重**：
  - **`grant-proposal-craft`**：扩展至 `0~7` 八道通用工序，补齐申报前判断与赛道布局（工序 0，含「重分量而非数量」产出纪律）、阅读成本五条收尾检查（工序 2）、不自我评价（工序 3）、「先讲问题、再讲成果」摘要写法（工序 4）、「研究目标 ≠ 技术难题 ≠ 科学问题」三层区分 + 五类硬核影响力证据 + 比较法/合作定位（工序 5）、未来工作「继承—创新—提升—凝练」四字诀（工序 6），以及提交后即启动与四者一致终检（工序 7）。
  - **`talent-program-application`**：补充杰青（青A）/优青（青B）/海优、长江与万人/青拔子类型对比、赛道切换与 1~3 年科研布局、5 年前早期硬核影响在「总体情况」中的口径区分、提交申请书后即启动答辩 PPT 准备，并修复答辩分段计时与 `grant-proposal-craft` 工序引用。
  - **`claim-source-verification` / `nsfc-write`**：分别补充第三方评价引证规范（原文/译文一致、禁止自评代他评）与亮点可提取/代表作归属三处一致检查。
  - **`talk-decks` §13**：补充每页四原则（三色 / 50 字 / 三秒 / 临近）、内容取舍（1 页成果串联总览 + 2~3 项成果、亮点 ≥50% 用时、总结不拔高）、启动时机与排练、现场规范（脱敏/归属/禁带/分段计时）及常备四问，并消除跨技能重复与内部编号/口径冲突。
- **精简 `ablation-studies-guide`（109 → 108 技能）**：将单因素消融与等算力基线要点并入 `statistical-experimental-evaluation`，移除已删技能引用，并同步更新全库计数、来源清单、索引与跨端软链。

## 7.6 — 2026-12

- **参考锚点与获取渠道校准（Evergreen Calibration）**：
  - **第 8 类（基金与申报）**：在 `nsfc-write/references/policy-and-compliance.md`、`SKILL.md`、`review-criteria.md`、`talent-program-application`、`nsfc-figure` 与 `fund-background-writer` 中，以「参考锚点 + 当年度官方核验」语态保留有价值的近年改革动向（正文瘦身提质、代表作个人实质贡献、AI 使用声明、交叉/科学工具/非共识试点）、典型项目规模量级、五年规划范例及国家自然科学基金委官方检索渠道。
  - **第 2 类（`ml-paper-writing`）**：升级 `templates/README.md` 与相关参考文档，补充各顶会（ICML/ICLR/NeurIPS/ACL/AAAI/COLM）官方门户、Git 仓库、明确检索关键词及下载后校验清单，并保留近年材料要求与季节节奏参考。
  - **元技能**：在 `meta/skill-library-architecture` 中将去时效化原则细化为四级分诊（直接保留 / 参考锚点+核验 / 提供获取渠道 / 直接删除 + 豁免保留）。

## 7.5 — 2026-12

- **全库去时效化与长效重构（Evergreen De-Dating）**：
  - **第 8 类（基金与申报）**：将 `nsfc-write/references/policy-2026.md` 重构为长效版 `policy-and-compliance.md`，删除单年申请量/财政预算/试点新变化等时效快照，保留并改写结构规范、代表作原则、AI 使用规范、类型定位与合规底线；同步去时效化 `nsfc-write`、`grant-proposal-craft`、`talent-program-application`（相对里程碑）、`nsfc-figure`、`fund-background-writer`、`fund-literature-review-writer` 与 `write-grant-proposal`。
  - **第 2 类（`ml-paper-writing`）**：移除过时年份锁定的会议 LaTeX 模板快照（`aaai2026`、`acl`、`colm2025`、`iclr2026`、`icml2026`、`neurips2025`），将 `templates/README.md`、`SKILL.md`、`checklists.md`、`reviewer-guidelines.md`、`workflows-and-templates.md` 与 `sources.md` 改写为长效官方门户与 CFP 核查指引，并清理失效的 `systems-paper-writing` 引用。
  - **第 4/5/6/10 类与元技能**：`citation-management/scripts/validate_citations.py` 改用动态 `datetime.date.today().year + 1`；清理 `proof-architect/.backups/` 残留；去时效化 `idea-evaluator`、`literature-review`、`paper-lookup`、`pyzotero`、`citation-verifier`、`aer-replication` 与 `planning-with-files`；并将“去时效化与长效价值判定”原则正式写入 `meta/skill-library-architecture`。

## 7.4 — 2026-12

- **新增独立元技能 `meta/skill-library-architecture`（108 领域技能 + 1 独立元技能 = 109）**：将本仓库沉淀的技能库架构设计、按作用对象垂直正交切分、六种原子化重构算子（功能并集守恒）、客户端提示词注入预算、严格 YAML、跨端软链挂载与许可/CI 治理规范整理为独立于全部 10 个领域分类的元技能，专用于处理技能相关文档。
- **扩展仓库脚本支持顶层 `meta/`**：`rebuild_all_skills_and_index.py`、`verify_skills.py`、`audit_licenses.py` 与 `audit_provenance.py` 均新增对 `meta/<skill>/SKILL.md` 的发现、重名拦截、许可归类与索引生成支持。
- **同步仓库文档与清单**：更新 `README.md`、`docs/THIRD_PARTY_NOTICES.md`、`docs/SKILLS_INDEX.md`、`licenses.json`、`docs/license-matrix.md`、`.github/CONTRIBUTING.md` 与 `CITATION.cff`。

## 7.3 — 2026-12

- **第 8 类三层正交架构重构（107 → 108 技能）**：将原置于 `nsfc-write` 内的跨类型通用工序抽离为独立 Layer-1 基础技能 `grant-proposal-craft`（通用工序 + 4 类档案路由），消除非 NSFC 技能对机构档案的反向依赖；Layer-2（`nsfc-write` / `talent-program-application` / `write-grant-proposal` / `nature-proposal-writer`）与 Layer-3（4 个 `fund-*` + `nsfc-figure`）实现严格互斥分层。
- **跨类对象归位与边界正交化**：
  - 将 `ablation-studies-guide` 从第 4 类（文献与研究设计）迁至第 5 类（统计与数学理论），与 `statistical-experimental-evaluation` 并列；
  - 明确第 5 类 `proof-architect` 与 `formula-derivation` / `proof-writer` / `identification-proofs` 的宏观/微观/推导/识别边界；
  - 明确第 6 类 `causal-inference-mixtape`（策略路由 + DAG/匹配）⊥ `did-analysis`（DID 识别与交错估计量）⊥ `event-studies`（动态事件研究绘图与金融 CAR）边界，移除失效引用；
  - 清理第 4 类 `literature-review` / `deep-research` 中的已删技能引用，并对齐第 2 类 `latex-math-notation-standards` ⊥ `math-writing-practice` 分工；
  - 将 `ml-paper-writing`（32 KB）中的重型模板工作流拆入 `references/workflows-and-templates.md`，主文件精简至 17 KB 并消除厂商锁定与重复引用校验。

## 7.2 — 2026-12

- **新增人才类项目类型档案**：新增 `08_Grants_and_Proposals/talent-program-application`（106 → 107 技能），覆盖海外优青/优青/杰青/长江学者的评分构成、字段口径、代表作五维选择、过去/未来两段结构（成果四拍 + 六层框图）、时间线与 AI 边界。
- **跨类型申报书通用工序与答辩补全**：`nsfc-write` 补充五道通用工序（评分表反推、三层读者、主张溯源、摘要最小完备结构、会评答辩四者一致门禁）；`write-grant-proposal` 补充评分表与主张溯源自检；`claim-source-verification` 新增 Grant-Dossier Mode（强主张坐标核验）；`talk-decks` 新增 §13 评审答辩（8~10 分钟结构、三层听众、视频答辩清单）。
- **单一归属去重与预算压缩**：消除 `nsfc-write` 与 `talk-decks` §13 / `claim-source-verification` 间的规则重复与页数公式冲突；修复 `talent-program-application` 中的幽灵引用（`通用工序 7.8` → `通用工序 2`、内联定义成果四拍与六层框图）及 `nsfc-write` 错字；将超长 `description`（`statistical-methodology-study`、`talent-program-application`、`nsfc-write`、`talk-decks`）全部压缩至 ≤247 字符（总目录提示词 32,364 字符），并补全 WorkBuddy / Kimi Code 软链。

## 7.1 — 2026-12

- **原子化合并与去重（113 → 106 技能）**：
  - 第 5 类：将 4 个共享同一 `topic_id` 交接 schema 的统计方法论阶段碎片（`statistical-problem-formulation`、`statistical-method-design`、`statistical-theory-analysis`、`stat-result-validator`）合并为 `statistical-methodology-study`（精简路由 + 4 份 `references/*.md`）；移除与 `statistical-analysis` 高度重叠的 `statistical-reporting`。
  - 第 4 类：移除与 `scientific-critical-thinking` 重叠的 `hypothesis-formulation`（保留其触发词至 `scientific-critical-thinking`）。
  - 第 8 类：将 `nsfc-policy` 收敛进 `nsfc-write/references/policy-2026.md`；将 `nsfc-literature` 的 OpenAlex 检索脚本与说明并入 `fund-literature-review-writer`。
- **巨型技能模块化拆解**：将 `full-empirical-analysis-r`（116 KB）、`full-empirical-analysis-python`（107 KB）和 `plot-specs`（28 KB）的细则与各库配方无损拆入 `references/`，保留精简路由 `SKILL.md`。
- **预算适配与失效引用清理**：压缩第 9 类 13 个技能的 `description` 至 ≤220 字符（总目录提示词降至约 32 KB，确保 Antigravity 100% 全量加载）；批量修复 28 个 `SKILL.md` 中的历史改名/已删技能引用，重建软链池并在 WorkBuddy/Kimi Code 中清理 8 条失效软链。

## 7.0 — 2026-12

- 第 9 类按产物对象重组为 13 个技能：文件层（`word-documents` `excel-workbooks`
  `powerpoint-decks` `pdf-documents`）、转换（`document-to-markdown`）、内容层
  （`talk-decks` `paper-to-deck` `latex-posters`）、图形层（`figure-planning`
  `figure-pipeline` `plot-specs`）、图表（`diagrams-as-code`）、素材（`ai-visual-assets`）。
- 办公与 PDF 技能为独立实现，依赖 python-docx / openpyxl / python-pptx / pypdf；
  仓库体积 5.0 MB → 1.4 MB。
- 新增可运行脚本：`docx_read/build/edit`、`xlsx_read/build/edit/check`、
  `pptx_read/build/edit/transition`、`pdf_read/text/ops/forms/make`。
- 许可清单：113 个技能中 111 可公开、2 含 NC/SA、0 专有。
