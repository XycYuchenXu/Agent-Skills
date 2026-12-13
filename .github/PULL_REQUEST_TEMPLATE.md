## 这个 PR 做了什么

<!-- 一句话 -->

## 类型

- [ ] 新增技能
- [ ] 修改技能规则（去重 / 拆分 / 重组）
- [ ] 修复缺陷（断链、frontmatter、失效引用）
- [ ] 文档 / 脚手架

## 自检

- [ ] `python3 scripts/rebuild_all_skills_and_index.py` 后 `docs/SKILLS_INDEX.md` 变化符合预期
- [ ] `python3 scripts/verify_skills.py` 已通过全部源入口校验
- [ ] `python3 -m unittest discover -s tests` 通过
- [ ] 删除的规则已在下面写明新主人
- [ ] 新增/更新的上游内容已在 `docs/THIRD_PARTY_NOTICES.md` 登记

## 被删除的规则归谁

<!-- 例：claim 强度规则 → claim-calibration -->
