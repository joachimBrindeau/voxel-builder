"""Exercise the editorial command through its public CLI and files."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

CLI = Path(__file__).with_name('editorial.py').resolve()


class Editorial(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.env = dict(os.environ, CLAUDE_BLOG_SCRIPTS_DIR=str(self.root / 'scripts'))
        self.skills = self.root / 'skills'
        self.skills.mkdir()
        self.args = ['--site', 'sample', '--model', 'ultra', '--skills', str(self.skills)]

    def cli(self, *args, code=0):
        result = subprocess.run([sys.executable, CLI, *args, *self.args], cwd=self.root,
                                capture_output=True, text=True, env=self.env)
        self.assertEqual(result.returncode, code, result.stderr + result.stdout)
        return json.loads(result.stdout)

    def test_routes_and_missing_skills(self):
        plan = self.cli('plan', code=1)
        names = [s['skill'] for s in plan['steps']]
        self.assertLess(names.index('seo-dataforseo'), names.index('blog-brief'))
        self.assertLess(names.index('blog-write'), names.index('blog-seo-check'))
        self.assertIn('blog-factcheck', plan['missing'])
        self.assertNotIn('blog-rewrite', names)
        rewrite = self.cli('plan', '--workflow', 'rewrite', code=1)
        self.assertIn('blog-rewrite', rewrite['missing'])
        glossary = self.cli('plan', '--workflow', 'glossary', code=1)
        self.assertIn('seo-content-brief', glossary['missing'])
        self.assertFalse(any(s.startswith('blog') for s in glossary['missing']))

    def setup_run(self):
        for step in self.cli('plan', code=1)['steps']:
            folder = self.skills / step['skill']
            folder.mkdir()
            (folder / 'SKILL.md').write_text(f"---\nname: {folder.name}\n---\nApply {folder.name}")
        refs = self.skills / 'site-content-humanizer/references'
        refs.mkdir()
        (refs / 'pipeline.md').write_text('Check receipts')
        self.args.extend(['--dir', 'run'])
        self.run_dir = self.root / 'run'
        self.run_dir.mkdir()
        (self.run_dir / 'input.json').write_text(json.dumps({'topic': 'Sharing files'}))

    def test_run_stops_and_resumes(self):
        self.setup_run()
        first = self.cli('run', code=1)
        self.assertEqual(first['next'], 'seo')
        request = json.loads((self.run_dir / 'next.json').read_text())
        self.assertIn('Apply seo', request['instructions'])
        result = self.run_dir / 'seo.json'
        result.write_text('{"executed":true}')
        self.assertEqual(self.cli('run', code=1)['next'], 'seo')
        result.write_text(json.dumps({'baseline': 'Two live pages', 'gaps': ['Missing examples']}))
        self.assertEqual(self.cli('run', code=1)['next'], 'seo-plan')
        result.write_text('{}')
        self.assertEqual(self.cli('run', code=1)['next'], 'seo')

    def test_site_defaults_precede_research(self):
        self.setup_run()
        self.args[1] = 'my-proof'
        source = self.run_dir / 'input.json'
        for topic in ['Que peut lire une IA connectée à une dataroom ?', 'DocuMap et les droits']:
            source.write_text(json.dumps({'topic': topic}))
            self.assertIsNone(self.cli('run', code=1)['next'])

    def test_reference_and_short_run(self):
        self.setup_run()
        seo = self.skills / 'seo'
        (seo / 'SKILL.md').write_text('---\nname: seo\n---\nRead [guide](references/start.md)')
        (seo / 'references').mkdir()
        (seo / 'references/start.md').write_text('Use real samples')
        self.cli('run', '--through', 'seo', code=1)
        request = json.loads((self.run_dir / 'next.json').read_text())
        self.assertIn('Use real samples', request['references'].values())
        (self.run_dir / 'seo.json').write_text('{"baseline":"live","gaps":["examples"]}')
        report = self.cli('run', '--through', 'seo')
        self.assertEqual([s['skill'] for s in report['steps']], ['seo'])
        self.assertEqual(self.cli('run', code=1)['next'], 'seo-plan')

    def test_runner_receives_instructions_and_stops_before_writing(self):
        self.setup_run()
        runner = self.root / 'runner'
        runner.write_text('''#!/usr/bin/env python3
import json, sys
from pathlib import Path
request = json.loads(Path(sys.argv[1]).read_text())
name = request['skill']
assert request['instructions'].endswith('Apply ' + name)
with open('calls', 'a') as log:
    print(name, file=log)
if name == 'seo':
    print(json.dumps({'baseline': 'Home', 'gaps': ['No examples']}))
else:
    print(json.dumps({'audience': 'Teams', 'roadmap': ['Guide'], 'blocked': True}))
''')
        runner.chmod(0o700)
        for _ in range(2):
            report = self.cli('run', '--runner', str(runner), code=1)
            self.assertEqual(report['next'], 'seo-plan')
            self.assertIn('blocked', report['error'])
        self.assertEqual((self.root / 'calls').read_text().splitlines(), ['seo', 'seo-plan', 'seo-plan'])
        self.args[1] = 'other'
        self.assertIn('scope', self.cli('run', code=1)['error'])

    def test_policy_model_and_final_preflight(self):
        self.setup_run()
        source = self.run_dir / 'input.json'
        packet = {'topic': 'AI assistant in the room', 'exclude': ['AI assistant'],
                  'competitors': ['rival.test']}
        source.write_text(json.dumps(packet))
        self.assertIn('excluded', self.cli('run', code=1)['error'])
        packet['topic'] = 'Project files'
        source.write_text(json.dumps(packet))
        steps = self.cli('plan')['steps']
        examples = dict(model='ultra', sources=['https://example.org/doc'],
                        queries=['files'], results=[{'url': 'https://rival.test'}],
                        claims=[{'url': 'https://example.org/doc', 'verified': True}],
                        receipts=[{'id': 42, 'runId': 'one', 'status': 'validated'}])
        for step in steps:
            name = step['skill']
            values = {k: examples.get(k, 'example') for k in step['requires']}
            output = self.run_dir / (name + '.json')
            if name == 'blog-write':
                jcode = self.root / 'jcode'
                jcode.write_text('''#!/usr/bin/env python3
import json, sys
assert '--json' in sys.argv and sys.argv[sys.argv.index('--model') + 1] == 'ultra'
print(json.dumps({'model':'other','text':json.dumps({'model':'ultra', 'title':'Files','body':'Text'})}))
''')
                jcode.chmod(0o700)
                self.env['PATH'] = str(self.root) + os.pathsep + self.env['PATH']
                self.assertIn('model mismatch', self.cli('run', '--jcode-writer', code=1)['error'])
                self.assertFalse(output.exists())
                output.write_text(json.dumps(dict(values, model='wrong')))
                self.assertIn('model', self.cli('run', code=1)['error'])
                output.write_text(json.dumps(dict(values, faq=[{'answer': 'https://news.rival.test/path'}])))
                self.assertIn('competitor', self.cli('run', code=1)['error'])
            if name == 'n8n-agents-official':
                values['model'] = 'openai/claude-opus-5-5'
                output.write_text(json.dumps(values))
                self.assertIn('model mismatch', self.cli('run', code=1)['error'])
                self.args.extend(['--humanizer-model', values['model']])
                self.assertEqual(self.cli('run', code=1)['next'], 'n8n-data-tables-official')
            if name == 'blog-analyze':
                break
            output.write_text(json.dumps(values))
        self.assertIn('draft', self.cli('run', code=1)['error'])
        draft_dir = self.run_dir / 'draft'
        draft_dir.mkdir()
        (draft_dir / 'guide.md').write_text('# Guide')
        helpers = self.root / 'scripts'
        helpers.mkdir()
        (helpers / 'analyze_blog.py').write_text('import json; print(json.dumps({"score": 82}))')
        check = helpers / 'blog_preflight.py'
        check.write_text("""import json, sys
