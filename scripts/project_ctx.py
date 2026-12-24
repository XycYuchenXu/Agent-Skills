#!/usr/bin/env python3
"""Bootstrap and inspect shared cross-agent project context.

Layout (workspace root):
  .ai/workspace.toml        explicit units: id, path, parent, optional globs
  .ai/state/<unit>/{handoff,decisions,dead_ends}.md
  AGENTS.md                 root instructions with a managed routing table
  CLAUDE.md -> AGENTS.md    relative symlink, for Claude

Usage:
  python3 project_ctx.py ensure [--cwd PATH] [--dry-run] [--json]
  python3 project_ctx.py status [--cwd PATH] [--json]
  python3 project_ctx.py add-unit --path REL [--id ID] [--parent ID]
                                 [--glob PATTERN ...] [--cwd PATH] [--dry-run]
  python3 project_ctx.py prune [--cwd PATH] [--dry-run] [--json]

Only Python 3.9 standard library is used.
"""
import argparse
from datetime import date, timedelta
import fcntl
import fnmatch
import json
import os
import re
import sys
from pathlib import Path

MANIFEST = '.ai/workspace.toml'
LOCK = '.ai/.lock'
STATE = '.ai/state'
WORKSPACE_UNIT = '_workspace'
MANAGED_BEGIN = '<!-- project_ctx:managed:begin -->'
MANAGED_END = '<!-- project_ctx:managed:end -->'

HOME_SKIP = ('.agents', '.claude', '.codex', '.gemini', '.dsh', '.workbuddy',
             '.codebuddy', 'Library')
NON_UNIT_NAMES = {
    'archive', 'cache', 'data', 'results', 'figures', 'tables', 'output',
    'outputs', 'notes', 'scripts', 'src', 'code', 'tests', 'validation',
    'sources', 'experiments', 'reports', 'student_materials', 'manuscript',
    'shared', 'tmp', 'user tmp', 'node_modules', '.git', '.ai', '.venv',
    'venv', 'ridge_env', 'attachments', 'dist', 'build', 'target',
}
UNIT_DIR_SIGNALS = {
    'notes', 'manuscript', 'src', 'experiments', 'tests', 'scripts',
    'results', 'data', 'reports', 'student_materials', 'validation',
}
UNIT_FILE_SIGNALS = {
    'Makefile', 'pyproject.toml', 'package.json', 'DESCRIPTION', 'renv.lock',
    'Cargo.toml', 'go.mod', 'setup.py', 'requirements.txt', 'verify.py',
}
CODE_SUFFIXES = {'.r', '.py', '.jl', '.m', '.qmd', '.ipynb'}
PROJECT_MARKERS = UNIT_FILE_SIGNALS | {
    '.git', 'AGENTS.md', 'CLAUDE.md', 'setup.cfg', 'setup.py', 'README.md',
    'README', 'readme.md', 'Readme.md',
}


class ManifestError(Exception):
    pass


def q(value):
    return json.dumps(str(value), ensure_ascii=False)


def _strip_comment(line):
    out = []
    in_string = False
    escaped = False
    for ch in line:
        if in_string:
            out.append(ch)
            if escaped:
                escaped = False
            elif ch == '\\':
                escaped = True
            elif ch == '"':
                in_string = False
        elif ch == '"':
            in_string = True
            out.append(ch)
        elif ch == '#':
            break
        else:
            out.append(ch)
    return ''.join(out)


def parse_manifest(text):
    data = {'version': 1, 'workspace': {}, 'units': []}
    section = None
    for lineno, raw in enumerate(text.splitlines(), 1):
        line = _strip_comment(raw).strip()
        if not line:
            continue
        if line == '[[units]]':
            data['units'].append({})
            section = 'unit'
            continue
        if line == '[workspace]':
            section = 'workspace'
            continue
        if line.startswith('['):
            raise ManifestError('line %d: unsupported section %r' % (lineno, line))
        if '=' not in line:
            raise ManifestError('line %d: expected key = value' % lineno)
        key, raw_value = line.split('=', 1)
        key = key.strip()
        try:
            value = json.loads(raw_value.strip())
        except ValueError:
            raise ManifestError('line %d: only double-quoted strings, numbers, '
                                'booleans and arrays are supported' % lineno)
        if section == 'unit':
            if not data['units']:
                raise ManifestError('line %d: key outside [[units]]' % lineno)
            data['units'][-1][key] = value
        elif section == 'workspace':
            data['workspace'][key] = value
        else:
            data[key] = value
    for index, unit in enumerate(data['units'], 1):
        for key in ('id', 'path'):
            if not unit.get(key):
                raise ManifestError('unit %d is missing %r' % (index, key))
    return data


