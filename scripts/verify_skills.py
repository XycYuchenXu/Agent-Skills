#!/usr/bin/env python3
"""校验技能库的完整性，重点是 frontmatter 能否被 agent 客户端真正解析。

历史教训：旧版本只读取前 512 字节并检查是否包含 "name:"，因此 405 个技能中
有 125 个虽然"校验通过"，却会被 DSH / Claude Code 等客户端静默丢弃，原因是
YAML frontmatter 存在真实语法错误：

  1. 重复的 description 键（yaml 解析器抛 "Map keys must be unique"）
  2. 多行双引号字符串里的裸引号（导致 "Nested mappings ..." 报错）
  3. 非法转义序列（如 \\C）

客户端解析失败时不会报错，只会跳过该技能，所以必须在这里严格拦截。

用法:
    python3 scripts/verify_skills.py            # 校验
    python3 scripts/verify_skills.py --fix-hint # 额外给出修复建议
"""

import os
import re
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ALL_SKILLS = os.path.join(BASE_DIR, "all_skills")
CATEGORIES = os.path.join(BASE_DIR, "categories")
META_DIR = os.path.join(BASE_DIR, "meta")

SKILL_NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


# ---------------------------------------------------------------- YAML 解析

try:
    import yaml  # PyYAML
except ImportError:
    yaml = None


def parse_frontmatter(text):
    """返回 (data, error)。data 为 None 时 error 说明原因。"""
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return None, "缺少起始 '---' 分隔符"

    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    if end is None:
        return None, "缺少结束 '---' 分隔符"

    fm = "\n".join(lines[1:end])

    # 关键：重复键检查必须在 PyYAML 之前执行。
    # PyYAML 对重复键「静默取最后一个」，但 DSH 使用的 yaml 库会抛
    # "Map keys must be unique" 并导致整个技能被静默丢弃。两者行为不同，
    # 因此不能只依赖 PyYAML。
    keys = re.findall(r"^([A-Za-z_][\w-]*):", fm, re.M)
    dups = sorted({k for k in keys if keys.count(k) > 1})
    if dups:
        return None, (
            f"重复的 frontmatter 键: {', '.join(dups)}"
            "（DSH 的 yaml 解析器会抛 Map keys must be unique 并丢弃该技能）"
        )

    if yaml is None:
        # 无 PyYAML 时退化为启发式检查，仍能抓住最常见的几类错误
        return {"__unparsed__": True}, None

    try:
        data = yaml.safe_load(fm)
    except Exception as exc:  # noqa: BLE001 - 需要报告任何解析失败
        return None, f"YAML 解析失败: {str(exc).splitlines()[0]}"

    if not isinstance(data, dict):
        return None, "frontmatter 不是 YAML 映射"
    return data, None


def heuristic_duplicate_keys(text):
    """不依赖 PyYAML 的重复键检测（用于额外提示）。"""
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return []
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if end is None:
        return []
    fm = "\n".join(lines[1:end])
    keys = re.findall(r"^([A-Za-z_][\w-]*):", fm, re.M)
    return sorted({k for k in keys if keys.count(k) > 1})


# ---------------------------------------------------------------- 主校验逻辑

def collect_skill_dirs():
    """从 categories/ 与 meta/ 收集真实技能目录（以 SKILL.md 存在为准）。"""
    found = {}
    collisions = []
    if os.path.isdir(CATEGORIES):
        for cat in sorted(os.listdir(CATEGORIES)):
            cat_dir = os.path.join(CATEGORIES, cat)
            if not os.path.isdir(cat_dir) or cat.startswith("."):
                continue
            for name in sorted(os.listdir(cat_dir)):
                skill_dir = os.path.join(cat_dir, name)
                if os.path.isfile(os.path.join(skill_dir, "SKILL.md")):
                    found[name] = skill_dir
    if os.path.isdir(META_DIR):
        for name in sorted(os.listdir(META_DIR)):
            if name.startswith("."):
                continue
            skill_dir = os.path.join(META_DIR, name)
            if os.path.isfile(os.path.join(skill_dir, "SKILL.md")):
                if name in found:
                    collisions.append((name, found[name], skill_dir))
                else:
                    found[name] = skill_dir
    return found, collisions


