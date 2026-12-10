#!/usr/bin/env python3
"""Universal Agent Skills symlink manager.

Two mounting modes:

  dir      Replace <root> with a single symlink to all_skills. Zero redundancy;
           use it when the client treats <root> as a pure skill directory.
  entries  Create one symlink per skill inside <root>, leaving every file the
           client keeps there untouched. Use it when the client stores its own
           state or bundled skills next to user skills (WorkBuddy writes
           .*_migration.json markers there; Kimi Code keeps a real .system/).

Usage:
  python3 link_all_agents.py [--group all|extra] [--dry-run] [--purge-dangling]
"""
import argparse
import os
import shutil
import time

from normalize_discovery import normalize

normalize()

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE_ALL = os.path.join(REPO_ROOT, 'all_skills')
TS = time.strftime('%Y%m%d%H%M%S')

# (label, path, group) -- group "extra" = clients added after the original rollout
DIR_TARGETS = [
    # 规则一：能在客户端代码里找到扫描证据才挂（核查记录见 docs/MOUNTS.md，2026-12-10）。
    # 规则二：客户端自己就读共享根 ~/.agents/skills 的，不再额外挂它的自有目录，
    #         避免同一技能在客户端里出现两份；这些客户端只在下表注释与 docs/MOUNTS.md 里登记。
    ('Shared agents root', '~/.agents/skills', 'core'),
    #   user 级共享根，已覆盖：OpenAI Codex（scan "$HOME/.agents/skills" user）、
    #   DeepSeek Harness（roots() 的 user-agents）、Kimi（agent-core USER_GENERIC_DIRS）。
    #   因此 ~/.codex/skills、~/.dsh/skills、Kimi 的 daimon-share/daimon/skills 与
    #   ~/.kimi-code/skills 都不再单独挂载。

    ('Claude Code', '~/.claude/skills', 'core'),
    #   Claude.app: join(homedir(), ".claude", "skills")；项目级 <proj>/.claude/skills。
    #   Claude 不读 .agents，必须单独挂。

    ('Qoder IDE', '~/.qoder/skills', 'core'),
    #   workbench: join(userHome, ".qoder", "skills")；项目级 <folder>/.qoder/skills。
    #   Qoder 对 .agents 只在项目级生效，user 级自有根仍需挂。

    ('QoderWork', '~/.qoderwork/skills', 'core'),
    #   constants: join(homedir(), ".qoderwork", "skills")；用户级唯一根，不读 .agents。

    ('Antigravity', '~/.gemini/config/skills', 'core'),
    #   原生 language_server: "~/.gemini/config/skills/<name>/" 加 skills_paths 配置；
    #   它对 .agents 只在 workspace 级生效，user 级要单独挂。
    #   注意 Gemini.app 本身没有默认技能目录（只认用户自选文件夹与内置插件）。
]

# Clients that keep their own files inside the skills root -> per-entry symlinks.
ENTRY_TARGETS = [
    ('WorkBuddy', '~/.workbuddy/skills', 'extra'),
    #   .skill-list-cache.json 的 filePath 全在 ~/.workbuddy/skills/<name>/SKILL.md
    #   （397 条），没有任何 .agents 来源 —— 它不读共享根，必须单独挂；
    #   目录内另有 WorkBuddy 自写的 .*_migration.json，只能逐条目建链。
]


def link_dir(name, target_path, dry_run, results):
    full = os.path.expanduser(target_path)
    os.makedirs(os.path.dirname(full), exist_ok=True)

    if os.path.islink(full):
        if os.readlink(full) == SOURCE_ALL:
            results.append((name, target_path, 'dir', 'already linked'))
            return
        if dry_run:
            results.append((name, target_path, 'dir', 'would relink'))
            return
        os.unlink(full)
    elif os.path.isdir(full):
        backup = f'{full}.bak.{TS}'
        if dry_run:
            results.append((name, target_path, 'dir', f'would back up to {os.path.basename(backup)} and link'))
            return
        print(f'Backing up existing directory {full} -> {backup}')
        shutil.move(full, backup)
    elif os.path.exists(full):
        if not dry_run:
            os.remove(full)

    if dry_run:
        results.append((name, target_path, 'dir', 'would link'))
        return
    os.symlink(SOURCE_ALL, full)
    results.append((name, target_path, 'dir', 'linked'))


def link_entries(name, target_path, dry_run, purge_dangling, results):
    full = os.path.expanduser(target_path)

    if os.path.islink(full):
        # A previous whole-directory link would hide the client's own files; drop it.
        if dry_run:
            results.append((name, target_path, 'entries', 'would replace whole-dir link'))
            return
        os.unlink(full)
    if not dry_run:
        os.makedirs(full, exist_ok=True)
    elif not os.path.isdir(full):
        results.append((name, target_path, 'entries', 'would create directory + entries'))
        return

    created = repaired = kept = 0
    for entry in sorted(os.listdir(SOURCE_ALL)):
        if entry.startswith('.'):
            continue
        src = os.path.join(SOURCE_ALL, entry)
        if not os.path.isdir(src) or not os.path.exists(os.path.join(src, 'SKILL.md')):
            continue
        dst = os.path.join(full, entry)
        if os.path.islink(dst):
            if os.readlink(dst) == src:
                continue
            repaired += 1
            if not dry_run:
                os.unlink(dst)
                os.symlink(src, dst)
        elif os.path.lexists(dst):
            kept += 1  # client-owned entry with the same name: never overwrite
        else:
            created += 1
            if not dry_run:
                os.symlink(src, dst)

    purged = 0
    if purge_dangling and not dry_run:
        for entry in os.listdir(full):
            dst = os.path.join(full, entry)
            if os.path.islink(dst) and not os.path.exists(dst):
                os.unlink(dst)
                purged += 1

    note = f'{created} new / {repaired} repaired / {kept} client-owned kept'
    if purge_dangling:
        note += f' / {purged} dangling purged'
    results.append((name, target_path, 'entries', ('would: ' if dry_run else '') + note))


def main():
    ap = argparse.ArgumentParser(description='Link the shared skill pool into local AI clients.')
    ap.add_argument('--group', choices=['all', 'extra', 'core'], default='all',
                    help='all = every client (default); extra = only the later additions')
    ap.add_argument('--dry-run', action='store_true', help='report actions without touching the filesystem')
    ap.add_argument('--purge-dangling', action='store_true',
                    help='entries mode: delete symlinks inside the root whose target no longer exists')
    args = ap.parse_args()

    print('=== Universal Agent Skills Symlink Manager ===')
    print(f'Source: {SOURCE_ALL}')
    print(f'Group : {args.group}' + ('  (dry run)' if args.dry_run else '') + '\n')

    def selected(group):
        return args.group == 'all' or group == args.group

    results = []
    for name, path, group in DIR_TARGETS:
        if selected(group):
            link_dir(name, path, args.dry_run, results)
    for name, path, group in ENTRY_TARGETS:
        if selected(group):
            link_entries(name, path, args.dry_run, args.purge_dangling, results)

    print('\n--- Symlink Status Report ---')
    for name, path, mode, status in results:
        print(f'  {name:28} [{path:58}] {mode:7} : {status}')

    print(f'\n{len(results)} target(s) processed. Pool: {SOURCE_ALL}')


if __name__ == '__main__':
    main()