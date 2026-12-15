<!-- Source: stephenturner/skill-deslop (MIT) -->
# sentence-chain-repair — 句间关系：相邻句之间怎么排

本技能的对象是**相邻句之间的关系**：连续几句是不是同一个骨架、是不是同一个开头、一段里并排的案例是不是在凑数。它不改句子内部的结构，也不改段落边界。

## 拥有 / 不拥有

**拥有**
- 相邻句结构同款：连续两句以上，逗号数、成分顺序、长度接近（2.0×，唯一通过验证的句间特征）
- 同头排比 / anaphora abuse：连续几句同一开头
- 一段内三个以上平级案例：判断项，不是硬规则
- 句长参差与节奏：只作为**不改**的依据（0.87×）

**不拥有**
- 段首、段长、主题句位置 → [paragraph-opening-repair.md](paragraph-opening-repair.md)
- 句内句法、一句一意、句首连接词 → [sentence-syntax-repair.md](sentence-syntax-repair.md)
- 句内排比、三段式（偏好，实测 0.61–0.84×，人类更多）→ [rhetoric-repair.md](rhetoric-repair.md)
- 标点 → [punctuation-discipline.md](punctuation-discipline.md)；词与搭配 → [lexicon-deflation.md](lexicon-deflation.md)

## 契约

先加载 `academic-writing-standards` (`references/text-edit-contract.md`)。除六条硬约束外，本技能另有四条局部约束：

1. **只改关系，不改单句。** 一处改动必须能指到“连续两句以上”的同一个骨架或同一个开头；单句内部的毛病归 [sentence-syntax-repair.md](sentence-syntax-repair.md)。
2. **一段最多改一处。** 同一个 run 只打散一次；连续打散会制造新的同构，也会把段落改得比原文更碎。
3. **边界冻结。** 合并、拆分只发生在相邻句之间；不跨段，不动段落数量与顺序，不动列表与引语。
4. **案例只改主次。** 压缩案例时信息不删：每个案例的事实都要在改后文本里找得到，改变的是谁在主句、谁在半句。

## 规则

### 1. 相邻句结构同款 [validated 2.0×]

- **触发**：相邻两句以上，逗号数量相同、成分顺序相同、长度接近。典型是“主语＋动词＋宾语，＋补充说明”连续复现，单看每句都通顺，连起来像在填表。实测 AI 9.41 处/百段（连续两句）、0.84 处（连续三句），人类 4.81 与 0.41，都是 2 倍；该差异在人类语料内部稳定，不是体裁造成的。
- **改法**：打散其中一句的句法。合并、拆分、换语序或改成短句都行；只改句子内部，不动段落顺序，不删信息。
- **不改**：清单式段落本来就该整齐时（操作步骤、并列条款）；对话和引语；散文、小说等文学体裁的有意排比。

> ❌ Cloudflare 发长文提了一套凭证隔离框架，叫 Agent Access Model。AWS 把 Kiro Crew 开源了，一个能跑一整晚的多 agent 编排平台，标配签名审计日志。
>
> ✅ Cloudflare 发长文提了一套凭证隔离框架，叫 Agent Access Model。AWS 开源的 Kiro Crew 则是个能跑一整晚的多 agent 编排平台，签名审计日志是标配。

> ❌ 这个功能上线后用户反馈很好。团队的开发效率提升明显。下一步的优化方向已经确定。
>
> ✅ 这个功能上线后用户反馈很好，团队开发效率也提升了。下一步优化什么，已经定了。

### 2. 同头排比 / anaphora abuse [preference]

- **触发**：连续三句以上用同一个开头（同一主语＋情态、同一词组），即使其余部分不同。“他们假设……他们假设……他们假设……”是典型。中文语料没有单独测这一项；英文模式文献把它列为 tell，本技能按可读性偏好处理，不作为“AI 写的”证据。
- **改法**：改一处开头，或把相关点并成一句；并句时保留每个点。
- **不改**：修辞性反复（文学、宣言、法条并列）；同一主语为清晰性所必需时。若与规则 1 同时命中（骨架也相同），先按规则 1 改，改完不再叠加。

> ❌ 他们假设用户会付费。他们假设开发者会来建生态。他们假设生态会自己长出来。
>
> ✅ 他们假设用户会付费、开发者会来建生态，生态会自己长出来。

### 3. 一段内三个以上平级案例 [preference]

- **触发**：一段并排三个以上平级案例，且去掉任一案例信息不减。**这一层没有硬性触发标记**，是判断项：AI 的案例句密度是人类的 3–4 倍，但在已含案例的段落里，三案例占比 AI 0.6%、人类 0.5%，没有差别。所以“恰好三个”本身不是证据，只有案例确实平级、看得出在凑数时才压缩。
- **改法**：合并同类项；把次要案例压成半句；最有代表性的留在主句位置。信息不能删，只改主次。
- **不改**：叙事推进（先发生什么、怎么做的、结果如何）；清单式段落；对话与引语；文学体裁。判断不了是否凑数时保留并报告，不猜。

