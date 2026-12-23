#!/usr/bin/env python3
"""Universal Agent Skills symlink manager.

Two mounting modes:

  dir      Mount an absent <root> using a single symlink to all_skills. Zero redundancy;
           use it when the client treats <root> as a pure skill directory.
  entries  Create one symlink per skill inside <root>, leaving every file the
           client keeps there untouched. Use it when the client stores its own
           state or bundled skills next to user skills (WorkBuddy writes
           .*_migration.json markers there; QwenWork keeps bundled skills and
           .dws-skill-state.json there; Kimi Code keeps a real .system/).

Usage:
  python3 link_all_agents.py [--target shared] [--dry-run] [--purge-dangling]
"""
import argparse
import os
import sys
from pathlib import Path
sys.dont_write_bytecode = True
from normalize_discovery import POOL, sources, conflicts

# Stable CLI names, independent of display labels.
TARGETS = {
    'shared': 'Shared agents root', 'claude': 'Claude Code',
    'qoder': 'Qoder IDE', 'qoderwork': 'QoderWork',
    'antigravity': 'Antigravity', 'workbuddy': 'WorkBuddy',
    'qwenwork': 'QwenWork',
}

DIR_TARGETS = [
    # 规则一：能在客户端代码里找到扫描证据才挂（核查记录见 docs/MOUNTS.md，2026-12-10）。
    # 规则二：客户端自己就读共享根 ~/.agents/skills 的，不再额外挂它的自有目录，
    #         避免同一技能在客户端里出现两份；这些客户端只在下表注释与 docs/MOUNTS.md 里登记。
    ('Shared agents root', '~/.agents/skills'),
    #   user 级共享根，已覆盖：OpenAI Codex（scan "$HOME/.agents/skills" user）、
    #   DeepSeek Harness（roots() 的 user-agents）、Kimi（agent-core USER_GENERIC_DIRS）。
    #   因此 ~/.codex/skills、~/.dsh/skills、Kimi 的 daimon-share/daimon/skills 与
    #   ~/.kimi-code/skills 都不再单独挂载。

    ('Claude Code', '~/.claude/skills'),
    #   Claude.app: join(homedir(), ".claude", "skills")；项目级 <proj>/.claude/skills。
    #   Claude 不读 .agents，必须单独挂。

    ('Qoder IDE', '~/.qoder/skills'),
    #   workbench: join(userHome, ".qoder", "skills")；项目级 <folder>/.qoder/skills。
    #   Qoder 对 .agents 只在项目级生效，user 级自有根仍需挂。

    ('QoderWork', '~/.qoderwork/skills'),
    #   constants: join(homedir(), ".qoderwork", "skills")；用户级唯一根，不读 .agents。

    ('Antigravity', '~/.gemini/config/skills'),
    #   原生 language_server: "~/.gemini/config/skills/<name>/" 加 skills_paths 配置；
    #   它对 .agents 只在 workspace 级生效，user 级要单独挂。
    #   注意 Gemini.app 本身没有默认技能目录（只认用户自选文件夹与内置插件）。
]

# Clients that keep their own files inside the skills root -> per-entry symlinks.
ENTRY_TARGETS = [
    ('WorkBuddy', '~/.workbuddy/skills'),
    #   .skill-list-cache.json 的 filePath 全在 ~/.workbuddy/skills/<name>/SKILL.md
    #   （397 条），没有任何 .agents 来源 —— 它不读共享根，必须单独挂；
    #   目录内另有 WorkBuddy 自写的 .*_migration.json，只能逐条目建链。

    ('QwenWork', '~/.qwenworkcn/skills'),
    #   QwenWorkCN 2.8.1（2026-12-23 复核，docs/MOUNTS.md §8）：
    #   getManagedSkillsDir() -> ~/.qwenworkcn/skills，skills.list 日志确认扫描此目录；
    #   isDirEntry() 对目录软链 fs.stat 跟随，逐条目软链可被识别。
    #   目录内另有内置技能、dingtalk-* 与 .dws-skill-state.json/.temp，只能逐条目建链。
]


def plan(purge, selected):
    skills = sources()
    blocked = conflicts(skills)
    missing = [name for name in skills if not (POOL / name).is_symlink()]
    if blocked or missing:
        raise SystemExit(f"Rebuild or reconcile pool first: {blocked + missing}")
    for label, raw in DIR_TARGETS + ENTRY_TARGETS:
        if label not in selected:
            continue
        root = Path(raw).expanduser()
        # Leave client-owned directories intact, even if initially empty.
        if (label, raw) in DIR_TARGETS and (root.is_symlink() or not root.exists()):
            yield label, root, POOL
            continue
        if root.is_symlink() or (root.exists() and not root.is_dir()):
            raise SystemExit(f"Expected a client-owned directory: {raw}")
        for name in skills:
            yield label, root / name, POOL / name
        if purge and root.exists():
            for entry in sorted(root.iterdir()):
                if (not entry.name.startswith('.') and entry.is_symlink()
                        and os.readlink(entry) == str(POOL / entry.name)
                        and not entry.exists()):
                    yield label, entry, None


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--purge-dangling', action='store_true',
                    help='Remove only broken entries pointing to this pool by name')
    ap.add_argument('--target', action='append', choices=TARGETS,
                    help='Mount only this target (repeatable, default: all targets)')
    args = ap.parse_args()
    selected = {TARGETS[key] for key in args.target or TARGETS}
    changes, blocked = [], []
    for label, dst, src in plan(args.purge_dangling, selected):
        if src is not None and dst.is_symlink() and os.readlink(dst) == str(src):
            continue
        if src is not None and os.path.lexists(dst):
            blocked.append(dst)
            continue
        changes.append((dst, src))
        print(label, dst, '->', src or 'remove managed broken link')
    if blocked:
        raise SystemExit(f"Existing entries preserved, reconcile first: {blocked}")
    if not args.dry_run:
        for dst, src in changes:
            if src is None:
                if (dst.is_symlink() and os.readlink(dst) == str(POOL / dst.name)
                        and not dst.exists()):
                    dst.unlink()
            else:
                dst.parent.mkdir(parents=True, exist_ok=True)
                dst.symlink_to(src, target_is_directory=True)
    print(f"{len(selected)} targets, {len(changes)} changes"
          + (" (preview)" if args.dry_run else ""))


if __name__ == '__main__':
    main()
