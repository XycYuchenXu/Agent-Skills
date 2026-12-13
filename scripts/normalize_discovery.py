#!/usr/bin/env python3
"""Read-only source and discovery inventory. Client-owned skills never filter sources."""
from pathlib import Path
import os
import sys

ROOT = Path(__file__).resolve().parent.parent
POOL = ROOT / 'all_skills'


def sources():
    result = {}
    for pattern in ('categories/*/*', 'meta/*'):
        for directory in sorted(ROOT.glob(pattern)):
            if directory.name.startswith('.') or not directory.is_dir():
                continue
            md = directory / 'SKILL.md'
            if directory.resolve() != directory or md.is_symlink() or not md.is_file():
                raise ValueError(f'Expected a local skill directory: {directory}')
            if directory.name in result:
                raise ValueError(f'Duplicate source: {directory.name}')
            result[directory.name] = directory
    if not result:
        raise ValueError('No skill sources found')
    return result


def target(source):
    return os.path.relpath(source, POOL)


def conflicts(skills):
    if POOL.is_symlink() or (POOL.exists() and not POOL.is_dir()):
        return [str(POOL)]
    return [p.name for p in sorted(POOL.iterdir()) if not p.name.startswith('.')
            and (p.name not in skills or not p.is_symlink()
                 or os.readlink(p) != target(skills[p.name]))] if POOL.exists() else []


def normalize():
    """Legacy command now reports collisions without changing any discovery entries."""
    import yaml
    found = set()
    for path in (POOL / '.system').glob('*/SKILL.md'):
        try:
            data = yaml.safe_load(path.read_text().split('---', 2)[1])
            found.add(data['name'])
        except (OSError, ValueError, IndexError, KeyError, TypeError, yaml.YAMLError):
            print(f"Warning: unreadable client entry {path}", file=sys.stderr)
    return found


if __name__ == '__main__':
    skills = sources()
    print('Native name collisions:', sorted(normalize().intersection(skills)))
    print('Pool conflicts:', conflicts(skills))
    print('Missing:', [name for name in skills if not (POOL / name).is_symlink()])
