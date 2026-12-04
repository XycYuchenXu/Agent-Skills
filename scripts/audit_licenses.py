
#!/usr/bin/env python3
"""逐技能许可清单：把「能不能公开、需要什么署名」变成可机读的数据。

只读取 SKILL.md 的 frontmatter 与 audit_provenance 的归类，不写任何技能文件。
用法：
  python3 scripts/audit_licenses.py            # 打印摘要
  python3 scripts/audit_licenses.py --json     # 输出 licenses.json 内容
  python3 scripts/audit_licenses.py --markdown # 输出 docs/license-matrix.md 内容
  python3 scripts/audit_licenses.py --check    # 有 blocked 项时 exit 1
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
CATS = os.path.join(BASE, "categories")
META = os.path.join(BASE, "meta")
sys.path.insert(0, HERE)

try:
    from audit_provenance import classify, frontmatter
except Exception:  # pragma: no cover
    classify = None
    def frontmatter(text):
        m = re.match(r"^---\n(.*?)\n---", text, re.S)
        return m.group(1) if m else ""

SUITE_POLICY = {
    "local":          ("MIT",         "ok",           "沿用仓库 MIT；无需额外署名"),
    "kdense":         ("MIT",         "ok",           "随附 K-Dense 版权与 MIT 全文"),
    "deslop":         ("MIT",         "ok",           "随附 stephenturner 版权与 MIT 全文"),
    "nature-ftdq":    ("MIT",         "ok",           "随附 ftdq 版权与 MIT 全文"),
    "lieflat":        ("MIT",         "ok",           "随附 shiujan 版权与 MIT 全文"),
    "hkust":          ("CC-BY-NC-SA-4.0", "restricted",  "不可商用；改编须同许可；须署名 Yuyu Luo"),
    "anti-defensive": ("MIT",         "ok",           "随附 Kiterlin 版权与 MIT 全文"),
    "clayton":        ("NOASSERTION", "needs-review", "仅署名，无公开许可文本；需作者确认或移除"),
}

RESTRICTIVE = ("NC", "Non-Commercial", "NonCommercial", "SA", "ShareAlike")
PROPRIETARY = ("proprietary", "all rights reserved")
NC_RE = re.compile(r"(?:^|[^A-Za-z])NC(?:[^A-Za-z]|$)|Non-?Commercial", re.I)
SA_RE = re.compile(r"(?:^|[^A-Za-z])SA(?:[^A-Za-z]|$)|Share-?Alike", re.I)


def is_noncommercial(decl):
    return bool(NC_RE.search(decl))


def is_sharealike(decl):
    return bool(SA_RE.search(decl))


def declared_license(fm):
    m = re.search(r"^license:\s*(.+)$", fm, re.M)
    if not m:
        return ""
    return m.group(1).strip().strip("'\"")


def classify_skill(name, cat, fm):
    decl = declared_license(fm)
    suite = "local"
    if classify is not None:
        try:
            suite, _url, _lic, _author = classify(name, fm)
        except Exception:
            suite = "local"
    spdx, redistribution, requirement = SUITE_POLICY.get(
        suite, ("NOASSERTION", "needs-review", "未知来源，需人工确认"))

    notes = []
    low = decl.lower()
    if decl:
        notes.append("declared: " + decl)
        if any(k in low for k in PROPRIETARY):
            spdx, redistribution, requirement = "Proprietary", "blocked", "声明为专有；公开再分发需授权"
        elif is_noncommercial(decl):
            spdx = "CC-BY-NC-SA-4.0" if is_sharealike(decl) else "MIT-NC"
            redistribution = "restricted"
            requirement = "不可商用（含 SA 时改编须同许可）" if is_sharealike(decl) else "不可商用；商用需授权或替换"
        elif "CC-BY-4.0" in decl:
            spdx, redistribution = "CC-BY-4.0", "ok"
            requirement = "CC BY 4.0：保留署名与许可链接"
        elif "Apache" in decl:
            spdx, redistribution = "Apache-2.0", "ok"
            requirement = "Apache-2.0：保留 NOTICE 与许可全文"
        elif "BSD" in decl:
            spdx, redistribution = "BSD-3-Clause", "ok"
            requirement = "BSD-3-Clause：保留版权与许可全文"
        elif "MIT" in decl:
            spdx, redistribution = "MIT", "ok"
            requirement = "MIT：保留版权与许可全文"

    return {
        "name": name,
        "category": cat,
        "source": suite,
        "declared_license": decl,
        "spdx": spdx,
        "redistribution": redistribution,
        "requirement": requirement,
        "notes": "; ".join(notes),
    }


def collect():
    rows = []
    for cat in sorted(os.listdir(CATS)):
        cat_dir = os.path.join(CATS, cat)
        if not os.path.isdir(cat_dir):
            continue
        for name in sorted(os.listdir(cat_dir)):
            md = os.path.join(cat_dir, name, "SKILL.md")
            if not os.path.isfile(md):
                continue
            with open(md, encoding="utf-8", errors="ignore") as f:
                fm = frontmatter(f.read())
            rows.append(classify_skill(name, cat, fm))
    if os.path.isdir(META):
        for name in sorted(os.listdir(META)):
            if name.startswith("."):
                continue
            md = os.path.join(META, name, "SKILL.md")
            if not os.path.isfile(md):
                continue
            with open(md, encoding="utf-8", errors="ignore") as f:
                fm = frontmatter(f.read())
            rows.append(classify_skill(name, "meta", fm))
    return rows


def summarize(rows):
    counts = {}
    for r in rows:
        counts[r["redistribution"]] = counts.get(r["redistribution"], 0) + 1
    return counts


def to_markdown(rows):
    counts = summarize(rows)
    B = chr(96)
    out = []
    out.append("# 逐技能许可矩阵")
    out.append("")
    out.append("> 由 " + B + "scripts/audit_licenses.py --markdown" + B + " 生成，请勿手改；增删技能后重跑。")
    out.append("")
    out.append("| 状态 | 数量 | 含义 |")
    out.append("|:--|--:|:--|")
    meaning = {
        "ok": "可随仓库公开分发（保留署名）",
        "restricted": "含不可商用或 SA 条款：可公开但须显著标注",
        "needs-review": "许可不明：公开前需人工确认",
        "blocked": "无再分发授权：公开前必须移除或取得许可",
    }
    for key in ("ok", "restricted", "needs-review", "blocked"):
        out.append("| " + B + key + B + " | %d | %s |" % (counts.get(key, 0), meaning[key]))
    out.append("")
    out.append("| 技能 | 分类 | 来源 | SPDX | 再分发 | 要求 |")
    out.append("|:--|:--|:--|:--|:--|:--|")
    order = {"blocked": 0, "needs-review": 1, "restricted": 2, "ok": 3}
    for r in sorted(rows, key=lambda x: (order.get(x["redistribution"], 9), x["category"], x["name"])):
        row = "| " + B + r["name"] + B + " | %s | %s | %s | " + B + "%s" + B + " | %s |"
        out.append(row % (r["category"], r["source"], r["spdx"], r["redistribution"], r["requirement"]))
    out.append("")
    return "\n".join(out)


def main():
    rows = collect()
    counts = summarize(rows)
    if "--json" in sys.argv:
        print(json.dumps({
            "generated_by": "scripts/audit_licenses.py",
            "schema_version": 1,
            "counts": counts,
            "skills": rows,
        }, ensure_ascii=False, indent=1))
        return
    if "--markdown" in sys.argv:
        print(to_markdown(rows))
        return
    print("技能总数: %d" % len(rows))
    for key in ("ok", "restricted", "needs-review", "blocked"):
        print("  %-13s %d" % (key, counts.get(key, 0)))
    if "--check" in sys.argv and counts.get("blocked"):
        print("")
        print("存在 blocked 技能，公开前必须处理：")
        for r in rows:
            if r["redistribution"] == "blocked":
                print("  - %s (%s)" % (r["name"], r["spdx"]))
        sys.exit(1)


if __name__ == "__main__":
    main()
