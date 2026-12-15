"""Check local links and exercise a test discovery repair in a temporary project."""
from pathlib import Path
import re
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parents[1]
skill = root / 'agent-sdlc'
for page in root.rglob('*.md'):
    for target in re.findall(r'\]\(([^)]+)\)', page.read_text()):
        if not target.startswith('https://'):
            assert (page.parent / target).is_file(), (page, target)
assert (skill / 'SKILL.md').read_text().startswith('---\nname: agent-sdlc\n')
index = (skill / 'references/check-index.md').read_text()
assert index.count('## [') == 12
ids = re.findall(r'^- (\d+\.\d) ', index, re.M)
assert len(set(ids)) == len(ids) == 36
pages = ''.join(p.read_text() for p in (skill / 'references').glob('*.md'))
for check in ids:
    assert pages.count('## ' + check + ' ') == 1

runner = """import unittest
suite = unittest.defaultTestLoader.discover('legacy')
result = unittest.TextTestRunner().run(suite)
raise SystemExit(int(not result.wasSuccessful()))
"""
with tempfile.TemporaryDirectory() as tmp:
    project = Path(tmp)
    for dirname in ('legacy', 'tests'):
        (project / dirname).mkdir()
    case = project / 'tests/test_parser.py'
    sample = """import unittest
from parser_example import parse

class ParserTest(unittest.TestCase):
    def test_amount(self):
        self.assertEqual(parse('42'), 42)
"""
    for repaired in (False, True):
        if repaired:
            runner = runner.replace('legacy', 'tests').replace(
                'result =', "if not suite.countTestCases():\n    print('Empty suite')\n    raise SystemExit(2)\nresult =")
        (project / 'run.py').write_text(runner)
        for mode in ('valid', 'broken', 'empty'):
            case.write_text(sample if mode != 'empty' else '')
            body = '0' if mode == 'broken' else 'int(value)'
            (project / 'parser_example.py').write_text('def parse(value): return ' + body)
            run = subprocess.run([sys.executable, '-B', 'run.py'], cwd=tmp,
                                 capture_output=True, text=True, timeout=10)
            code, marker = dict(valid=(0, 'Ran 1 test'), broken=(1, 'AssertionError: 0 != 42'),
                                empty=(2, 'Empty suite'))[mode] if repaired else (0, 'Ran 0 tests')
            assert run.returncode == code and marker in run.stdout + run.stderr, run
            print('after' if repaired else 'before', mode, code, marker)
