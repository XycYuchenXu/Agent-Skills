"""Install from source without drawing on the maintainer's pool or home."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]


class FreshInstall(unittest.TestCase):
    def test_shared_install(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp).resolve()
            repo, home = base / 'Agent Skills', base / 'empty home'
            home.mkdir()
            for name in ('scripts', 'categories', 'meta'):
                shutil.copytree(ROOT / name, repo / name, symlinks=True)
            (repo / 'docs').mkdir()

            def call(script, *args):
                p = subprocess.run(
                    [sys.executable, str(repo / 'scripts' / (script + '.py')), *args],
                    cwd=base, capture_output=True, text=True,
                    env=dict(os.environ, HOME=str(home), PYTHONNOUSERSITE='1',
                             PYTHONPATH=str(Path(yaml.__file__).resolve().parents[1])))
                self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
                return p.stdout

            sources = {p.parent.name: p.resolve() for pattern in
                       ('categories/*/*/SKILL.md', 'meta/*/SKILL.md') for p in repo.glob(pattern)}
            self.assertIn('skill-library-architecture', sources)
            link = 'link_all_agents'
            for attempt in range(2):
                call('rebuild_all_skills_and_index')
                call('verify_skills')
                self.assertEqual((repo / 'docs/SKILLS_INDEX.md').read_bytes(),
                                 (ROOT / 'docs/SKILLS_INDEX.md').read_bytes())
                call(link, '--target', 'shared', '--dry-run')
                if not attempt:
                    self.assertFalse((home / '.agents').exists())
                result = call(link, '--target', 'shared')
                if attempt:
                    self.assertIn('0 changes', result)
                shared = home / '.agents/skills'
                self.assertEqual({p.parent.name: p.resolve()
                                  for p in shared.glob('*/SKILL.md')}, sources)
                self.assertFalse((home / '.agents/AGENTS.md').exists())
                self.assertEqual([p.name for p in home.glob('.*')], ['.agents'])