def dump_manifest(data):
    lines = ['version = %d' % data.get('version', 1), '', '[workspace]']
    workspace = data.get('workspace') or {}
    lines.append('name = %s' % q(workspace.get('name', '')))
    ignores = workspace.get('ignore') or []
    if ignores:
        lines.append('ignore = [%s]' % ', '.join(q(g) for g in ignores))
    lines.append('')
    for unit in sorted(data.get('units', []), key=lambda u: (u.get('path', ''), u.get('id', ''))):
        lines.append('[[units]]')
        lines.append('id = %s' % q(unit.get('id', '')))
        lines.append('path = %s' % q(unit.get('path', '')))
        if unit.get('parent'):
            lines.append('parent = %s' % q(unit['parent']))
        globs = unit.get('globs') or []
        if globs:
            lines.append('globs = [%s]' % ', '.join(q(g) for g in globs))
        for key in sorted(unit):
            if key in ('id', 'path', 'parent', 'globs'):
                continue
            value = unit[key]
            if isinstance(value, (str, int, float, bool)):
                lines.append('%s = %s' % (key, q(value) if isinstance(value, str) else json.dumps(value)))
        lines.append('')
    return '\n'.join(lines).rstrip() + '\n'


def read_manifest(root):
    path = root / MANIFEST
    if not path.is_file():
        return None
    return parse_manifest(path.read_text(encoding='utf-8'))


def unit_id_for(path, used):
    base = re.sub(r'[^\w.-]+', '-', path.name, flags=re.UNICODE).strip('-') or 'unit'
    if base not in used:
        return base
    slug = re.sub(r'[^\w.-]+', '-', path.as_posix(), flags=re.UNICODE).strip('-')
    candidate = slug
    n = 2
    while candidate in used:
        candidate = '%s-%d' % (slug, n)
        n += 1
    return candidate


def has_readme(path):
    try:
        return any(child.is_file() and child.name.lower() == 'readme.md'
                   for child in path.iterdir())
    except OSError:
        return False


def looks_like_unit(path):
    if path.name.startswith('.') or path.name in NON_UNIT_NAMES:
        return False
    if (path / '.git').exists() or (path / '.ai').is_dir():
        return True
    try:
        children = list(path.iterdir())
    except OSError:
        return False
    if not any(c.is_file() and c.name.lower() == 'readme.md' for c in children):
        return False
    for child in children:
        if child.is_dir() and child.name in UNIT_DIR_SIGNALS:
            return True
        if child.is_file() and child.name in UNIT_FILE_SIGNALS:
            return True
    for child in children:
        if child.is_file() and child.suffix.lower() in CODE_SUFFIXES:
            return True
    return False


def looks_like_project(path):
    for marker in PROJECT_MARKERS:
        if (path / marker).exists():
            return True
    return False


def looks_like_workspace(path):
    if not has_readme(path):
        return False
    count = 0
    try:
        children = list(path.iterdir())
    except OSError:
        return False
    for child in children:
        if child.is_dir() and looks_like_unit(child):
            count += 1
            if count >= 2:
                return True
    return False


def ancestors(start, stop_at_home=True):
    home = Path.home().resolve()
    out = []
    p = start.resolve()
    while True:
        out.append(p)
        if p.parent == p:
            break
        if stop_at_home and p == home:
            break
        p = p.parent
    return out


def is_skipped_location(start):
    home = Path.home().resolve()
    try:
        rel = start.resolve().relative_to(home)
    except ValueError:
        return False
    if rel == Path('.'):
        return True
    return bool(rel.parts) and rel.parts[0] in HOME_SKIP


def claiming_workspace_root(start, chain):
    for anc in chain:
        manifest = read_manifest(anc)
        if not manifest:
            continue
        rel = start.relative_to(anc).as_posix()
        for unit in manifest.get('units', []):
            unit_path = unit['path'].rstrip('/')
            if rel == unit_path or rel.startswith(unit_path + '/'):
                return anc
    return None


