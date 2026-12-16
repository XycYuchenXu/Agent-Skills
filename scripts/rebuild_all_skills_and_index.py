#!/usr/bin/env python3
"""(重新) 建立 all_skills 软链池并生成 SKILLS_INDEX.md。

安全性约定
----------
本脚本**只读取** SKILL.md，从不写入或修改任何技能文件；
它唯一的写操作是重建 all_skills/ 下的软链（指向 categories/ 与 meta/ 中的真实目录）
以及覆盖生成 SKILLS_INDEX.md。因此运行它不会改变任何技能的功能。
"""
import os
import sys
sys.dont_write_bytecode = True
from normalize_discovery import POOL, sources, target, conflicts

import yaml
from discovery import scope

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read_skill_description(skill_md):
    _, header, body = skill_md.read_text(encoding='utf-8').split('---', 2)
    data = yaml.safe_load(header)
    detail = scope(body) or data.get('description_zh', '')
    return ' · '.join(' '.join(value.split()) for value in (data['description'], detail) if value)


def main():
    # Check every source and existing entry before making the first change.
    skills = sources()
    blocked = conflicts(skills)
    if blocked:
        raise SystemExit(f"Pool conflict, review before rebuilding: {blocked}")
    POOL.mkdir(exist_ok=True)
    cat_skills, meta_skills = {}, []
    created_links = 0
    for name, directory in skills.items():
        link = POOL / name
        if not link.is_symlink():
            link.symlink_to(target(directory))
            created_links += 1
        group = (meta_skills if directory.parent.name == 'meta'
                 else cat_skills.setdefault(directory.parent.name, []))
        group.append((name, read_skill_description(directory / 'SKILL.md')))
    total_skills = len(skills)
    domain_count = total_skills - len(meta_skills)
    if meta_skills:
        print(f"Total skills indexed: {total_skills} ({domain_count} across {len(cat_skills)} categories "
              f"+ {len(meta_skills)} standalone meta; newly created symlinks: {created_links}).")
    else:
        print(f"Total skills indexed: {total_skills} across {len(cat_skills)} categories "
              f"(newly created symlinks: {created_links}).")

    # 2. Rebuild SKILLS_INDEX.md
    print("Generating SKILLS_INDEX.md...")
    index_path = os.path.join(BASE_DIR, 'docs', 'SKILLS_INDEX.md')
    with open(index_path, 'w', encoding='utf-8') as f:
        f.write(f"# Universal Agent Skills Index (全量通用技能索引表)\n\n")
        if meta_skills:
            f.write(f"> **本电脑统一技能库全景索引** | 涵盖 **{total_skills}** 个高精度专业 Agent 技能（**{len(cat_skills)} 个核心领域** × {domain_count} 项 + **{len(meta_skills)} 项独立元技能** `meta/`）。\n")
        else:
            f.write(f"> **本电脑统一技能库全景索引** | 涵盖 **{total_skills}** 个高精度专业 Agent 技能，划分为 **{len(cat_skills)} 个核心领域**。\n")
        f.write("> 这里列出仓库手写源。客户端发现路径与适配证据见 [挂载记录](MOUNTS.md)。\n\n")
        f.write("## 目录速查\n\n")

        for cat in sorted(cat_skills.keys()):
            f.write(f"- [{cat} ({len(cat_skills[cat])})](#{cat.lower().replace('_', '-')})\n")
        if meta_skills:
            f.write(f"- [meta — 独立元技能 ({len(meta_skills)})](#meta)\n")
        f.write("\n---\n\n")

        for cat in sorted(cat_skills.keys()):
            skills = cat_skills[cat]
            f.write(f"### <a id=\"{cat.lower().replace('_', '-')}\"></a>{cat} (共 {len(skills)} 项)\n\n")
            f.write("| 技能名称 | 功能与触发范围描述 |\n")
            f.write("|---|---|\n")
            for s, desc in skills:
                clean_desc = desc.replace('|', '\\|')
                f.write(f"| **`{s}`** | {clean_desc} |\n")
            f.write("\n")

        if meta_skills:
            f.write(f"### <a id=\"meta\"></a>meta — 独立元技能 (共 {len(meta_skills)} 项)\n\n")
            f.write("> 独立于全部领域分类之外，专用于治理技能库自身文档（`SKILL.md`、`references/`、分类、索引与软链）。\n\n")
            f.write("| 技能名称 | 功能与触发范围描述 |\n")
            f.write("|---|---|\n")
            for s, desc in meta_skills:
                clean_desc = desc.replace('|', '\\|')
                f.write(f"| **`{s}`** | {clean_desc} |\n")
            f.write("\n")

    print(f"SKILLS_INDEX.md generated successfully at {index_path}.")


if __name__ == '__main__':
    main()
