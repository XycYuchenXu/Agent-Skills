#!/usr/bin/env python3
"""Mount one shared AGENTS.md into each AI client's global rule location.

Layout:
  ~/.agents/AGENTS.md            canonical hand-written source (tracked as templates/AGENTS.md)
  ~/.codex/AGENTS.md             -> symlink   (Codex global instructions)
  ~/.claude/CLAUDE.md            -> import    (@/abs/path, Claude user memory)
  ~/.gemini/config/rules/00-shared.md  -> symlink (Antigravity global customization root)
  ~/.workbuddy/rules/00-shared.md      -> symlink (WorkBuddy 5.13.2+ user rules)
  ~/.agents/references/project-context.md -> symlink (conditional reference, repo docs/PROJECT-CONTEXT.md)

DeepSeek Harness needs no mount: dsh-agent-instructions already reads <dshHome>/AGENTS.md
and <agentsHome>/AGENTS.md, i.e. ~/.dsh/AGENTS.md and ~/.agents/AGENTS.md.

Usage:
  python3 scripts/link_global_rules.py [--dry-run] [--check] [--source PATH]
"""
import argparse
import os
import shutil
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(REPO_ROOT, 'templates', 'AGENTS.md')
REFERENCE = os.path.join(REPO_ROOT, 'docs', 'PROJECT-CONTEXT.md')
DEFAULT_SOURCE = '~/.agents/AGENTS.md'


# (label, target, mode, client evidence)
TARGETS = [
    ('Codex', '~/.codex/AGENTS.md', 'link',
     'codex-home/src/instructions/mod.rs: global AGENTS.md from CODEX_HOME'),
    ('Antigravity', '~/.gemini/config/rules/00-shared.md', 'link',
     'language_server: rules/ under the global customization root'),
    ('WorkBuddy', '~/.workbuddy/rules/00-shared.md', 'link',
     'asar loadProjectRules: resolveUserConfigDir("rules", runtimeConfigDir); default ~/.workbuddy'),
    ('Claude Code', '~/.claude/CLAUDE.md', 'import',
     'CLAUDE.md supports @path includes; Claude does not read AGENTS.md'),
]


def expand(p):
    return os.path.expanduser(p)


def do_link(label, target, source, dry_run, results):
    full = expand(target)
    if os.path.islink(full) and os.readlink(full) == source:
        status = 'already linked'
    elif os.path.lexists(full):
        status = 'conflict (preserved)'
    elif dry_run:
        status = 'would link'
    else:
        os.makedirs(os.path.dirname(full), exist_ok=True)
        os.symlink(source, full)
        status = 'linked'
    results.append((label, target, 'symlink', status))


def do_import(label, target, source, dry_run, results):
    full = expand(target)
    line = '@' + source
    if os.path.islink(full) or (os.path.exists(full) and not os.path.isfile(full)):
        status = 'conflict (preserved)'
    else:
        text = ''
        if os.path.isfile(full):
            with open(full, encoding='utf-8') as f:
                text = f.read()
        if line in text.splitlines():
            status = 'already imports the shared file'
        elif dry_run:
            status = 'would append import'
        else:
            os.makedirs(os.path.dirname(full), exist_ok=True)
            with open(full, 'a', encoding='utf-8') as f:
                f.write(('\n' if text and not text.endswith('\n') else '') + line + '\n')
            status = 'import appended'
    results.append((label, target, 'import', status))


def main():
    ap = argparse.ArgumentParser(description='Mount one shared AGENTS.md into every client global rule path.')
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--check', action='store_true', help='report current state only')
    ap.add_argument('--source', default=DEFAULT_SOURCE)
    args = ap.parse_args()

    source = os.path.abspath(expand(args.source))
    print('=== Global rule file mount ===')
    print('Source: ' + source)

    if os.path.lexists(source) and not os.path.isfile(source):
        raise SystemExit('Invalid rule source')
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
    do_link('Project context reference', '~/.agents/references/project-context.md',
            REFERENCE, args.dry_run or args.check, results)

    print('--- Status ---')
    for label, target, mode, status in results:
        print('  %-24s [%-42s] %-8s : %s' % (label, target, mode, status))

    print('\nEvidence for each path: see docs/MOUNTS.md (section: global rule files).')
    if any(status.startswith('conflict') for *_, status in results):
        return 1
    if args.check and (not os.path.isfile(source) or any(
            status.startswith('would') for *_, status in results)):
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