def find_workspace_root(start):
    start = Path(start).resolve()
    if is_skipped_location(start):
        return None, 'skipped location'
    chain = ancestors(start)
    claiming = claiming_workspace_root(start, chain)
    if claiming is not None:
        return claiming, 'marker'
    for anc in chain:
        if (anc / '.ai').is_dir() or (anc / 'AGENTS.md').is_file():
            return anc, 'marker'
    for anc in chain:
        if (anc / '.git').exists():
            return anc, 'git'
    candidates = [anc for anc in chain if anc.name and looks_like_workspace(anc)]
    if candidates:
        return candidates[-1], 'workspace'
    for anc in chain:
        if looks_like_project(anc):
            return anc, 'project'
    return None, 'no project marker'


def detect_unit_paths(root, max_depth=2, ignore=None):
    ignores = list(ignore or [])
    found = []
    stack = [(root, 0)]
    while stack:
        current, depth = stack.pop()
        try:
            entries = sorted(current.iterdir(), key=lambda p: p.name)
        except OSError:
            continue
        dirs = [e for e in entries if e.is_dir() and not e.is_symlink()]
        for entry in dirs:
            if entry.name.startswith('.') or entry.name in NON_UNIT_NAMES:
                continue
            rel = entry.relative_to(root)
            if len(rel.parts) > max_depth:
                continue
            if any(match_pattern(rel.as_posix(), item) >= 0 for item in ignores):
                continue
            if looks_like_unit(entry):
                found.append(rel.as_posix())
            stack.append((entry, depth + 1))
    return sorted(set(found))


def build_manifest(root, ignore=None):
    paths = detect_unit_paths(root, ignore=ignore)
    used = {WORKSPACE_UNIT}
    units = []
    path_to_id = {}
    for rel in paths:
        p = Path(rel)
        uid = unit_id_for(p, used)
        used.add(uid)
        path_to_id[rel] = uid
        units.append({'id': uid, 'path': rel, 'parent': WORKSPACE_UNIT})
    for unit in units:
        rel = unit['path']
        parents = [u['path'] for u in units
                   if u['path'] != rel and (rel == u['path'] or rel.startswith(u['path'] + '/'))]
        if parents:
            unit['parent'] = path_to_id[max(parents, key=len)]
    return {
        'version': 1,
        'workspace': {'name': root.name},
        'units': units,
    }


def match_pattern(rel, pattern):
    pat = pattern.strip().strip('/')
    if not pat or pat in ('.', '**'):
        return 0
    if pat.endswith('/**'):
        base = pat[:-3]
        return len(base) if (rel == base or rel.startswith(base + '/')) else -1
    if any(ch in pat for ch in '*?['):
        return len(re.sub(r'[*?\[\]]', '', pat)) if fnmatch.fnmatchcase(rel, pat) else -1
    return len(pat) if (rel == pat or rel.startswith(pat + '/')) else -1


def all_units(manifest):
    units = [{'id': WORKSPACE_UNIT, 'path': '.', 'parent': None}]
    units.extend(manifest.get('units', []))
    return units


def resolve_unit(manifest, root, cwd):
    try:
        rel = Path(cwd).resolve().relative_to(Path(root).resolve()).as_posix()
    except ValueError:
        rel = '.'
    best = None
    for unit in all_units(manifest):
        patterns = [unit['path']] + list(unit.get('globs') or [])
        for pattern in patterns:
            score = match_pattern(rel, pattern)
            if score < 0:
                continue
            key = (score, len(unit['path']))
            if best is None or key > best[0]:
                best = (key, unit)
    return best[1] if best else {'id': WORKSPACE_UNIT, 'path': '.', 'parent': None}


def parent_chain(manifest, unit):
    by_id = {u['id']: u for u in all_units(manifest)}
    chain = []
    seen = set()
    current = unit.get('parent')
    while current and current not in seen:
        seen.add(current)
        parent = by_id.get(current)
        if not parent:
            break
        chain.append(parent)
        current = parent.get('parent')
    return chain


def state_dir(root, unit_id):
    return root / STATE / unit_id


def relative_state(root, unit_id):
    return '.ai/state/%s/handoff.md' % unit_id


