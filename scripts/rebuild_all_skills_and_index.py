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

try:
    import yaml
except ImportError:
    yaml = None


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CATEGORIES_DIR = os.path.join(BASE_DIR, 'categories')
META_DIR = os.path.join(BASE_DIR, 'meta')
ALL_SKILLS_DIR = os.path.join(BASE_DIR, 'all_skills')


def _frontmatter_text(path):
    """返回 SKILL.md 的 frontmatter 文本（不含 --- 分隔行），失败返回 None。"""
    try:
        with open(path, 'r', encoding='utf-8', errors='ignore') as f:
            text = f.read()
    except OSError:
        return None
    lines = text.split('\n')
    if not lines or lines[0].strip() != '---':
        return None
    for i in range(1, len(lines)):
        if lines[i].strip() == '---':
            return '\n'.join(lines[1:i])
    return None


def _scalar_from_naive_scan(path):
    """退回旧版逐行扫描逻辑（仅当 YAML 不可用时使用）。

    保持与旧实现相同的优先级：description_zh 优先于 description。
    该方式对多行双引号标量会截断，因此仅作降级兜底。
    """
    try:
        with open(path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
    except OSError:
        return None
    desc = None
    for line in content.split('\n'):
        if line.startswith('description_zh:'):
            return line.replace('description_zh:', '').strip().strip('"').strip("'")
        if line.startswith('description:') and desc is None:
            desc = line.replace('description:', '').strip().strip('"').strip("'")
    return desc


def read_skill_description(skill_md):
    """提取用于索引展示的描述文本。

    优先级与历史行为一致：description_zh 存在则优先，
    否则用 description；两者都没有时返回 "No description"。

    改用真正的 YAML 解析，以正确处理多行双引号标量、块标量（| 与 >）
    以及内部转义，避免旧版逐行扫描造成的截断。
    """
    if not os.path.exists(skill_md):
        return "No description"

    fm = _frontmatter_text(skill_md)
    if fm is None:
        return _scalar_from_naive_scan(skill_md) or "No description"

    if yaml is not None:
        try:
            data = yaml.safe_load(fm)
        except Exception:
            # frontmatter 无法解析时退回扫描，保证索引仍能生成
            data = None
        if isinstance(data, dict):
            for key in ('description_zh', 'description'):
                value = data.get(key)
                if isinstance(value, str) and value.strip():
                    return ' '.join(value.split())
            return "No description"

    return _scalar_from_naive_scan(skill_md) or "No description"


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
                clean_desc = desc.replace('|', '\\|')[:140]
                f.write(f"| **`{s}`** | {clean_desc}... |\n")
            f.write("\n")

        if meta_skills:
            f.write(f"### <a id=\"meta\"></a>meta — 独立元技能 (共 {len(meta_skills)} 项)\n\n")
            f.write("> 独立于全部领域分类之外，专用于治理技能库自身文档（`SKILL.md`、`references/`、分类、索引与软链）。\n\n")
            f.write("| 技能名称 | 功能与触发范围描述 |\n")
            f.write("|---|---|\n")
            for s, desc in meta_skills:
                clean_desc = desc.replace('|', '\\|')[:140]
                f.write(f"| **`{s}`** | {clean_desc}... |\n")
            f.write("\n")

    print(f"SKILLS_INDEX.md generated successfully at {index_path}.")


if __name__ == '__main__':
    main()
