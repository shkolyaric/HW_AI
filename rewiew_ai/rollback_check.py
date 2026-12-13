"""Simulate reversal of the timeout portion of a historical fix in memory."""
import json
import os
import subprocess
from review_rule import find_calls

repo = os.path.abspath('pytest-postgresql')
source = subprocess.check_output(['git', '-C', repo, 'show', 'd912c6a:pytest_postgresql/executor.py'], text=True, encoding='utf-8')
needle = '                [self.executable, "stop", "-D", self.datadir, "-m", "f"],\n                timeout=self._timeout,\n'
assert source.count(needle) == 1
before = source.replace(needle, needle.replace('                timeout=self._timeout,\n', ''))
line = next(i for i, text in enumerate(before.splitlines(), 1) if '[self.executable, "stop", "-D", self.datadir, "-m", "f"]' in text)
result = {'head': 'd912c6a', 'path': 'pytest_postgresql/executor.py',
          'simulation': 'remove only timeout=self._timeout from pg_ctl stop',
          'line': line, 'fixed': find_calls(source, {line}), 'reverted': find_calls(before, {line})}
with open('rollback-result.json', 'w', encoding='utf-8') as file:
    json.dump(result, file, ensure_ascii=False, indent=2)
print('fixed:', len(result['fixed']), 'reverted:', len(result['reverted']))
