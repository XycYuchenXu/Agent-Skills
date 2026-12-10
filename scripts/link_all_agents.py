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
    # 只挂载能在客户端自身代码/状态里找到扫描证据的目录（核查记录见 docs/MOUNTS.md，
    # 核查日期 2026-12-10）。按客户端命名习惯推测、但代码里根本没有该路径的一律不挂。
    ('Claude Code', '~/.claude/skills', 'core'),
    #   Claude.app: join(homedir(), ".claude", "skills")，另有项目级 <proj>/.claude/skills

    ('OpenAI Codex', '~/.codex/skills', 'core'),
    #   CodexCLI 扫描脚本: scan "<CODEX_HOME 或 ~/.codex>/skills" user

    ('Shared agents root', '~/.agents/skills', 'core'),
    #   多客户端共用的 user 级根：Codex 扫描 $HOME/.agents/skills；DSH roots() 的
    #   user-agents；Kimi agent-core 的 USER_GENERIC_DIRS

    ('DSH CLI Default', '~/.dsh/skills', 'core'),
    #   dsh-skill-filesystem roots(): <dshHome>/skills，dshHome 默认 ~/.dsh

    ('Qoder IDE', '~/.qoder/skills', 'core'),
    #   workbench: join(userHome, ".qoder", "skills")，另有项目级 <folder>/.qoder/skills
    ('QoderWork', '~/.qoderwork/skills', 'core'),
    #   constants: join(homedir(), ".qoderwork", "skills")，用户级唯一根

    ('Antigravity', '~/.gemini/config/skills', 'core'),
    #   技能逻辑在原生 bin/language_server（不在 Electron 壳里）：
    #   "~/.gemini/config/skills/<name>/" 加可配置 skills_paths / extra_skills_paths。
    #   Gemini.app 本身没有默认技能目录（只认用户自选文件夹与内置插件）。

    ('CodeBuddy CLI', '~/.codebuddy/skills', 'extra'),
    #   WorkBuddy 的监视列表直接包含 ~/.codebuddy/skills/
]

# Clients that keep their own files inside the skills root -> per-entry symlinks.
ENTRY_TARGETS = [
    ('WorkBuddy', '~/.workbuddy/skills', 'extra'),
    #   .skill-list-cache.json 的 filePath 即 ~/.workbuddy/skills/<name>/SKILL.md；
    #   目录内另有 WorkBuddy 自写的 .*_migration.json，必须保留

    ('Kimi Desktop', '~/Library/Application Support/kimi-desktop/daimon-share/daimon/skills', 'extra'),
    #   运行时 config.toml: extra_skill_dirs = [".../daimon-share/daimon/skills"]；
    #   该目录含 15 个内置技能与 .daimon-managed-builtin-skills.json，只能逐条目挂载

    ('Kimi Code CLI', '~/.kimi-code/skills', 'extra'),
    #   ~/.kimi 的 390 个技能于 2026-10-14 迁入此处；目录内有 .system/（CLI 自带系统技能）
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