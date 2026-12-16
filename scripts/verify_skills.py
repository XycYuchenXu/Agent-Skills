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

sys.dont_write_bytecode = True
from normalize_discovery import POOL, sources, conflicts, normalize
SKILL_NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


# ---------------------------------------------------------------- YAML 解析

try:
    import yaml  # PyYAML
except ImportError:
    yaml = None


if yaml:
    class UniqueLoader(yaml.SafeLoader):
        def construct_mapping(self, node, deep=False):
            seen = set()
            for key, _ in node.value:
                name = self.construct_object(key, deep=deep)
                if name in seen:
                    raise ValueError(f"重复键 {name}")
                seen.add(name)
            return super().construct_mapping(node, deep=deep)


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
        data = yaml.load(fm, Loader=UniqueLoader)
    except Exception as exc:  # noqa: BLE001 - 需要报告任何解析失败
        return None, f"YAML 解析失败: {str(exc).splitlines()[0]}"

    if not isinstance(data, dict):
        return None, "frontmatter 不是 YAML 映射"
    return data, None


# Literal paths in inline code and Markdown links to bundled, read-only assets.
# Scripts can also refer to companion skills or external tools.
RESOURCE_PATH = re.compile(r"(?<=[`(])((?:references|assets|templates)/[\w./-]+\.\w+)(?=[`)# ])")


def main():
    if not yaml:
        raise SystemExit("Strict verification requires PyYAML")
    skills = sources()
    errors = [f"Unexpected pool entry: {n}" for n in conflicts(skills)]
    budget = characters = metadata = 0
    for name, directory in skills.items():
        link = POOL / name
        if not link.is_symlink() or os.path.realpath(link) != str(directory):
            errors.append(f"{name}: missing or misdirected symlink")
        md = directory / "SKILL.md"
        # Traverse only physical source trees, never arbitrary client links.
        for nested in directory.rglob("SKILL.md"):
            if nested != md:
                errors.append(f"Nested entry: {nested}")
        text = md.read_text(encoding="utf-8")
        for path in sorted(set(RESOURCE_PATH.findall(text))):
            resource = directory / path
            if not resource.resolve().is_relative_to(directory) or not resource.is_file():
                errors.append(f"{name}: missing or external resource {path}")
        data, error = parse_frontmatter(text)
        if error:
            errors.append(f"{name}: {error}")
            continue
        if not SKILL_NAME_RE.fullmatch(name) or data.get("name") != name:
            errors.append(f"{name}: invalid or mismatched name")
        desc = data.get("description")
        if not isinstance(desc, str) or not desc.strip() or len(desc) > 250 or "\n" in desc:
            errors.append(f"{name}: expected single-line description of 1–250 characters")
        else:
            budget += len((name + desc).encode())
            characters += len(name + desc)
            metadata += len(text.split("---", 2)[1].encode())
    # Local regression bounds, not client context limits.
    for label, value, limit in (("directory bytes", budget, int(os.getenv("SKILL_DIRECTORY_BYTES", "10240"))),
                                ("directory characters", characters, 8000),
                                ("frontmatter bytes", metadata, 22528)):
        if value > limit:
            errors.append(f"{label}: {value} exceeds {limit}")
    if errors:
        if "--fix-hint" in sys.argv:
            print("Inspect source YAML, duplicate names and pool targets before rebuilding.")
        raise SystemExit("\n".join(errors))
    collisions = normalize().intersection(skills)
    if collisions:
        print("Warning: native names also present:", sorted(collisions))
    print(f"Verified {len(skills)} source entries and links. Directory fields: {budget} bytes, {characters} characters. Frontmatter: {metadata} bytes.")


if __name__ == "__main__":
    main()
