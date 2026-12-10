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
    # 1. Global / English Agents
    ('Claude Code', '~/.claude/skills', 'core'),
    ('OpenAI Codex', '~/.codex/skills', 'core'),
    ('Gemini CLI', '~/.gemini/config/skills', 'core'),
    ('Antigravity', '~/.gemini/antigravity/skills', 'core'),

    # 2. DeepSeek Harness (Desktop & CLI & Workspace)
    ('DSH Desktop', '~/Library/Application Support/dsh-desktop/harness/skills', 'core'),
    ('DSH TokenWorks Desktop', '~/Library/Application Support/tokenworks-electron/dsh/skills', 'core'),
    ('DSH CLI Default', '~/.dsh/skills', 'core'),
    #   DSH 的扫描根只有 ~/.dsh/skills、~/.agents/skills、<projectRoot>/.dsh/skills、
    #   <projectRoot>/.agents/skills 与内置目录（见 dsh-skill-filesystem/lib/index.js 的
    #   roots()）。~/Documents/deepseek-harness{,/default-workspace}/skills 从来不在其中，
    #   2026-12-10 核实后删除，不要重新加回；DSH 的数据目录已迁至
    #   ~/Documents/Agent Default Workspaces/deepseek-harness。

    # 3. Qoder & QoderWork
    ('Qoder Home', '~/.qoder/skills', 'core'),
    ('Qoder AppSupport', '~/Library/Application Support/Qoder/skills', 'core'),
    ('QoderWork Home', '~/.qoderwork/skills', 'core'),
    ('QoderWork AppSupport', '~/Library/Application Support/QoderWork/skills', 'core'),

    # 4. Kimi (Moonshot)
    ('Kimi Home', '~/.kimi/skills', 'core'),
    ('Kimi Work', '~/.kimi-work/skills', 'core'),
    ('Kimi AppSupport', '~/Library/Application Support/Kimi/skills', 'core'),
    ('Kimi Desktop AppSupport', '~/Library/Application Support/kimi-desktop/skills', 'core'),

    # 5. Qwen (Tongyi Qianwen / Qwen-Agent) —— 不挂载
    #   Qwen 桌面版 5.2 的技能由应用自管：Application Support/Qianwen/qwen-agent/
    #   <instance>/skills + .cloud-skills.json(云端同步)。原来的三条候选路径
    #   (~/.qwen/skills, ~/.qwen-agent/skills, AppSupport/Qwen/skills) 于 2026-11-11
    #   验证为惰性挂载并已删除；探针实验与结论见 README「挂载覆盖」。不要重新加回。

    # 6. Doubao (ByteDance)
    ('Doubao Home', '~/.doubao/skills', 'core'),
    ('Doubao AppSupport', '~/Library/Application Support/Doubao/skills', 'core'),

    # 7. AI Code Editors
    ('Cursor IDE', '~/.cursor/skills', 'core'),
    ('Windsurf IDE', '~/.windsurf/skills', 'core'),
    ('Continue Extension', '~/.continue/skills', 'core'),
    ('Trae IDE', '~/.trae/skills', 'core'),

    # 8. 后续补挂的客户端生态
    ('ZCode', '~/.zcode/skills', 'extra'),
    ('Shared agents root', '~/.agents/skills', 'extra'),
    ('CodeBuddy CLI', '~/.codebuddy/skills', 'extra'),
    ('GitHub Copilot CLI', '~/.copilot/skills', 'extra'),
    ('Doubao CLI home', '~/Doubao/skills', 'extra'),  # 客户端自建目录，来源未核实
]

# Clients that keep their own files inside the skills root -> per-entry symlinks.
ENTRY_TARGETS = [
    ('WorkBuddy', '~/.workbuddy/skills', 'extra'),
    ('Kimi Code', '~/.kimi-code/skills', 'extra'),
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