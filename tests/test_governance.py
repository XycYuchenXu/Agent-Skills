"""Exercise maintenance commands only against disposable roots."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
import yaml

ROOT = Path(__file__).resolve().parents[1]
BUILD = 'rebuild_all_skills_and_index'
LINK = 'link_all_agents'
RULES = 'link_global_rules'
VERIFY = 'verify_skills'


class ChildLookup(unittest.TestCase):
    def test_unnamed_requests(self):
        for prompt, expected in [
            ('请画一张桑基图', 'diagrams-as-code/SKILL.md -> references/diagrams/sankey.md'),
            ('TWFE为什么出现负权重', 'causal-inference-mixtape/SKILL.md -> references/staggered-did.md'),
            ('如何用cuDF提速', 'parallel-computing/SKILL.md -> references/optimize-for-gpu/references/cudf.md'),
            ('帮我画技术路线图', 'nsfc-write/SKILL.md -> references/nsfc-figure/guide.md'),
            ('报告排练超时怎么办', 'talk-decks/SKILL.md -> assets/timing_guidelines.md'),
            ('用三重差分', 'causal-inference-mixtape/SKILL.md -> references/did-analysis/references/did-reference.md'),
            ('整理文献矩阵', 'deep-research/SKILL.md -> templates/literature_matrix_template.md'),
            ('useEffect 依赖有问题', 'code-review/SKILL.md -> checklist.md'),
            ('扫描版论文怎么读', 'nature-reader/SKILL.md -> static/fragments/source/scanned-pdf.md'),
            ('Gelman-Rubin', 'pymc/SKILL.md -> references/sampling_inference.md'),
        ]:
            with self.subTest(prompt=prompt):
                result = subprocess.check_output(
                    [sys.executable, str(ROOT / 'scripts/discovery.py'), '--find', prompt], text=True)
                self.assertEqual(result.splitlines()[0], expected)


class Governance(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.home = self.root / 'home'
        self.home.mkdir()
        shutil.copytree(ROOT / 'scripts', self.root / 'scripts')
        shutil.copytree(ROOT / 'templates', self.root / 'templates')
        (self.root / 'docs').mkdir()
        self.skill = self.root / 'categories' / '01_X' / 'demo'
        self.skill.mkdir(parents=True)
        self.md = self.skill / 'SKILL.md'
        self.md.write_text('---\nname: demo\ndescription: A local example skill for testing\n---\n')
        self.pool = self.root / 'all_skills'
        self.call(BUILD)

    def call(self, script, *args, fails=False):
        p = subprocess.run([sys.executable, str(self.root / 'scripts' / (script + '.py')), *args],
                           cwd=self.root, env=dict(os.environ, HOME=str(self.home),
                           PYTHONDONTWRITEBYTECODE='1',
                           PYTHONPATH=str(Path(yaml.__file__).resolve().parents[1])),
                           capture_output=True, text=True)
        self.assertEqual(p.returncode != 0, fails, p.stdout + p.stderr)
        return p.stdout + p.stderr

    def snapshot(self):
        return {str(p): (p.lstat().st_mtime_ns, os.readlink(p) if p.is_symlink() else
                         p.read_bytes() if p.is_file() else None)
                for p in self.root.rglob('*')}

    def test_check_is_read_only(self):
        state = self.snapshot()
        self.call(LINK, '--dry-run', '--purge-dangling')
        self.call(RULES, '--check', fails=True)
        self.call(RULES, '--dry-run')
        self.assertEqual(self.snapshot(), state)

    def test_native_collision_does_not_mask_missing_source(self):
        index = self.root / 'docs' / 'SKILLS_INDEX.md'
        original = index.read_bytes()
        native = self.pool / '.system' / 'demo'
        shutil.copytree(self.skill, native)
        self.call(LINK, '--dry-run')
        self.assertTrue((self.pool / 'demo').is_symlink())
        (self.pool / 'demo').unlink()
        self.assertIn('missing', self.call(VERIFY, fails=True))
        self.call(BUILD)
        self.assertEqual(original, index.read_bytes())
        self.assertIn('native names', self.call(VERIFY))
        self.assertEqual(self.md.read_bytes(), (native / 'SKILL.md').read_bytes())

    def test_conflicts(self):
        link = self.pool / 'demo'
        link.unlink()
        link.symlink_to('demo')
        self.call(VERIFY, fails=True)
        self.call(BUILD, fails=True)
        self.assertEqual(os.readlink(link), 'demo')
        link.unlink()
        link.mkdir()
        self.call(BUILD, fails=True)
        self.assertTrue(link.is_dir())

    def test_missing_resource(self):
        self.md.write_text(self.md.read_text() + 'See [guide](references/guide.md#example).')
        self.assertIn('references/guide.md', self.call(VERIFY, fails=True))
        (self.skill / 'references').mkdir()
        (self.skill / 'references/guide.md').write_text('# Example')
        self.call(VERIFY)

    def test_discovery_routes_and_full_scope(self):
        (self.root / 'tests').mkdir()
        routes = self.root / 'tests/child_routes.tsv'
        routes.write_text('')
        (self.root / 'tests/discovery.tsv').write_text('demo\t任务词\n')
        detail = '示例' * 100 + '任务词'
        self.md.write_text(self.md.read_text().replace('A local', '任务词 A local') +
                           '# Demo\n\n**适用范围** ' + detail + '\n')
        self.call(BUILD)
        self.assertIn(detail, (self.root / 'docs/SKILLS_INDEX.md').read_text())
        self.call('discovery')
        self.md.write_text(self.md.read_text().replace('任务词 A', 'A'))
        self.assertIn('missing task phrase', self.call('discovery', fails=True))
        self.md.write_text(self.md.read_text().replace('A local', '任务词 A local'))
        ref = self.skill / 'references/topic.md'
        ref.parent.mkdir()
        ref.write_text('# Topic')
        self.assertIn('reading condition', self.call('discovery', fails=True))
        routes.write_text('demo\t细节词\treferences/topic.md\n')
        self.md.write_text(self.md.read_text() + '[topics](REFERENCE_INDEX.md)\n'
                           '[细节词](references/topic.md)')
        self.assertIn('missing from parent', self.call('discovery', fails=True))
        self.md.write_text(self.md.read_text().replace('任务词 A', '任务词 细节词 A'))
        self.assertIn('demo/SKILL.md -> references/topic.md',
                      self.call('discovery', '--find', '只说细节词'))
        self.call('discovery', '--write')
        self.call('discovery')
        ref.write_text('# Changed')
        self.assertIn('stale', self.call('discovery', fails=True))

    def test_directory_budget(self):
        for i in range(18):
            folder = self.skill.parent / f'example-{i}'
            folder.mkdir()
            (folder / 'SKILL.md').write_text(
                f'---\nname: example-{i}\ndescription: ' + '词' * 200 + '\n---\n')
        self.call(BUILD)
        self.assertIn('directory bytes', self.call(VERIFY, fails=True))

    def test_duplicate_keys_and_sources(self):
        self.md.write_text(self.md.read_text().replace('name: demo', 'name: demo\nmetadata: {a: 1, a: 2}'))
        self.assertIn('重复键', self.call(VERIFY, fails=True))
        shutil.copytree(self.skill, self.root / 'categories' / '02_Y' / 'demo')
        self.assertIn('Duplicate source', self.call(BUILD, fails=True))

    def test_client_files_and_idempotence(self):
        claude = self.home / '.claude' / 'CLAUDE.md'
        claude.parent.mkdir()
        claude.write_text('personal')
        self.call(RULES)
        self.call(RULES, '--check')
        self.assertTrue(claude.read_text().startswith('personal\n@'))
        self.call(LINK)
        work = self.home / '.workbuddy' / 'skills'
        (work / 'third').symlink_to('missing')
        (work / 'old').symlink_to(self.pool / 'old')
        self.call(LINK, '--purge-dangling')
        self.assertTrue((work / 'third').is_symlink())
        self.assertFalse((work / 'old').is_symlink())
        qwenwork = self.home / '.qwenworkcn' / 'skills'
        self.assertTrue((qwenwork / 'demo').is_symlink())
        state = self.snapshot()
        self.call(LINK)
        self.call(RULES)
        self.assertEqual(state, self.snapshot())

    def test_existing_shared_directory(self):
        root = self.home / '.agents' / 'skills'
        root.mkdir(parents=True)
        (root / 'personal').mkdir()
        (root / 'demo').mkdir()
        state = self.snapshot()
        args = ('--target', 'shared', '--target', 'claude')
        self.call(LINK, *args, fails=True)
        self.assertEqual(state, self.snapshot())
        (root / 'demo').rmdir()
        self.call(LINK, *args)
        self.assertTrue((root / 'personal').is_dir())
        self.assertFalse(root.is_symlink())
        self.assertEqual((root / 'demo').resolve(), self.skill)
        self.assertEqual((self.home / '.claude/skills').resolve(), self.pool)
        self.assertFalse((self.home / '.workbuddy').exists())
        self.assertFalse((self.home / '.qwenworkcn').exists())
        self.assertIn('0 changes', self.call(LINK, *args))

    def test_unknown_content(self):
        folder = self.home / '.agents'
        folder.mkdir()
        (folder / 'skills').write_text('unmanaged')
        state = self.snapshot()
        self.call(LINK, fails=True)
        self.assertEqual(state, self.snapshot())

    def test_figure_labels(self):
        script = next(ROOT.glob('categories/**/submission-audit/scripts/check_figure_refs.py'))
        sample = self.root / 'sample.md'
        sample.write_text('Figure 2a and Fig. 2b. Supplementary Figure 1A-C. Config. 9')
        report = subprocess.check_output([sys.executable, str(script), str(sample)], text=True)
        self.assertIn('Fig. 2: mentions=2, whole_figure_refs=0, panels=a,b', report)
        self.assertIn('Supplementary Fig. 1: mentions=1, whole_figure_refs=0, panels=a,b,c', report)
        self.assertNotIn('Fig. 9', report)
