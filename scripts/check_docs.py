
#!/usr/bin/env python3
"""文档一致性检查：README / NOTICES 的锚点、相对链接、表格与计数。只读。"""
import os
import re
import sys
from pathlib import Path

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BT = chr(96)
problems = []


def read(name):
    with open(os.path.join(BASE, name), encoding="utf-8") as f:
        return f.read()


def check_anchors(text, name):
    anchors = set(re.findall(r'<a id="([^"]+)"', text))
    links = set(re.findall(r"\]\(#([^)]+)\)", text))
    for link in sorted(links - anchors):
        problems.append("%s: 页内链接 #%s 无对应锚点" % (name, link))


def check_relative_links(text, name):
    for target in set(re.findall(r"\]\(([^)#][^)]*)\)", text)):
        if target.startswith(("http://", "https://", "mailto:")):
            continue
        rel_dir = os.path.dirname(name)
        if not os.path.exists(os.path.join(BASE, rel_dir, target)):
            problems.append("%s: 相对链接目标不存在 %s" % (name, target))


def check_tables(text, name):
    lines = text.split("\n")
    i = 0
    t = 0
    while i < len(lines):
        if lines[i].lstrip().startswith("|") and (i == 0 or not lines[i - 1].lstrip().startswith("|")):
            block = []
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                block.append(lines[i])
                i += 1
            t += 1
            widths = {row.count("|") for row in block}
            if len(widths) > 1:
                problems.append("%s: 第 %d 张表列数不一致 %s（首行：%s）" % (
                    name, t, sorted(widths), block[0][:60]))
        else:
            i += 1


def check_readme_counts():
    readme = read("README.md")
    lines = readme.split("\n")
    cats_dir = os.path.join(BASE, "categories")
    for cat in sorted(os.listdir(cats_dir)):
        cat_path = os.path.join(cats_dir, cat)
        if not os.path.isdir(cat_path):
            continue
        num, short = cat.split("_", 1)
        disk = len([d for d in os.listdir(cat_path) if os.path.isdir(os.path.join(cat_path, d))])
        row = next((l for l in lines if l.startswith("| " + num + " |") and short in l), None)
        if row is None:
            problems.append("README.md: 分类表缺少 %s" % short)
            continue
        nums = re.findall(r"(\d+)\s*\|", row)
        got = int(nums[-1]) if nums else None
        if got != disk:
            problems.append("README.md: %s 技能数 %s，磁盘为 %d" % (short, got, disk))


def check_notices_coverage():
    try:
        sys.path.insert(0, os.path.join(BASE, "scripts"))
        import audit
        names = {r["name"] for r in audit.collect()}
    except Exception as exc:
        problems.append("无法读取技能清单：%s" % exc)
        return
    notices = read("docs/THIRD_PARTY_NOTICES.md")
    listed = set(re.findall(BT + r"([a-z0-9][a-z0-9-]*)" + BT, notices))
    for name in sorted(names - listed):
        problems.append("THIRD_PARTY_NOTICES.md: 缺少技能 %s" % name)


def check_skill_links():
    # Literal Markdown links to bundled resources. Ignore code and example projects.
    for root in ('categories', 'meta'):
        for md in (Path(BASE) / root).rglob('*.md'):
            fence = False
            for number, line in enumerate(md.read_text(encoding='utf-8').splitlines(), 1):
                if line.startswith((chr(96) * 3, '~~~')):
                    fence = not fence
                    continue
                if fence:
                    continue
                line = re.sub(r"`[^`]*`", "", line)
                for target in re.findall(r"\]\(([^ #)]+\.(?:md|py|sh))(?:#[^)]*)?\)", line):
                    if ':' in target:
                        continue
                    if 'diagrams-as-code/templates/' in md.as_posix() and target.startswith(
                            ('../../docs/project/', '../adr/', '../workflow_guide.md', '../operational_readiness.md')):
                        continue
                    if not (md.parent / target).is_file():
                        problems.append(f"{md.relative_to(BASE)}:{number} missing {target}")


def main():
    check_skill_links()
    for name in ("README.md", "docs/THIRD_PARTY_NOTICES.md"):
        text = read(name)
        check_anchors(text, name)
        check_relative_links(text, name)
        check_tables(text, name)
    check_readme_counts()
    check_notices_coverage()

    if problems:
        print("发现 %d 个文档问题：" % len(problems))
        for p in problems:
            print("  - " + p)
        sys.exit(1)
    print("文档检查通过：锚点、相对链接、表格、分类计数、归属覆盖一致。")


if __name__ == "__main__":
    main()
