"""Exercise local prompt preparation and optional remote paths without network calls."""
import io
import json
import os
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from unittest.mock import Mock, patch

ROOT = Path(__file__).resolve().parents[1]
VISUALS = next(ROOT.glob('categories/*/ai-visual-assets/scripts'))
CONVERT = next(ROOT.glob('categories/*/document-to-markdown/scripts/convert_with_ai.py'))
REVIEW = next(ROOT.glob('categories/*/paper-spine/scripts/structured_review.py'))


class PromptTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.output = self.root / 'existing.png'
        self.output.write_bytes(b'existing native output')

    def test_visual_commands_require_opt_in(self):
        # Simulate the optional requests dependency and a configured credential.
        (self.root / 'requests.py').write_text('def post(*a, **kw): raise AssertionError()\n')
        scripts = list(VISUALS.glob('generate*.py'))
        self.assertEqual(len(scripts), 6)
        for script in scripts:
            with self.subTest(script=script.name):
                cmd = [sys.executable, str(script), 'diagram', '-o', str(self.output)]
                result = subprocess.run(cmd, capture_output=True, text=True, cwd=self.root,
                                        env=dict(os.environ, PYTHONPATH=str(self.root),
                                                 OPENROUTER_API_KEY='placeholder'))
                self.assertEqual(result.returncode, 2, result.stderr)
                self.assertIn('--allow-remote', result.stderr)
                self.assertEqual(self.output.read_bytes(), b'existing native output')

    def test_authorized_wrapper_forwards_once(self):
        for script in ['generate_schematic.py', 'generate_slide_image.py']:
            p = VISUALS / script
            args = [str(p), 'diagram', '-o', str(self.root / 'new.png'), '--allow-remote']
            with patch.object(sys, 'argv', args), patch.dict(os.environ, OPENROUTER_API_KEY='placeholder'), \
                    patch('subprocess.run', return_value=Mock(returncode=0)) as launch:
                with self.assertRaises(SystemExit) as done:
                    runpy.run_path(str(p), run_name='__main__')
                self.assertEqual(done.exception.code, 0)
                launch.assert_called_once()
                cmd = launch.call_args.args[0]
                self.assertEqual(cmd.count('--allow-remote'), 1)
                self.assertNotIn('placeholder', cmd)

    def test_conversion(self):
        convert = runpy.run_path(str(CONVERT))['convert_with_ai']
        target = self.root / 'result.md'
        args = (self.output, target, 'placeholder')
        md, api = Mock(), Mock()
        md.MarkItDown.return_value.convert.return_value = Mock(title='Sample', text_content='text')
        with patch.dict(sys.modules, markitdown=md, openai=api), redirect_stdout(io.StringIO()):
            with self.assertRaises(PermissionError):
                convert(*args)
            with patch.object(sys, 'argv', [str(CONVERT), str(self.output), str(target)]), \
                    redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as denied:
                runpy.run_path(str(CONVERT), run_name='__main__')
            self.assertEqual(denied.exception.code, 2)
            api.OpenAI.assert_not_called()
            self.assertFalse(target.exists())
            self.assertTrue(convert(*args, prompt_type='scientific', allow_remote=True))
            api.OpenAI.assert_called_once()
            prompt = md.MarkItDown.call_args.kwargs['llm_prompt']
            self.assertIn('[unclear]', prompt)
            self.assertIn('Interpretation', prompt)
            self.assertIn('text', target.read_text())

    def test_review_prompts_are_not_receipts(self):
        paper = self.root / 'paper.md'
        paper.write_text('A short test manuscript.')
        result = json.loads(subprocess.check_output(
            [sys.executable, str(REVIEW), str(self.root), '--dispatch',
             '--manuscript', str(paper), '--json'], cwd=self.root))
        self.assertEqual(result['status'], 'prompts_prepared')
        self.assertFalse(result['reviewers_launched'])
        self.assertTrue(result['files'])
        for name in result['files']:
            self.assertIn('Mark missing fields unavailable', (self.root / name).read_text())
        methods = (self.root / 'review_prompts/methods_reviewer.md').read_text()
        self.assertIn('provider_failure', methods)
        self.assertIn('no_hit', methods)
        self.assertFalse((self.root / 'evidence_review.json').exists())
