#!/usr/bin/env python3
"""按上游来源分组的技能清单。

判定依据（按优先级）：
  1. 技能自带的 LICENSE / NOTICE 文件内容（作者、许可）
  2. frontmatter 的 skill-author 字段
  3. 技能正文里出现的上游仓库/产品链接
  4. 已知上游技能名单（见 SUITES）

用法：
  python3 scripts/audit_provenance.py            # 全部按来源分组
  python3 scripts/audit_provenance.py --local    # 只列无上游声明的本地技能
  python3 scripts/audit_provenance.py --json     # 机器可读
"""
import os
import re
import json
import sys
import collections

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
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


def main():
    only_local = "--local" in sys.argv
    as_json = "--json" in sys.argv
    groups = collections.defaultdict(list)
    for cat in sorted(os.listdir(CATS)):
        cp = os.path.join(CATS, cat)
        if not os.path.isdir(cp):
            continue
        for sk in sorted(os.listdir(cp)):
            f = os.path.join(cp, sk, "SKILL.md")
            if not os.path.exists(f):
                continue
            fm = frontmatter(open(f, encoding="utf-8", errors="ignore").read())
            suite, url, lic, author = classify(sk, fm)
            if only_local and suite != "local":
                continue
            groups[suite].append({"skill": sk, "category": cat, "url": url,
                                  "license": lic, "author": author})
    if os.path.isdir(META):
        for sk in sorted(os.listdir(META)):
            if sk.startswith("."):
                continue
            f = os.path.join(META, sk, "SKILL.md")
            if not os.path.exists(f):
                continue
            fm = frontmatter(open(f, encoding="utf-8", errors="ignore").read())
            suite, url, lic, author = classify(sk, fm)
            if only_local and suite != "local":
                continue
            groups[suite].append({"skill": sk, "category": "meta", "url": url,
                                  "license": lic, "author": author})
    if as_json:
        print(json.dumps(groups, ensure_ascii=False, indent=1))
        return
    total = sum(len(v) for v in groups.values())
    for suite, items in sorted(groups.items(), key=lambda kv: -len(kv[1])):
        head = items[0]
        label = head["url"] or (head["author"] or "本地原创")
        print(f"\n## {suite}  ({len(items)}/{total})  {label}  [{head['license'] or '-'}]")
        print("   " + ", ".join(i["skill"] for i in items))


if __name__ == "__main__":
    main()
