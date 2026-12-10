#!/usr/bin/env python3
"""(重新) 建立 all_skills 软链池并生成 SKILLS_INDEX.md。

安全性约定
----------
本脚本**只读取** SKILL.md，从不写入或修改任何技能文件；
它唯一的写操作是重建 all_skills/ 下的软链（指向 categories/ 与 meta/ 中的真实目录）
以及覆盖生成 SKILLS_INDEX.md。因此运行它不会改变任何技能的功能。
"""
import os, sys, shutil
from normalize_discovery import normalize
NATIVE_NAMES = normalize()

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


# 1. Rebuild the all_skills symlink farm.
#
# 重要：这里**不能**用 shutil.rmtree(ALL_SKILLS_DIR) 整体删除重建。
# all_skills/ 下除了本脚本创建的技能软链外，还可能有客户端自己写入的
# 真实内容 —— 例如 Codex 会自动生成 all_skills/.system/（内含
# skill-creator、openai-docs 等系统技能，并以 .codex-system-skills.marker 标记）。
# 整体 rmtree 会永久销毁这些非本脚本管理的目录，且在 Codex 正并发重写
# 它们时抛 OSError 中断，留下一个被清空的技能池（曾真实发生）。
#
# 因此改为：只清理指向 categories/ 或 meta/ 的失效软链，其余内容一律保留。
print("Rebuilding all_skills symlink farm...")
os.makedirs(ALL_SKILLS_DIR, exist_ok=True)

removed = 0
for entry in os.listdir(ALL_SKILLS_DIR):
    path = os.path.join(ALL_SKILLS_DIR, entry)
    if os.path.islink(path) and not os.path.exists(path):
        os.unlink(path)      # 仅删除已经断裂的软链
        removed += 1

if removed:
    print(f"  清理: 失效软链 {removed} 个")

# 2) 自愈：把指向仓库之外的软链改回 categories/meta。
#    2026-12-05 曾有人在仓库外用一份副本（~/.cc-switch/skills）替换了池内全部软链，
#    结果所有客户端读的都是那份副本，仓库里的修改到不了客户端，且副本逐步漂移。
#    这里只动软链；真实目录（如 Codex 自建的 .system）一律不碰。
def _canonical_targets():
    mapping = {}
    for cat in sorted(os.listdir(CATEGORIES_DIR)):
        cp = os.path.join(CATEGORIES_DIR, cat)
        if not os.path.isdir(cp):
            continue
        for s in sorted(os.listdir(cp)):
            if s.startswith('.') or not os.path.isdir(os.path.join(cp, s)):
                continue
            mapping[s] = os.path.join('..', 'categories', cat, s)
    if os.path.isdir(META_DIR):
        for s in sorted(os.listdir(META_DIR)):
            if s.startswith('.') or not os.path.isdir(os.path.join(META_DIR, s)):
                continue
            mapping[s] = os.path.join('..', 'meta', s)
    return mapping


repaired = 0
_canon = _canonical_targets()
for entry in sorted(os.listdir(ALL_SKILLS_DIR)):
    path = os.path.join(ALL_SKILLS_DIR, entry)
    if not os.path.islink(path):
        continue
    want = _canon.get(entry)
    if want is None:
        continue
    if os.readlink(path).rstrip('/') != want.rstrip('/'):
        os.unlink(path)
        os.symlink(want, path)
        repaired += 1
if repaired:
    print(f"  自愈: 外指软链 {repaired} 个已改回 categories/meta")

# 名字族自检：macOS 在"同名保留"时会生成 "name 2" 这类副本。
# 悬空的副本已在上面按断链清掉；仍然可解析却与目标不同名的条目属于真重复，
# 重建逻辑永远不会认领它们，客户端也会按非法技能名静默丢弃 ——
# 静默留存只会持续积累噪声（2026-10 曾积下 101 条），因此这里必须显式失败。
misnamed = []
for entry in sorted(os.listdir(ALL_SKILLS_DIR)):
    path = os.path.join(ALL_SKILLS_DIR, entry)
    if not os.path.islink(path) or not os.path.exists(path):
        continue
    target = os.path.basename(os.readlink(path).rstrip('/'))
    if entry != target or ' ' in entry:
        misnamed.append(f'  {entry}  ->  {os.readlink(path)}')
if misnamed:
    raise SystemExit(
        "发现与目标不同名（或含空格）的池条目，疑似「同名保留」副本。\n"
        "它们不会被本脚本认领，也会被客户端按非法技能名丢弃；\n"
        "请确认后手工删除，再重跑本脚本：\n" + "\n".join(misnamed)
    )

cat_skills = {}
total_skills = 0      # 索引覆盖的技能总数（= 实际挂载的技能数）
created_links = 0     # 本次新建的软链数（幂等运行时为 0）

for cat in sorted(os.listdir(CATEGORIES_DIR)):
    cat_path = os.path.join(CATEGORIES_DIR, cat)
    if not os.path.isdir(cat_path):
        continue
    skills = sorted([s for s in os.listdir(cat_path) if not s.startswith('.') and os.path.isdir(os.path.join(cat_path, s))])
    cat_skills[cat] = []
    
    for s in skills:
        if s in NATIVE_NAMES:
            continue  # Codex native system entry is the single discovery entry.
        src = os.path.join('..', 'categories', cat, s)
        dst = os.path.join(ALL_SKILLS_DIR, s)
        if not os.path.exists(dst) and not os.path.islink(dst):
            os.symlink(src, dst)
            created_links += 1

        # Read metadata for index
        # 注意：这里只读取 SKILL.md，绝不写回，因此不会改动任何技能内容。
        desc = read_skill_description(os.path.join(cat_path, s, 'SKILL.md'))
        cat_skills[cat].append((s, desc))
        total_skills += 1

meta_skills = []
if os.path.isdir(META_DIR):
    for s in sorted(os.listdir(META_DIR)):
        if s.startswith('.') or not os.path.isfile(os.path.join(META_DIR, s, 'SKILL.md')):
            continue
        if s in NATIVE_NAMES:
            continue
        src = os.path.join('..', 'meta', s)
        dst = os.path.join(ALL_SKILLS_DIR, s)
        if not os.path.exists(dst) and not os.path.islink(dst):
            os.symlink(src, dst)
            created_links += 1
        desc = read_skill_description(os.path.join(META_DIR, s, 'SKILL.md'))
        meta_skills.append((s, desc))
        total_skills += 1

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
    f.write(f"> 所有技能均已完成去重、结构拆解、跨领域重组，并原生支持 **DeepSeek**, **Kimi**, **通义千问 Qwen**, **Qoder**, **豆包**, **Claude Code**, **OpenAI Codex**, **Gemini / Antigravity**, **Cursor** 等所有终端与编辑器 Agent。\n\n")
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

# Also normalize after upstream updates and link regeneration.
normalize()