def routing_table(manifest):
    units = all_units(manifest)
    order = sorted(units, key=lambda u: (u['id'] != WORKSPACE_UNIT, u['path'], u['id']))
    lines = ['| unit | 路径 | parent | 状态入口 |', '| --- | --- | --- | --- |']
    for unit in order:
        parent = unit.get('parent') or '—'
        lines.append('| `%s` | `%s` | `%s` | `%s` |' % (
            unit['id'], unit['path'], parent, relative_state(None, unit['id'])))
    return '\n'.join(lines)


def root_agents_text(root, manifest):
    return (
        '# %s — Agent 工作区上下文\n\n'
        '> 由 `project_ctx.py` 初始化。通用读写与交接规则见全局 '
        '`~/.agents/AGENTS.md` §1、§3；本文件只提供子项目路由与工作区约定。\n\n'
        '## 子项目路由\n\n'
        '%s\n%s\n%s\n\n'
        '## 工作区约定\n\n'
        '（项目专属入口、编译命令、数据路径写在这里；不要重复全局协议。）\n'
    ) % (root.name, MANAGED_BEGIN, routing_table(manifest), MANAGED_END)


def replace_managed_block(text, table):
    begin = text.find(MANAGED_BEGIN)
    end = text.find(MANAGED_END)
    if begin < 0 or end < 0 or end < begin:
        return None
    return text[:begin + len(MANAGED_BEGIN)] + '\n' + table + '\n' + text[end:]


def print_line(*parts):
    print(' '.join(str(p) for p in parts))


LOG_DATE_RE = re.compile(r'^(?:#{1,2}\s+)?(\d{4}-\d{2}-\d{2})')


def _is_log_entry_start(line):
    stripped = line.strip()
    if stripped.startswith('## '):
        return True
    if stripped.startswith('# ') and LOG_DATE_RE.match(stripped):
        return True
    return bool(re.match(r'^\d{4}-\d{2}-\d{2}(?=$|\s|[^\w])', stripped))


def _log_entry_date(first_line):
    match = LOG_DATE_RE.match(first_line.strip())
    if not match:
        return None
    try:
        return date.fromisoformat(match.group(1))
    except ValueError:
        return None


def split_log_entries(text):
    lines = text.splitlines(keepends=True)
    starts = []
    in_fence = False
    for index, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith(('```', '~~~')):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if _is_log_entry_start(line):
            starts.append(index)
    if not starts:
        return text, []
    preamble = ''.join(lines[:starts[0]])
    entries = []
    for pos, start in enumerate(starts):
        end = starts[pos + 1] if pos + 1 < len(starts) else len(lines)
        first = lines[start].strip()
        entries.append({
            'text': ''.join(lines[start:end]),
            'date': _log_entry_date(first),
            'pinned': '[长期]' in first,
        })
    return preamble, entries


def compact_log(text, today=None, days=7, keep_entries=10, max_entries=50):
    preamble, entries = split_log_entries(text)
    if not entries:
        return text, {'total': 0, 'kept': 0, 'removed': 0}
    today = today or date.today()
    cutoff = today - timedelta(days=max(days - 1, 0))
    protected = {i for i, entry in enumerate(entries)
                 if entry['pinned'] or entry['date'] is None}
    recent = {i for i, entry in enumerate(entries)
              if entry['date'] is not None and entry['date'] >= cutoff}
    latest = set(range(max(0, len(entries) - keep_entries), len(entries)))
    keep = protected | recent | latest
    if len(keep) > max_entries:
        allowed = max(0, max_entries - len(protected))
        optional = sorted(i for i in keep if i not in protected)
        keep = protected | set(optional[-allowed:] if allowed else [])
    new_text = preamble + ''.join(entries[i]['text']
                                  for i in range(len(entries)) if i in keep)
    return new_text, {'total': len(entries), 'kept': len(keep),
                      'removed': len(entries) - len(keep)}


def is_state_stub(text):
    return len(text) < 400 and ('（尚无交接记录' in text or '（只追加' in text)


def find_legacy_handoff_docs(root):
    found = []
    stack = [root]
    while stack:
        current = stack.pop()
        try:
            entries = sorted(current.iterdir(), key=lambda p: p.name)
        except OSError:
            continue
        for entry in entries:
            if entry.is_symlink():
                continue
            if entry.is_dir():
                if entry.name.startswith('.') or entry.name in NON_UNIT_NAMES:
                    continue
                stack.append(entry)
            elif entry.is_file() and entry.name.lower() in ('agent_handoff.md', 'handoff.md'):
                found.append(entry)
    return sorted(found)