> ❌ Cloudflare 发长文提了一套凭证隔离框架，叫 Agent Access Model。AWS 把 Kiro Crew 开源了，一个能跑一整晚的多 agent 编排平台，标配签名审计日志。Y Combinator 也把内部工具 QM 放出来了，自带“人类批准门”和三档安全姿态。
>
> ✅ Cloudflare 发长文提了一套凭证隔离框架，叫 Agent Access Model。AWS 开源的 Kiro Crew 是个能跑一整晚的多 agent 编排平台，标配签名审计日志；Y Combinator 放出的内部工具 QM 则自带“人类批准门”和三档安全姿态。

### 4. 句长与节奏 [do-not-touch 0.87×]

- **触发**：文本“读起来太匀”“句子都差不多长”，或想靠拆句、并句、补短句制造节奏。
- **裁决**：**不改。** 句长均匀度 0.87×（CV 0.58 / 0.67），相邻句长差 1.00×；不拆、不并、不补短句、不删短句。段落长度 0.94× 同样不动，段长归 [paragraph-opening-repair.md](paragraph-opening-repair.md)。
- **英文手稿**：长句后接短句是可读性偏好 [preference]，只在英文写作或润色时按内容需要执行，不能作为“去 AI 味”的证据。一句一意的拆句测试在 [sentence-syntax-repair.md](sentence-syntax-repair.md) 规则 11，不在本技能。

## 流程

1. 读契约，通读一段，标记“连续两句以上”的 run：逐项比较逗号数、成分顺序、句长与开头。
2. 每个 run 只改一句（通常是中间那句），选信息改动成本最低的骨架变换：换语序、并句、改短句。
3. 合并时沿用原句的连接词，不新增过渡语；所有小句、限定、否定都保留。
4. 案例压缩只在平级且明显凑数时做；先说明这是判断，再改主次。
5. 复查是否产生新的同构 run；未命中的段落逐字保留，输出全文。

## 自检

- 每处改动能否指到一个 run（至少两句相邻句）？指不到就撤销。
- run 内是否至少有一句的逗号数、成分顺序或长度已经不同？
- 数字、时点、否定、限定词是否都在？有没有为了打散骨架而删掉一个分句？
- 有没有跨段合并或移动？段落数量与顺序是否未变？
- 有没有为“制造节奏”拆句或并句？句长 0.87× 不是改写理由。
- 有没有把句内排比（0.61×，人类更多）当成句间问题改掉？
- 案例压缩后，每个案例的事实是否都还能找到？
- 改后的新句子有没有和邻句形成新的同款骨架？
- 未命中的段落是否逐字未动？

## 相邻技能

- `academic-writing-standards` (`references/text-edit-contract.md`)：白名单、信息守恒、结构冻结，先读。
- [sentence-syntax-repair.md](sentence-syntax-repair.md)：句内句法、一句一意、句首连接词。
- [paragraph-opening-repair.md](paragraph-opening-repair.md)：段首零回指、连接词起段、主题句、段长。
- [rhetoric-repair.md](rhetoric-repair.md)：句内排比与三段式（偏好，不在这里处理）。
- [punctuation-discipline.md](punctuation-discipline.md)：标点；[lexicon-deflation.md](lexicon-deflation.md)：词与搭配。
- `de-ai-tone`：判断该调用哪些基元、按什么顺序、如何验收。

## 来源

- 中文规则正文（规则 1 的触发、改法与豁免；规则 3 的案例判断）逐字取自 `de-ai-tone/references/rules-zh.md` 第 3 条，上游为 [lieflat-less-ai-tone](https://github.com/larashero3-dotcom/lieflat-less-ai-tone)（MIT，Copyright (c) 2026 shiujan）。2.0× 与每百段计数见 `de-ai-tone/references/research-method.md` §5 第 3 行；三案例占比与案例密度见 rules-zh 第 3 条。语料为 629 篇 / 283 万字中文对照研究。
- 同头排比（anaphora abuse）的英文条目合并自原 `writing-anti-ai` 的 `原 writing-anti-ai 英文目录` §4.6：Wikipedia《Signs of AI writing》（CC BY-SA 4.0）、skill-deslop（MIT）、stop-slop 与 tropes.fyi（署名）；完整清单见 `de-ai-tone/NOTICE.md`。中文语料未单独测量该项，故只给 [preference]。
- 规则 4 的 0.87× / 1.00× / 0.94× 取自 `de-ai-tone/references/research-method.md` 的被拒表；“长句后接短句”的英文可读性口径吸收自 `scientific-prose-style`（Apache-2.0，Claude Science）规则 4，只作为英文写作偏好，不作为去 AI 依据。
- 中文部分不含 humanize-chinese 材料，不适用其 MIT Non-Commercial 限制。