def main():
    fix_hint = "--fix-hint" in sys.argv
    errors = []
    warnings = []

    real_skills, collisions = collect_skill_dirs()
    for name, first_dir, second_dir in collisions:
        errors.append(f"{name}: 在 categories/ 和 meta/ 中重名 ({first_dir} vs {second_dir})")

    # ---- 1. all_skills/ 下每个条目：软链有效 + 能解析
    entries = []
    if os.path.isdir(ALL_SKILLS):
        entries = [s for s in sorted(os.listdir(ALL_SKILLS)) if not s.startswith(".")]

    print(f"正在校验 {len(entries)} 个挂载技能 + {len(real_skills)} 个源技能 (categories/ + meta/)...")
    print(f"YAML 解析器: {'PyYAML (严格模式)' if yaml else '内置启发式 (建议安装 PyYAML)'}")

    for s in entries:
        skill_path = os.path.join(ALL_SKILLS, s)

        # 名字族检查：macOS「同名保留」产生的 "name 2" 副本与目标不同名/含空格。
        # 即使它能解析，也永远不是合法技能名，必须当错误报出来而不是静默忽略。
        if ' ' in s:
            errors.append(f"{s}: 名字含空格（疑似「同名保留」副本，应删除）")
            continue
        if os.path.islink(skill_path):
            target_base = os.path.basename(os.readlink(skill_path).rstrip('/'))
            if target_base != s:
                errors.append(f"{s}: 条目名与链接目标名 ('{target_base}') 不一致")
                continue

        if not os.path.exists(skill_path):
            errors.append(f"{s}: 失效的软链 (broken symlink)")
            continue

        md_file = os.path.join(skill_path, "SKILL.md")
        if not os.path.isfile(md_file):
            errors.append(f"{s}: 缺少 SKILL.md")
            continue

        with open(md_file, "r", encoding="utf-8", errors="ignore") as f:
            text = f.read()

        data, err = parse_frontmatter(text)
        if err:
            dups = heuristic_duplicate_keys(text)
            extra = f" [重复键: {', '.join(dups)}]" if dups else ""
            errors.append(f"{s}: {err}{extra}")
            continue

        if data.get("__unparsed__"):
            continue

        name = data.get("name")
        desc = data.get("description")

        if not isinstance(name, str) or not name.strip():
            errors.append(f"{s}: frontmatter 缺少字符串类型的 name")
        elif not SKILL_NAME_RE.match(name):
            errors.append(f"{s}: name '{name}' 不符合 kebab-case 规范")
        elif name != s:
            warnings.append(f"{s}: 目录名与 frontmatter name ('{name}') 不一致")

        if not isinstance(desc, str) or not desc.strip():
            errors.append(f"{s}: frontmatter 缺少字符串类型的 description")
        elif len(desc.strip()) < 20:
            warnings.append(f"{s}: description 过短 ({len(desc.strip())} 字符)，可能影响触发")

    # Check the entire recursive discovery tree, including native system skills.
    discovered = {}
    for root, dirs, files in os.walk(ALL_SKILLS, followlinks=True):
        dirs[:] = [d for d in dirs if (not d.startswith('.') or d == '.system') and d != 'node_modules']
        if 'SKILL.md' not in files:
            continue
        md = os.path.join(root, 'SKILL.md')
        with open(md, encoding='utf-8') as f:
            data, err = parse_frontmatter(f.read())
        if err:
            errors.append(f'{md}: {err}')
            continue
        skill_name = data.get('name')
        if skill_name:
            if skill_name in discovered:
                errors.append(f'Duplicate skill name {skill_name}: {discovered[skill_name]} and {md}')
            discovered[skill_name] = md

    # ---- 2. categories/ + meta/ 中的技能是否都已挂载
    for name in real_skills:
        if name not in entries and name not in discovered:
            errors.append(f"{name}: 存在于 categories/ 或 meta/ 但未挂载到 all_skills/")

    # ---- 3. 空目录或既无软链也无 SKILL.md 的残留
    for s in entries:
        p = os.path.join(ALL_SKILLS, s)
        if os.path.isdir(p) and not os.path.islink(p) and not os.path.isfile(
            os.path.join(p, "SKILL.md")
        ):
            warnings.append(f"{s}: all_skills/ 下的实体目录缺少 SKILL.md")

    if warnings:
        print(f"\n⚠️  {len(warnings)} 个提醒:")
        for w in warnings:
            print("  -", w)

    if errors:
        print(f"\n❌ 发现 {len(errors)} 个问题:")
        for e in errors:
            print("  -", e)
        if fix_hint:
            print(
                "\n修复建议:\n"
                "  · 重复 description 键 → 合并为一个值（保留信息更全的那个或拼接）\n"
                "  · 多行双引号字符串 → 转义内部裸引号，或改用 | 块标量\n"
                "  · 非法转义 → 双引号内反斜杠需写成 \\\\\n"
            )
        return 1

    print(f"\n✅ 全部 {len(entries)} 个技能验证通过！frontmatter 均可被客户端正常解析。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