class Engine:
    def __init__(self, cwd, dry_run=False, quiet=False):
        self.start = Path(cwd).resolve()
        self.dry_run = dry_run
        self.quiet = quiet
        self.root, self.reason = find_workspace_root(self.start)
        self.actions = []
        self._lock_fh = None

    def say(self, *parts):
        if not self.quiet:
            print_line(*parts)

    def act(self, message, tag='create'):
        self.actions.append(message)
        if not self.dry_run:
            self.say('[%s]' % tag, message)

    def ensure_dir(self, path):
        if path.is_dir():
            return
        self.act(str(path))
        if not self.dry_run:
            path.mkdir(parents=True, exist_ok=True)

    def write_new(self, path, text):
        if path.exists():
            return
        self.act(str(path))
        if not self.dry_run:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding='utf-8')

    def lock(self):
        if self.dry_run:
            return
        (self.root / '.ai').mkdir(parents=True, exist_ok=True)
        self._lock_fh = open(self.root / LOCK, 'a')
        fcntl.flock(self._lock_fh, fcntl.LOCK_EX)

    def unlock(self):
        if self._lock_fh:
            fcntl.flock(self._lock_fh, fcntl.LOCK_UN)
            self._lock_fh.close()
            self._lock_fh = None

    def ensure_agents(self, manifest):
        path = self.root / 'AGENTS.md'
        if not path.exists():
            self.write_new(path, root_agents_text(self.root, manifest))
            return
        text = path.read_text(encoding='utf-8')
        new_text = replace_managed_block(text, routing_table(manifest))
        if new_text is not None and new_text != text:
            self.act('update managed routing table in %s' % path)
            if not self.dry_run:
                path.write_text(new_text, encoding='utf-8')

    def ensure_claude_link(self):
        link = self.root / 'CLAUDE.md'
        if link.is_symlink():
            if os.readlink(link) == 'AGENTS.md':
                return
            self.say('[warn] existing CLAUDE.md symlink preserved:', link)
            return
        if link.exists():
            self.say('[warn] existing CLAUDE.md preserved:', link)
            return
        self.act('%s -> AGENTS.md' % link)
        if not self.dry_run:
            os.symlink('AGENTS.md', link)

    def migrate_file(self, dest, src, label=None):
        text = src.read_text(encoding='utf-8')
        old = dest.read_text(encoding='utf-8') if dest.exists() else ''
        if not dest.exists() or is_state_stub(old):
            self.act('migrate %s -> %s' % (src, dest), 'migrate')
            if not self.dry_run:
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_text(text, encoding='utf-8')
        elif text.strip() and text.strip() not in old:
            combined = (old.rstrip() + '\n\n---\n\n<!-- migrated from %s -->\n\n' % (label or src)) + text
            self.act('append migrated text %s -> %s' % (src, dest), 'migrate')
            if not self.dry_run:
                dest.write_text(combined, encoding='utf-8')
        if not self.dry_run:
            src.unlink()

    def ensure_state(self, manifest):
        ids = [WORKSPACE_UNIT] + [u['id'] for u in manifest.get('units', [])]
        for uid in ids:
            d = state_dir(self.root, uid)
            self.ensure_dir(d)
            self.write_new(d / 'handoff.md',
                           '# %s 交接\n\n（尚无交接记录。最近一次工作结束时覆盖本文件，保持 40 行以内。）\n' % uid)
            self.write_new(d / 'decisions.md',
                           '# %s 决策\n\n（只追加。写清结论与理由；被推翻的旧决定标 superseded。）\n' % uid)
            self.write_new(d / 'dead_ends.md',
                           '# %s 失败尝试\n\n（只追加。记录失败的做法与原因，避免重试。）\n' % uid)

    def migrate_legacy_state(self, manifest):
        names = ('handoff.md', 'decisions.md', 'dead_ends.md')
        ws = state_dir(self.root, WORKSPACE_UNIT)
        for name in names:
            legacy = self.root / STATE / name
            if legacy.is_file():
                self.migrate_file(ws / name, legacy)
        for unit in manifest.get('units', []):
            unit_dir = self.root / unit['path']
            legacy_state = unit_dir / '.ai' / 'state'
            for base in (legacy_state, legacy_state / '_workspace'):
                for name in names:
                    legacy = base / name
                    if legacy.is_file():
                        self.migrate_file(state_dir(self.root, unit['id']) / name, legacy)
            for d in (legacy_state / '_workspace', legacy_state, unit_dir / '.ai'):
                if d.is_dir() and not any(d.iterdir()):
                    self.act('remove empty legacy dir %s' % d, 'migrate')
                    if not self.dry_run:
                        d.rmdir()

    def migrate_legacy_handoff_docs(self, manifest):
        for doc in find_legacy_handoff_docs(self.root):
            rel = doc.relative_to(self.root).as_posix()
            unit = resolve_unit(manifest, self.root, doc.parent)
            uid = unit['id']
            dest_dir = state_dir(self.root, uid)
            handoff = dest_dir / 'handoff.md'
            handoff_text = handoff.read_text(encoding='utf-8') if handoff.exists() else ''
            source_text = doc.read_text(encoding='utf-8')
            if not handoff.exists() or is_state_stub(handoff_text):
                self.act('migrate %s -> %s' % (doc, handoff), 'migrate')
                if not self.dry_run:
                    dest_dir.mkdir(parents=True, exist_ok=True)
                    handoff.write_bytes(doc.read_bytes())
            elif source_text.strip() and source_text.strip() not in handoff_text:
                combined = handoff_text.rstrip() + '\n\n---\n\n<!-- migrated from %s -->\n\n%s' % (
                    rel, source_text)
                self.act('merge %s -> %s' % (doc, handoff), 'migrate')
                if not self.dry_run:
                    handoff.write_text(combined, encoding='utf-8')
            self.act('remove legacy handoff doc %s' % doc, 'migrate')
            if not self.dry_run:
                doc.unlink()

    def reconcile_manifest(self, manifest):
        ignores = (manifest.get('workspace') or {}).get('ignore') or []
        detected = detect_unit_paths(self.root, ignore=ignores)
        units = list(manifest.get('units', []))
        claimed = {u['path'] for u in units}
        changed = False
        for unit in list(units):
            if (self.root / unit['path']).is_dir():
                continue
            old_base = Path(unit['path']).name
            matches = [p for p in detected
                       if p not in claimed and Path(p).name == old_base
                       and (self.root / p).is_dir()]
            if len(matches) == 1:
                old_path = unit['path']
                unit['path'] = matches[0]
                claimed.add(matches[0])
                self.act('relocate unit %s: %s -> %s' % (unit['id'], old_path, unit['path']), 'reconcile')
            else:
                src_state = state_dir(self.root, unit['id'])
                if src_state.is_dir():
                    archive_root = self.root / STATE / '_archived'
                    archived = archive_root / unit['id']
                    n = 2
                    while archived.exists():
                        archived = archive_root / ('%s-%d' % (unit['id'], n))
                        n += 1
                    self.act('archive missing unit %s: %s -> %s' % (unit['id'], src_state, archived),
                             'reconcile')
                    if not self.dry_run:
                        archive_root.mkdir(parents=True, exist_ok=True)
                        src_state.rename(archived)
                else:
                    self.act('drop missing unit %s (%s)' % (unit['id'], unit['path']), 'reconcile')
                units.remove(unit)
            changed = True
        used_ids = {u['id'] for u in units} | {WORKSPACE_UNIT}
        for rel in detected:
            if rel in claimed:
                continue
            uid = unit_id_for(Path(rel), used_ids)
            used_ids.add(uid)
            units.append({'id': uid, 'path': rel, 'parent': WORKSPACE_UNIT})
            claimed.add(rel)
            self.act('register unit %s (%s)' % (uid, rel), 'reconcile')
            changed = True
        path_to_id = {u['path']: u['id'] for u in units}
        for unit in units:
            parents = [o['path'] for o in units
                       if o['path'] != unit['path'] and unit['path'].startswith(o['path'] + '/')]
            parent = path_to_id[max(parents, key=len)] if parents else WORKSPACE_UNIT
            if unit.get('parent') != parent:
                unit['parent'] = parent
                self.act('set parent %s -> %s' % (unit['id'], parent), 'reconcile')
                changed = True
        if changed:
            manifest['units'] = sorted(units, key=lambda u: u['path'])
        return changed

    def ensure(self):
        if self.root is None:
            self.say('skip:', self.reason)
            return None
        if not looks_like_project(self.root):
            self.say('skip: no project marker in', self.root)
            return None
        self.lock()
        try:
            manifest = read_manifest(self.root)
            changed = False
            if manifest is None:
                manifest = build_manifest(self.root)
                changed = True
                self.act(str(self.root / MANIFEST), 'create')
            else:
                changed = self.reconcile_manifest(manifest)
            if changed and not self.dry_run:
                (self.root / MANIFEST).parent.mkdir(parents=True, exist_ok=True)
                (self.root / MANIFEST).write_text(dump_manifest(manifest), encoding='utf-8')
            self.ensure_state(manifest)
            self.migrate_legacy_state(manifest)
            self.migrate_legacy_handoff_docs(manifest)
            self.ensure_agents(manifest)
            self.ensure_claude_link()
            unit = resolve_unit(manifest, self.root, self.start)
            result = {
                'workspace_root': str(self.root),
                'root_source': self.reason,
                'active_unit': unit['id'],
                'active_unit_path': unit['path'],
                'state_file': str(self.root / STATE / unit['id'] / 'handoff.md'),
                'parent_units': [p['id'] for p in parent_chain(manifest, unit)],
                'created': self.actions,
                'dry_run': self.dry_run,
            }
            self.say('workspace:', self.root)
            self.say('active_unit:', unit['id'], '(' + unit['path'] + ')')
            if result['parent_units']:
                self.say('parent_units:', ', '.join(result['parent_units']))
            self.say('state:', result['state_file'])
            if self.actions:
                self.say(('planned:' if self.dry_run else 'created:'), len(self.actions))
            else:
                self.say('created: none')
            return result
        finally:
            self.unlock()


