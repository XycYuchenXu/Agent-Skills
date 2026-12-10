
#!/usr/bin/env python3
"""Mount one shared AGENTS.md into each AI client's global rule location.

Layout:
  ~/.agents/AGENTS.md            canonical hand-written source (tracked as templates/AGENTS.md)
  ~/.codex/AGENTS.md             -> symlink   (Codex global instructions)
  ~/.claude/CLAUDE.md            -> import    (@/abs/path, Claude user memory)
  ~/.gemini/config/rules/00-shared.md  -> symlink (Antigravity global customization root)
  ~/.codebuddy/rules/00-shared.md      -> symlink (WorkBuddy user rules)

DeepSeek Harness needs no mount: dsh-agent-instructions already reads <dshHome>/AGENTS.md
and <agentsHome>/AGENTS.md, i.e. ~/.dsh/AGENTS.md and ~/.agents/AGENTS.md.

Usage:
  python3 scripts/link_global_rules.py [--dry-run] [--check] [--source PATH]
"""
import argparse
import os
import shutil
import sys
import time

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(REPO_ROOT, 'templates', 'AGENTS.md')
DEFAULT_SOURCE = '~/.agents/AGENTS.md'
TS = time.strftime('%Y%m%d%H%M%S')

# (label, target, mode, client evidence)
TARGETS = [
    ('Codex', '~/.codex/AGENTS.md', 'link',
     'codex-home/src/instructions/mod.rs: global AGENTS.md from CODEX_HOME'),
    ('Antigravity', '~/.gemini/config/rules/00-shared.md', 'link',
     'language_server: rules/ under the global customization root'),
    ('WorkBuddy', '~/.codebuddy/rules/00-shared.md', 'link',
     'renderProjectRulesXml: project and user rules discovered under .codebuddy/rules/'),
    ('Claude Code', '~/.claude/CLAUDE.md', 'import',
     'CLAUDE.md supports @path includes; Claude does not read AGENTS.md'),
]


def expand(p):
    return os.path.expanduser(p)


def backup(path):
    dst = path + '.bak.' + TS
    shutil.move(path, dst)
    return dst


def do_link(label, target, source, dry_run, results):
    full = expand(target)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    if os.path.islink(full):
        if os.readlink(full) == source:
            results.append((label, target, 'symlink', 'already linked'))
            return
        if dry_run:
            results.append((label, target, 'symlink', 'would relink'))
            return
        os.unlink(full)
    elif os.path.exists(full):
        if dry_run:
            results.append((label, target, 'symlink', 'would back up existing file and link'))
            return
        print('  backing up existing file %s -> %s' % (full, os.path.basename(full) + '.bak.' + TS))
        backup(full)
    if dry_run:
        results.append((label, target, 'symlink', 'would link'))
        return
    os.symlink(source, full)
    results.append((label, target, 'symlink', 'linked'))


def do_import(label, target, source, dry_run, results):
    full = expand(target)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    body = ('# Claude Code user memory\n'
            '# Shared protocol lives in ' + source + ' (mounted by scripts/link_global_rules.py).\n'
            '@' + source + '\n')
    if os.path.islink(full):
        if dry_run:
            results.append((label, target, 'import', 'would replace symlink with import file'))
            return
        os.unlink(full)
    elif os.path.exists(full):
        text = open(full, encoding='utf-8').read()
        if ('@' + source) in text:
            results.append((label, target, 'import', 'already imports the shared file'))
            return
        if dry_run:
            results.append((label, target, 'import', 'would back up existing file and write import'))
            return
        backup(full)
    if dry_run:
        results.append((label, target, 'import', 'would write import file'))
        return
    with open(full, 'w', encoding='utf-8') as fh:
        fh.write(body)
    results.append((label, target, 'import', 'import file written'))


def main():
    ap = argparse.ArgumentParser(description='Mount one shared AGENTS.md into every client global rule path.')
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--check', action='store_true', help='report current state only')
    ap.add_argument('--source', default=DEFAULT_SOURCE)
    args = ap.parse_args()

    source = os.path.abspath(expand(args.source))
    print('=== Global rule file mount ===')
    print('Source: ' + source)

    if not os.path.exists(source):
        if args.dry_run or args.check:
            print('  source missing (would copy templates/AGENTS.md)')
        else:
            os.makedirs(os.path.dirname(source), exist_ok=True)
            shutil.copy2(TEMPLATE, source)
            print('  source created from templates/AGENTS.md')

    print('DeepSeek Harness: no mount needed (reads <dshHome>/AGENTS.md and <agentsHome>/AGENTS.md)\n')

    results = []
    for label, target, mode, evidence in TARGETS:
        if mode == 'link':
            do_link(label, target, source, args.dry_run or args.check, results)
        else:
            do_import(label, target, source, args.dry_run or args.check, results)

    print('--- Status ---')
    for label, target, mode, status in results:
        print('  %-14s [%-42s] %-8s : %s' % (label, target, mode, status))

    print('\nEvidence for each path: see docs/MOUNTS.md (section: global rule files).')
    return 0


if __name__ == '__main__':
    sys.exit(main())
