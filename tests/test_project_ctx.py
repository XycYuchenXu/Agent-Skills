"""Test project_ctx.py only inside disposable directories."""
import json
import os
from datetime import date, timedelta
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'scripts' / 'project_ctx.py'
sys.path.insert(0, str(ROOT / 'scripts'))
import project_ctx  # noqa: E402


def write(path, text=''):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding='utf-8')


def run(*args, cwd=None):
    return subprocess.run([sys.executable, str(SCRIPT), *args], cwd=cwd,
                          capture_output=True, text=True)


class ProjectContext(unittest.TestCase):
    def test_nested_workspace_detection_and_resolution(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            write(root / 'README.md', '# Workspace\n')
            write(root / 'main-paper' / 'README.md', '# Main\n')
            write(root / 'main-paper' / 'Makefile', 'all:\n')
            rig = root / 'relation-induced-geometry'
            write(rig / 'README.md', '# Program\n')
            write(rig / 'scripts' / 'README.md', '# Scripts\n')
            write(rig / 'results' / 'profile-geometry' / 'out.txt', 'ok\n')
            write(rig / 'archive' / 'profile-geometry' / 'README.md', '# Old\n')
            write(rig / 'archive' / 'profile-geometry' / 'notes' / 'old.md', 'old\n')
            write(rig / 'profile-geometry' / 'README.md', '# A\n')
            write(rig / 'profile-geometry' / 'notes' / 'definition.md', 'def\n')
            write(rig / 'profile-geometry' / 'scripts' / 'probe.R', 'x <- 1\n')
            write(rig / 'propagation-skeleton' / 'README.md', '# B\n')
            write(rig / 'propagation-skeleton' / 'notes' / 'plan.md', 'plan\n')

            p = run('ensure', '--cwd', str(rig / 'profile-geometry' / 'notes'), '--json')
            self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
            result = json.loads(p.stdout)
            self.assertEqual(Path(result['workspace_root']), root)
            self.assertEqual(result['active_unit'], 'profile-geometry')
            self.assertEqual(result['parent_units'], ['relation-induced-geometry', '_workspace'])
            self.assertTrue((root / 'CLAUDE.md').is_symlink())
            self.assertEqual(os.readlink(root / 'CLAUDE.md'), 'AGENTS.md')
            self.assertEqual((root / 'CLAUDE.md').read_text(encoding='utf-8'),
                             (root / 'AGENTS.md').read_text(encoding='utf-8'))

            manifest = project_ctx.read_manifest(root)
            ids = {u['id'] for u in manifest['units']}
            self.assertEqual(ids, {'main-paper', 'relation-induced-geometry',
                                   'profile-geometry', 'propagation-skeleton'})
            by_id = {u['id']: u for u in manifest['units']}
            self.assertEqual(by_id['profile-geometry']['parent'], 'relation-induced-geometry')
            self.assertEqual(by_id['main-paper']['parent'], '_workspace')
            self.assertTrue((root / '.ai/state/profile-geometry/handoff.md').is_file())
            agents = (root / 'AGENTS.md').read_text(encoding='utf-8')
            self.assertIn('profile-geometry', agents)
            self.assertIn('project_ctx:managed:begin', agents)

            p = run('status', '--cwd', str(rig / 'scripts'), '--json')
            data = json.loads(p.stdout.splitlines()[-1] if not p.stdout.startswith('{') else p.stdout)
            self.assertEqual(data['active_unit'], 'relation-induced-geometry')

            # A unit can claim shared directories with globs.
            for unit in manifest['units']:
                if unit['id'] == 'profile-geometry':
                    unit['globs'] = ['relation-induced-geometry/results/profile-geometry/**']
            write(root / '.ai/workspace.toml', project_ctx.dump_manifest(manifest))
            p = run('status', '--cwd', str(rig / 'results/profile-geometry'), '--json')
            data = json.loads(p.stdout.splitlines()[-1] if not p.stdout.startswith('{') else p.stdout)
            self.assertEqual(data['active_unit'], 'profile-geometry')

            # Deep units work too.
            deep = rig / 'deep' / 'nested' / 'unit'
            write(deep / 'README.md', '# Deep\n')
            write(deep / 'notes' / 'a.md', 'a\n')
            p = run('ensure', '--cwd', str(deep))
            self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
            p = run('add-unit', '--cwd', str(root), '--path',
                    'relation-induced-geometry/deep/nested/unit', '--id', 'deep-unit')
            self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
            p = run('status', '--cwd', str(deep), '--json')
            data = json.loads(p.stdout.splitlines()[-1] if not p.stdout.startswith('{') else p.stdout)
            self.assertEqual(data['active_unit'], 'deep-unit')
            manifest = project_ctx.read_manifest(root)
            by_id = {u['id']: u for u in manifest['units']}
            self.assertEqual(by_id['deep-unit']['parent'], 'relation-induced-geometry')
            self.assertTrue((root / '.ai/state/deep-unit/handoff.md').is_file())
            agents = (root / 'AGENTS.md').read_text(encoding='utf-8')
            self.assertIn('deep-unit', agents)

    def test_projects_directory_layout(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            (root / '.git').mkdir()
            write(root / 'README.md', '# MTL\n')
            write(root / 'projects/chdp_applied/README.md', '# P1\n')
            write(root / 'projects/chdp_applied/pyproject.toml', '[project]\n')
            write(root / 'projects/neural_recovery/README.md', '# P2\n')
            write(root / 'projects/neural_recovery/Makefile', 'all:\n')
            p = run('ensure', '--cwd', str(root / 'projects/chdp_applied'), '--json')
            self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
            data = json.loads(p.stdout)
            self.assertEqual(data['active_unit'], 'chdp_applied')
            manifest = project_ctx.read_manifest(root)
            ids = {u['id'] for u in manifest['units']}
            self.assertEqual(ids, {'chdp_applied', 'neural_recovery'})
            self.assertTrue((root / '.ai/state/chdp_applied/handoff.md').is_file())

    def test_idempotent_and_preserves_existing(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            (root / '.git').mkdir()
            write(root / 'README.md', '# Simple\n')
            write(root / 'AGENTS.md', '# Hand written\n\nKeep me.\n')
            write(root / 'CLAUDE.md', 'personal instructions\n')
            write(root / '.ai/state/_workspace/handoff.md', 'existing handoff\n')
            p = run('ensure', '--cwd', str(root))
            self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
            self.assertEqual((root / 'AGENTS.md').read_text(encoding='utf-8'),
                             '# Hand written\n\nKeep me.\n')
            self.assertEqual((root / 'CLAUDE.md').read_text(encoding='utf-8'),
                             'personal instructions\n')
            self.assertEqual((root / '.ai/state/_workspace/handoff.md').read_text(encoding='utf-8'),
                             'existing handoff\n')
            before = {p.name: p.read_bytes() for p in root.rglob('*')
                      if p.is_file() and p.name != '.lock'}
            p = run('ensure', '--cwd', str(root))
            self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
            self.assertIn('created: none', p.stdout)
            after = {p.name: p.read_bytes() for p in root.rglob('*')
                     if p.is_file() and p.name != '.lock'}
            self.assertEqual(before, after)

    def test_legacy_state_migrated(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            (root / '.git').mkdir()
            write(root / 'README.md', '# Old\n')
            write(root / '.ai/state/handoff.md', 'old handoff\n')
            write(root / '.ai/state/decisions.md', 'old decisions\n')
            p = run('ensure', '--cwd', str(root))
            self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
            self.assertEqual((root / '.ai/state/_workspace/handoff.md').read_text(encoding='utf-8'),
                             'old handoff\n')
            self.assertEqual((root / '.ai/state/_workspace/decisions.md').read_text(encoding='utf-8'),
                             'old decisions\n')
            self.assertFalse((root / '.ai/state/handoff.md').exists())
            self.assertTrue((root / '.ai/state/_workspace/dead_ends.md').is_file())

    def test_legacy_unit_state_migrated_and_preserved(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            (root / '.git').mkdir()
            write(root / 'README.md', '# Workspace\n')
            write(root / 'proj/README.md', '# Project\n')
            write(root / 'proj/notes/a.md', 'a\n')
            write(root / 'proj/.ai/state/handoff.md', 'unit handoff\n')
            write(root / 'proj/.ai/state/decisions.md', 'unit decision\n')
            p = run('ensure', '--cwd', str(root))
            self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
            self.assertEqual((root / '.ai/state/proj/handoff.md').read_text(encoding='utf-8'),
                             'unit handoff\n')
            self.assertEqual((root / '.ai/state/proj/decisions.md').read_text(encoding='utf-8'),
                             'unit decision\n')
            self.assertFalse((root / 'proj/.ai').exists())

    def test_legacy_handoff_docs_migrate_and_are_removed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            (root / '.git').mkdir()
            write(root / 'README.md', '# Workspace\n')
            write(root / 'proj/README.md', '# Project\n')
            write(root / 'proj/notes/a.md', 'a\n')
            write(root / 'proj/.ai/state/decisions.md', 'decision log\n')
            write(root / 'proj/AGENT_HANDOFF.md',
                  '# Old handoff\n\n' + 'useful state\n' * 10)
            p = run('ensure', '--cwd', str(root))
            self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
            legacy = root / 'proj/AGENT_HANDOFF.md'
            handoff = root / '.ai/state/proj/handoff.md'
            self.assertFalse(legacy.exists())
            self.assertFalse(legacy.is_symlink())
            self.assertIn('useful state', handoff.read_text(encoding='utf-8'))
            self.assertEqual((root / '.ai/state/proj/decisions.md').read_text(encoding='utf-8'),
                             'decision log\n')
            self.assertFalse((root / 'proj/.ai').exists())
            self.assertFalse((root / '.ai/state/proj/handoff_details.md').exists())

            # Existing handoff content and the legacy doc are merged in place.
            merge_root = Path(tmp) / 'merge'
            merge_root.mkdir()
            (merge_root / '.git').mkdir()
            write(merge_root / 'README.md', '# Workspace\n')
            write(merge_root / 'proj/README.md', '# Project\n')
            write(merge_root / 'proj/notes/a.md', 'a\n')
            write(merge_root / '.ai/state/proj/handoff.md', 'curated summary\n')
            old_bytes = b'# Long handoff\n\xe4\xb8\xad\xe6\x96\x87\n'
            (merge_root / 'proj/HANDOFF.md').write_bytes(old_bytes)
            p = run('ensure', '--cwd', str(merge_root))
            self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
            handoff = merge_root / '.ai/state/proj/handoff.md'
            legacy = merge_root / 'proj/HANDOFF.md'
            merged = handoff.read_text(encoding='utf-8')
            self.assertIn('curated summary', merged)
            self.assertIn('Long handoff', merged)
            self.assertFalse(legacy.exists())
            self.assertFalse(legacy.is_symlink())
            self.assertFalse((merge_root / '.ai/state/proj/handoff_details.md').exists())

    def test_reconcile_adds_relocates_and_archives_units(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            (root / '.git').mkdir()
            write(root / 'README.md', '# Workspace\n')
            write(root / 'old/alpha/README.md', '# Alpha\n')
            write(root / 'old/alpha/notes/a.md', 'a\n')
            write(root / 'gone/README.md', '# Gone\n')
            write(root / 'gone/notes/a.md', 'a\n')
            p = run('ensure', '--cwd', str(root))
            self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
            write(root / '.ai/state/alpha/handoff.md', 'alpha memory\n')
            write(root / '.ai/state/gone/handoff.md', 'gone memory\n')

            (root / 'old/alpha').rename(root / 'alpha')
            (root / 'gone').rename(root / 'gone_moved')
            (root / 'gamma').mkdir()
            write(root / 'gamma/README.md', '# Gamma\n')
            write(root / 'gamma/scripts/run.R', 'x <- 1\n')

            p = run('ensure', '--cwd', str(root))
            self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
            manifest = project_ctx.read_manifest(root)
            by_id = {u['id']: u for u in manifest['units']}
            self.assertEqual(by_id['alpha']['path'], 'alpha')
            self.assertNotIn('gone', by_id)
            self.assertIn('gamma', by_id)
            self.assertEqual(by_id['gamma']['parent'], '_workspace')
            self.assertEqual((root / '.ai/state/alpha/handoff.md').read_text(encoding='utf-8'),
                             'alpha memory\n')
            self.assertFalse((root / '.ai/state/gone').exists())
            archived = root / '.ai/state/_archived/gone/handoff.md'
            self.assertTrue(archived.is_file())
            self.assertEqual(archived.read_text(encoding='utf-8'), 'gone memory\n')
            self.assertTrue((root / '.ai/state/gamma/handoff.md').is_file())
            agents = (root / 'AGENTS.md').read_text(encoding='utf-8')
            self.assertIn('gamma', agents)
            self.assertNotIn('gone/README', agents)

    def test_parent_workspace_claims_nested_git_repo(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            (root / '.git').mkdir()
            write(root / 'README.md', '# Parent\n')
            nested = root / 'nested-repo'
            (nested / '.git').mkdir(parents=True)
            write(nested / 'README.md', '# Nested\n')
            write(nested / 'notes/a.md', 'a\n')
            write(nested / '.ai/state/_workspace/handoff.md', 'nested memory\n')
            write(nested / '.ai/workspace.toml',
                  'version = 1\n\n[workspace]\nname = "nested-repo"\n')
            p = run('ensure', '--cwd', str(root))
            self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
            self.assertEqual((root / '.ai/state/nested-repo/handoff.md').read_text(encoding='utf-8'),
                             'nested memory\n')
            self.assertFalse((nested / '.ai/state').exists())
            p = run('status', '--cwd', str(nested / 'notes'), '--json')
            data = json.loads(p.stdout)
            self.assertEqual(Path(data['workspace_root']), root)
            self.assertEqual(data['active_unit'], 'nested-repo')

    def test_manifest_ignore_prevents_bogus_units(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            (root / '.git').mkdir()
            write(root / 'README.md', '# Workspace\n')
            write(root / 'alpha/README.md', '# Alpha\n')
            write(root / 'alpha/notes/a.md', 'a\n')
            write(root / 'background/README.md', '# Reference\n')
            write(root / 'background/scripts/run.R', 'x <- 1\n')
            manifest = project_ctx.build_manifest(root)
            self.assertEqual({u['id'] for u in manifest['units']}, {'alpha', 'background'})
            manifest['units'] = [u for u in manifest['units'] if u['id'] != 'background']
            manifest['workspace']['ignore'] = ['background']
            write(root / '.ai/workspace.toml', project_ctx.dump_manifest(manifest))
            p = run('ensure', '--cwd', str(root))
            self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
            self.assertTrue((root / '.ai/state/alpha/handoff.md').is_file())
            self.assertFalse((root / '.ai/state/background').exists())
            p = run('ensure', '--cwd', str(root))
            self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
            self.assertFalse((root / '.ai/state/background').exists())
            self.assertNotIn('background', (root / 'AGENTS.md').read_text(encoding='utf-8'))

    def test_log_retention_rules(self):
        today = date(2026, 12, 24)
        preamble = '# 决策\n\n（只追加。）\n\n'

        def make(date_text, label, pin=False):
            mark = ' [长期]' if pin else ''
            return '## %s%s %s\n\nbody %s\n\n' % (date_text, mark, label, label)

        old = preamble + ''.join(
            make((date(2026, 11, 1) + timedelta(days=i)).isoformat(), str(i), pin=(i == 0))
            for i in range(12))
        new, info = project_ctx.compact_log(old, today=today)
        self.assertEqual(info, {'total': 12, 'kept': 11, 'removed': 1})
        self.assertIn('body 0', new)
        self.assertNotIn('body 1\n', new)
        self.assertIn('body 11', new)
        self.assertTrue(new.startswith(preamble))

        week = preamble + ''.join(
            make((today - timedelta(days=i % 7)).isoformat(), 'w%d' % i)
            for i in range(12))
        new, info = project_ctx.compact_log(week, today=today)
        self.assertEqual(info, {'total': 12, 'kept': 12, 'removed': 0})

        burst = preamble + ''.join(make(today.isoformat(), 'b%d' % i, pin=(i == 0))
                                   for i in range(60))
        new, info = project_ctx.compact_log(burst, today=today)
        self.assertEqual(info['kept'], 51)
        self.assertIn('body b0', new)
        self.assertNotIn('body b1\n', new)
        self.assertIn('body b59', new)

        pinned_and_new = preamble + ''.join(
            make((date(2026, 11, 1) + timedelta(days=i)).isoformat(), 'p%d' % i, pin=True)
            for i in range(50)) + ''.join(
            make(today.isoformat(), 'n%d' % i) for i in range(10))
        new, info = project_ctx.compact_log(pinned_and_new, today=today)
        self.assertEqual(info, {'total': 60, 'kept': 60, 'removed': 0})
        self.assertIn('body n9', new)

        plain = ('# 决策\n\n2026-12-23 · old plain\n\n## 2026-12-24 [长期] pinned\n\n'
                 '## Undated legacy\n\nkeep me\n')
        entries = project_ctx.split_log_entries(plain)[1]
        self.assertEqual(len(entries), 3)
        self.assertEqual(entries[0]['date'], date(2026, 12, 23))
        self.assertTrue(entries[1]['pinned'])
        self.assertIsNone(entries[2]['date'])

    def test_prune_command_compacts_active_unit_logs(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            (root / '.git').mkdir()
            write(root / 'README.md', '# Workspace\n')
            write(root / 'proj/README.md', '# Project\n')
            write(root / 'proj/notes/a.md', 'a\n')
            p = run('ensure', '--cwd', str(root))
            self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
            today = date.today()
            entries = ''.join(
                '## %s%s %02d\n\nbody\n\n' % (
                    (today - timedelta(days=30 + i)).isoformat(),
                    ' [长期]' if i == 0 else '', i)
                for i in range(12))
            write(root / '.ai/state/proj/decisions.md', '# 决策\n\n' + entries)
            p = run('prune', '--cwd', str(root / 'proj'), '--dry-run')
            self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
            self.assertIn('would prune:', p.stdout)
            self.assertEqual((root / '.ai/state/proj/decisions.md').read_text(encoding='utf-8'),
                             '# 决策\n\n' + entries)
            p = run('prune', '--cwd', str(root / 'proj'))
            self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
            self.assertIn('pruned:', p.stdout)
            text = (root / '.ai/state/proj/decisions.md').read_text(encoding='utf-8')
            self.assertIn(' 00\n', text)
            self.assertNotIn(' 01\n', text)
            self.assertIn(' 11\n', text)

    def test_skip_non_project(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = run('ensure', '--cwd', tmp)
            self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
            self.assertIn('skip:', p.stdout)
            self.assertFalse((Path(tmp) / '.ai').exists())

    def test_manifest_roundtrip(self):
        data = {
            'version': 1,
            'workspace': {'name': '中文 工作区'},
            'units': [
                {'id': 'a', 'path': "带 空格/子目录", 'parent': '_workspace',
                 'globs': ['x/**', 'y/*.py']},
                {'id': 'b', 'path': 'b', 'parent': 'a'},
            ],
        }
        text = project_ctx.dump_manifest(data)
        parsed = project_ctx.parse_manifest(text)
        by_id = {u['id']: u for u in parsed['units']}
        self.assertEqual(parsed['workspace']['name'], '中文 工作区')
        self.assertEqual(by_id['a']['path'], "带 空格/子目录")
        self.assertEqual(by_id['a']['globs'], ['x/**', 'y/*.py'])
        self.assertEqual(by_id['b']['parent'], 'a')

    def test_dry_run_creates_nothing(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            (root / '.git').mkdir()
            write(root / 'README.md', '# Simple\n')
            p = run('ensure', '--cwd', str(root), '--dry-run')
            self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
            self.assertFalse((root / '.ai').exists())
            self.assertFalse((root / 'AGENTS.md').exists())


if __name__ == '__main__':
    unittest.main()