def cmd_ensure(args):
    engine = Engine(args.cwd, args.dry_run, quiet=args.json)
    result = engine.ensure()
    if isinstance(result, dict) and args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


def cmd_status(args):
    start = Path(args.cwd).resolve()
    root, reason = find_workspace_root(start)
    if root is None:
        print_line('skip:', reason)
        return 0
    manifest = read_manifest(root)
    result = {
        'workspace_root': str(root),
        'root_source': reason,
        'manifest': str(root / MANIFEST),
        'initialized': manifest is not None,
        'active_unit': None,
        'state_file': None,
    }
    if manifest is not None:
        unit = resolve_unit(manifest, root, start)
        result['active_unit'] = unit['id']
        result['active_unit_path'] = unit['path']
        result['state_file'] = str(root / STATE / unit['id'] / 'handoff.md')
        result['units'] = [u['id'] for u in manifest.get('units', [])]
        if not args.json:
            print_line('workspace:', root)
            print_line('active_unit:', unit['id'], '(' + unit['path'] + ')')
            print_line('state:', result['state_file'])
    else:
        if not args.json:
            print_line('workspace:', root)
            print_line('initialized: no (run ensure)')
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


def cmd_add_unit(args):
    cwd = Path(args.cwd).resolve()
    if is_skipped_location(cwd):
        print_line('skip: invalid location')
        return 1
    root, reason = find_workspace_root(cwd)
    if root is None:
        print_line('skip:', reason)
        return 1
    manifest = read_manifest(root)
    if manifest is None:
        print_line('error: workspace is not initialized; run ensure first')
        return 1
    rel = args.path.strip().strip('/')
    target = (root / rel).resolve()
    try:
        target_rel = target.relative_to(root.resolve()).as_posix()
    except ValueError:
        print_line('error: path escapes workspace root')
        return 1
    if not target.is_dir():
        print_line('error: not a directory:', target)
        return 1
    ids = {u['id'] for u in manifest['units']} | {WORKSPACE_UNIT}
    uid = args.id or unit_id_for(Path(target_rel), ids)
    if uid in ids:
        print_line('error: unit id already exists:', uid)
        return 1
    parent = args.parent
    if parent:
        if parent not in ids:
            print_line('error: unknown parent:', parent)
            return 1
    else:
        parents = [u for u in manifest['units']
                   if target_rel == u['path'] or target_rel.startswith(u['path'] + '/')]
        parent = max(parents, key=lambda u: len(u['path']))['id'] if parents else WORKSPACE_UNIT
    unit = {'id': uid, 'path': target_rel, 'parent': parent}
    if args.glob:
        unit['globs'] = list(args.glob)
    manifest['units'].append(unit)
    actions = []
    if args.dry_run:
        actions.append('add unit %s (%s) to %s' % (uid, target_rel, root / MANIFEST))
    else:
        (root / MANIFEST).write_text(dump_manifest(manifest), encoding='utf-8')
        agents = root / 'AGENTS.md'
        if agents.is_file():
            text = agents.read_text(encoding='utf-8')
            new_text = replace_managed_block(text, routing_table(manifest))
            if new_text is not None and new_text != text:
                agents.write_text(new_text, encoding='utf-8')
        d = state_dir(root, uid)
        d.mkdir(parents=True, exist_ok=True)
        for name, text in (
                ('handoff.md', '# %s 交接\n\n（尚无交接记录。最近一次工作结束时覆盖本文件，保持 40 行以内。）\n' % uid),
                ('decisions.md', '# %s 决策\n\n（只追加。写清结论与理由；被推翻的旧决定标 superseded。）\n' % uid),
                ('dead_ends.md', '# %s 失败尝试\n\n（只追加。记录失败的做法与原因，避免重试。）\n' % uid)):
            p = d / name
            if not p.exists():
                p.write_text(text, encoding='utf-8')
        actions.append('registered %s (%s) parent=%s' % (uid, target_rel, parent))
    print_line(('would register:' if args.dry_run else 'registered:'), uid, '(' + target_rel + ')', 'parent=' + parent)
    if args.dry_run:
        for a in actions:
            print_line('planned:', a)
    return 0


