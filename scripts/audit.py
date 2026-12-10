#!/usr/bin/env python3
"""许可 · 来源 · 合规的统一审计入口。

一个文件承担三件事，取代原来分开的 audit_licenses.py 与 audit_provenance.py：
  1. 逐技能许可分类（能不能公开、要什么署名）
  2. 按上游来源分组（谁贡献了哪些技能）
  3. 合规门禁（有 blocked 项时非零退出）

只读取 SKILL.md 的 frontmatter 与技能内的声明，不写任何技能文件。

用法：
  python3 scripts/audit.py                       # 许可摘要
  python3 scripts/audit.py --json                # licenses.json 内容
  python3 scripts/audit.py --markdown            # docs/license-matrix.md 内容
  python3 scripts/audit.py --check               # 有 blocked 项时 exit 1
  python3 scripts/audit.py --provenance          # 按来源分组报告
  python3 scripts/audit.py --provenance --json   # 来源分组 JSON
  python3 scripts/audit.py --provenance --local  # 只列无上游声明的本地技能
"""
import collections
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)
CATS = os.path.join(BASE, "categories")
META = os.path.join(BASE, "meta")

SUITES = {
    "gstack": ({"autoplan", "benchmark", "benchmark-models", "canary", "careful", "codex",
                "context-restore", "context-save", "cso", "design-consultation", "design-html",
                "design-review", "design-shotgun", "devex-review", "document-generate",
                "document-release", "freeze", "guard", "gstack", "gstack-browse", "gstack-upgrade",
                "health", "investigate", "land-and-deploy", "landing-report", "learn", "make-pdf",
                "office-hours", "open-gstack-browser", "pair-agent", "plan-ceo-review",
                "plan-design-review", "plan-devex-review", "plan-eng-review", "plan-tune", "qa",
                "qa-only", "retro", "review", "scrape", "setup-browser-cookies", "setup-deploy",
                "setup-gbrain", "ship", "skillify", "sync-gbrain", "unfreeze"},
               "https://github.com/garrytan/gstack", "MIT"),
    "kdense": ({"aeon", "citation-management", "literature-review", "markitdown", "paper-lookup",
                "peer-review", "pymc", "pytorch-lightning", "pyzotero", "scientific-critical-thinking",
                "scientific-slides", "scientific-visualization", "scikit-learn", "statistical-analysis",
                "statsmodels", "sympy", "talk-decks", "plot-specs", "document-to-markdown"},
               "https://github.com/K-Dense-AI/scientific-agent-skills", "MIT"),
    "clayton": ({"markdown-mermaid-writing", "timesfm-forecasting", "diagrams-as-code"},
                "", "随技能"),
    "notion": ({"notion-knowledge-capture", "notion-meeting-intelligence",
                "notion-research-documentation", "notion-spec-to-implementation"},
               "https://github.com/makenotion/skills", "MIT"),
    "nature-ftdq": ({"nature-academic-search", "nature-citation", "nature-data", "nature-paper2ppt",
                     "nature-polishing", "nature-reader", "nature-response", "nature-writing", "paper-to-deck"},
                    "https://github.com/ftdq/nature-skills", "MIT"),
    "openai": ({"create-plan", "skill-installer", "gh-address-comments", "gh-fix-ci",
                "openai-docs", "imagegen", "review-agent", "paperjsx", "linear"},
               "https://github.com/openai/skills", "Apache-2.0"),
    "deslop": ({"lexicon-deflation", "rhetoric-repair", "sentence-syntax-repair",
                "punctuation-discipline", "sentence-chain-repair", "paragraph-opening-repair",
                "heading-and-list-hygiene", "claim-calibration"},
               "https://github.com/stephenturner/skill-deslop", "MIT"),
    "lieflat": ({"de-ai-tone"}, "https://github.com/larashero3-dotcom/lieflat-less-ai-tone", "MIT"),
    "imbad": ({"academic-research-suite"},
              "https://github.com/Imbad0202/academic-research-skills", "CC BY-NC 4.0"),
    "hkust": ({"intro-drafter", "idea-evaluator", "pre-submission-reviewer"},
              "https://github.com/HKUSTDial/Supervisor-Skills", "CC BY-NC-SA 4.0"),
    "anti-defensive": ({"stance-and-posture-repair"},
                       "https://github.com/Kiterlin/anti-defensive-writing", "MIT"),
}

AUTHOR_RULES = [
    ("kdense", "K-Dense Inc.", "https://github.com/K-Dense-AI/scientific-agent-skills", "MIT"),
    ("kdense-eco", "Kuan-lin Huang", "", "随技能"),
    ("ahk", "AHK Strategies", "", "随技能"),
    ("clayton", "Clayton Young / Superior Byte Works", "", "随技能"),
]


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---", text, re.S)
    return m.group(1) if m else ""


def classify(skill, fm):
    author = re.search(r"skill-author:\s*([^\n]+)", fm)
    author = author.group(1).strip().strip('"') if author else ""
    for name, (names, url, lic) in SUITES.items():
        if skill in names:
            return name, url, lic, author
    for name, key, url, lic in AUTHOR_RULES:
        if author.startswith(key.split(" / ")[0]):
            return name, url, lic, author
    if author:
        return "named-author", "", "随技能", author
    return "local", "", "", ""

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
    out.append("> 由 " + B + "scripts/audit.py --markdown" + B + " 生成，请勿手改；增删技能后重跑。")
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


def _skill_path(skill, cat):
    if cat == "meta":
        return os.path.join(META, skill, "SKILL.md")
    return os.path.join(CATS, cat, skill, "SKILL.md")


def _iter_skills():
    """Yield (skill, category) for categories/ and the top-level meta/."""
    for cat in sorted(os.listdir(CATS)):
        cp = os.path.join(CATS, cat)
        if not os.path.isdir(cp):
            continue
        for sk in sorted(os.listdir(cp)):
            if os.path.exists(os.path.join(cp, sk, "SKILL.md")):
                yield sk, cat
    if os.path.isdir(META):
        for sk in sorted(os.listdir(META)):
            if sk.startswith("."):
                continue
            if os.path.exists(os.path.join(META, sk, "SKILL.md")):
                yield sk, "meta"


def provenance(only_local=False, as_json=False):
    """Group skills by upstream suite / author."""
    groups = collections.defaultdict(list)
    for sk, cat in _iter_skills():
        fm = frontmatter(open(_skill_path(sk, cat), encoding="utf-8", errors="ignore").read())
        suite, url, lic, author = classify(sk, fm)
        if only_local and suite != "local":
            continue
        groups[suite].append({"skill": sk, "category": cat, "url": url,
                              "license": lic, "author": author})
    if as_json:
        print(json.dumps(groups, ensure_ascii=False, indent=1))
        return
    total = sum(len(v) for v in groups.values())
    for suite, items in sorted(groups.items(), key=lambda kv: -len(kv[1])):
        first = items[0]
        label = first["url"] or (first["author"] or "本地原创")
        print("\n## %s  (%d/%d)  %s  [%s]" % (suite, len(items), total, label, first["license"] or "-"))
        print("   " + ", ".join(i["skill"] for i in items))


def main():
    if "--provenance" in sys.argv:
        provenance(only_local="--local" in sys.argv, as_json="--json" in sys.argv)
        return

    rows = collect()
    counts = summarize(rows)
    if "--json" in sys.argv:
        print(json.dumps({
            "generated_by": "scripts/audit.py",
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
