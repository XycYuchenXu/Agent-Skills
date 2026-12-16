"""Build a review inventory without adding anything to the runtime skill catalog."""
from collections import Counter
import re
import sys

import yaml

from discovery import children, child_routes
from normalize_discovery import ROOT, sources

OUTPUT = ROOT / 'docs/CHILD_TOPICS.md'
TERM = re.compile(r'\b(?:[A-Z][A-Z0-9]{1,9}(?:-[A-Z0-9]+)?|[A-Za-z]+[A-Z][A-Za-z]+)\b')
NOISE = set('TODO NOTE MUST NEVER SHOULD DO NOT USE FILE NAME TRUE FALSE NULL PASS FAIL WARN STOP '
            'BY-SA NOTICE MAJOR MINOR VERIFY REQUIRED CHECKPOINT BLOCKED CONDITIONAL PROTOCOL-VIOLATION '
            'PATTERN PROTECTION INSIGHT INSIGHTs POSTER FORMAT NUMBER STATE END ADD KEEP RULES STEP ZIP '
            'DATASET-NAME ACCESS-DATE TASK USER OPEN PRE-SCREENED NEW CORPUS CHECKLIST ONE TITLE '
            'HIGH MEDIUM LOW YES NO BEFORE AFTER ALWAYS ONLY EVERY FIRST ALL THE AND FOR WITH FROM THIS '
            'WHEN WHY WHAT HOW YOU YOUR ARE NOT CAN READ RUN CHECK RESULT STATUS PENDING READY SKIP '
            'YYYY MM DD YYYY-MM-DD XXX TBD TODOs OK ID URL API PDF JSON AI HTML HTTP HTTPS'.split())


def extract(path):
    raw = path.read_text(encoding='utf-8')
    prose = re.sub(r'^```.*?^```.*?$', '', raw, flags=re.M | re.S)
    titles = []
    for heading in re.findall(r'^#{1,3}\s+(.+)$', prose, re.M):
        heading = re.sub(r'\[([^]]+)\]\([^)]+\)', r'\1', heading)
        heading = re.sub(r'^\d+[.)] +', '', heading).strip(' #')
        if not heading or heading.casefold() in ('overview', 'introduction', 'contents', 'table of contents'):
            continue
        clean = re.sub(r'[`*|<>\[\]]', '', heading)
        if clean and clean not in titles:
            titles.append(clean)
    summary = ' · '.join(titles[:2]) or path.stem.replace('_', ' ')
    if len(summary) > 100:
        summary = (titles[0] if len(titles[0]) <= 100 else summary[:99] + '…')
    terms = Counter(TERM.findall(raw))
    terms.update(TERM.findall(' '.join(titles)) * 3)
    return summary, terms


def render():
    routes = {(name, target): labels for name, labels, target in child_routes()}
    groups = {}
    frequency = Counter()
    for name, folder in sources().items():
        desc = yaml.safe_load((folder / 'SKILL.md').read_text(encoding='utf-8').split('---', 2)[1])['description']
        for path in children(folder):
            summary, terms = extract(path)
            frequency.update(terms.keys())
            groups.setdefault(name, []).append((path, path.relative_to(folder).as_posix(), desc, summary, terms))
    count = sum(map(len, groups.values()))
    lines = ['# 子文档主题与入口对照', '',
             f'覆盖 {len(groups)} 个技能的 {count} 份 Markdown 子文档，含 {len(routes)} 条经校验的直达路径。'
             '排除技能入口和生成的本地目录。由 `python3 scripts/child_topics.py --write` 更新。', '',
             '主题取自前两个有内容的标题，缺失时用文件名。直达词同时出现在父描述与正文链接中。'
             '末列是按标题加权筛选、父描述未包含的缩写或混合大小写专名，按频次初筛，最多列三项。'
             '候选可能只是案例用词或内部标志，不自动加入提示词。空白不代表没有其他同义表达。', '']
    for name, rows in groups.items():
        lines.extend([f'## {name}', '', '| 子文档 | 主题线索 | 直达词 | 待辨别专名 |', '|---|---|---|---|'])
        for path, target, desc, summary, terms in rows:
            extra = [term for term, score in terms.most_common()
                     if score >= 3 and frequency[term] <= 15 and term not in NOISE
                     and term.casefold() not in desc.casefold() and len(term) >= 3
                     and not re.fullmatch(r'[A-Z]\d+|[A-F0-9]{6}|[IVX]+|[A-Z]+-\d+', term)]
            url = path.relative_to(ROOT).as_posix()
            lines.append(f'| [{target}](../{url}) | {summary} | {routes.get((name, target), "")} | {", ".join(extra[:3])} |')
        lines.append('')
    return '\n'.join(lines)


if __name__ == '__main__':
    result = render()
    if sys.argv[1:] == ['--write']:
        OUTPUT.write_text(result, encoding='utf-8')
    elif sys.argv[1:] or not OUTPUT.exists() or OUTPUT.read_text(encoding='utf-8') != result:
        raise SystemExit('Refresh docs/CHILD_TOPICS.md with python3 scripts/child_topics.py --write')