def cmd_prune(args):
    start = Path(args.cwd).resolve()
    root, reason = find_workspace_root(start)
    if root is None:
        print_line('skip:', reason)
        return 0
    manifest = read_manifest(root)
    if manifest is None:
        print_line('error: workspace is not initialized; run ensure first')
        return 1
    unit = resolve_unit(manifest, root, start)
    results = {}
    for name in ('decisions.md', 'dead_ends.md'):
        path = state_dir(root, unit['id']) / name
        if not path.is_file():
            continue
        old = path.read_text(encoding='utf-8')
        new, info = compact_log(old, days=args.days, keep_entries=args.keep,
                                max_entries=args.max)
        changed = new != old
        if changed and not args.dry_run:
            path.write_text(new, encoding='utf-8')
        results[name] = dict(info, changed=changed, path=str(path))
        if not args.json:
            action = ('would prune' if args.dry_run else 'pruned') if changed else 'unchanged'
            print_line('%s: %s (kept %d/%d, removed %d)' % (
                action, path, info['kept'], info['total'], info['removed']))
    if args.json:
        print(json.dumps({
            'workspace_root': str(root),
            'unit': unit['id'],
            'dry_run': args.dry_run,
            'results': results,
        }, ensure_ascii=False, indent=2))
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest='command')
    sub.required = True

    p = sub.add_parser('ensure', help='create missing shared context structure')
    p.add_argument('--cwd', default=os.getcwd())
    p.add_argument('--dry-run', action='store_true')
    p.add_argument('--json', action='store_true')
    p.set_defaults(func=cmd_ensure)

    p = sub.add_parser('status', help='show workspace and active unit')
    p.add_argument('--cwd', default=os.getcwd())
    p.add_argument('--json', action='store_true')
    p.set_defaults(func=cmd_status)

    p = sub.add_parser('add-unit', help='register an execution unit (lazy)')
    p.add_argument('--cwd', default=os.getcwd())
    p.add_argument('--path', required=True, help='path relative to workspace root')
    p.add_argument('--id')
    p.add_argument('--parent')
    p.add_argument('--glob', action='append', default=[])
    p.add_argument('--dry-run', action='store_true')
    p.set_defaults(func=cmd_add_unit)

    p = sub.add_parser('prune', help='compact decisions/dead_ends logs for active unit')
    p.add_argument('--cwd', default=os.getcwd())
    p.add_argument('--dry-run', action='store_true')
    p.add_argument('--json', action='store_true')
    p.add_argument('--days', type=int, default=7)
    p.add_argument('--keep', type=int, default=10)
    p.add_argument('--max', type=int, default=50)
    p.set_defaults(func=cmd_prune)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == '__main__':
    sys.exit(main())