from pathlib import Path
assert '--strict' in sys.argv and 'guide' in sys.argv
folder = Path(sys.argv[sys.argv.index('--draft') + 1])
count = 5 if (folder / 'complete').is_file() else 4
gates = [dict(gate=i+1, passed=True) for i in range(count)]
(folder / 'preflight-report.json').write_text(json.dumps(dict(strict=True, blocked=False, gates=gates)))
""")
        self.assertIn('review', self.cli('run', code=1)['error'])
        self.assertEqual(json.loads((self.run_dir / 'analysis.json').read_text())['score'], 82)
        (self.run_dir / 'blog-analyze.json').write_text('{"review":"Findings reviewed"}')
        self.assertIn('five', self.cli('run', code=1)['error'])
        (draft_dir / 'complete').touch()
        self.assertIsNone(self.cli('run')['next'])
        for name in ('seo-page', 'seo-schema', 'wp-qa-dogfood'):
            folder = self.skills / name
            folder.mkdir()
            (folder / 'SKILL.md').write_text(f'---\nname: {name}\n---\nLive check')
            values = dict(url='https://sample.test/guide', metadata='ok', schema='ok',
                          desktop={'passed': True}, mobile={'passed': True})
            (self.run_dir / (name + '.json')).write_text(json.dumps(values))
        self.assertIsNone(self.cli('run', '--live')['next'])
        (draft_dir / 'guide.md').write_text('# Files from rival.test')
        self.assertIn('competitor', self.cli('run', code=1)['error'])

        draft = self.run_dir / 'blog-write.json'
        draft.write_text(json.dumps(dict(model='ultra', title='Files', body='Updated')))
        self.assertEqual(self.cli('run', code=1)['next'], 'humanizer')


if __name__ == '__main__':
    unittest.main()
