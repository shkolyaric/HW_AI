"""Read-only, narrow reviewer: detect newly changed subprocess calls without a timeout."""
import ast
import json
import re
import subprocess
import sys
from review_rule import find_calls

repo, base, head = sys.argv[1:]


def git(*args):
    return subprocess.check_output(['git', '-C', repo, *args], text=True, encoding='utf-8')


diff = git('diff', '--unified=0', '--no-ext-diff', base, head, '--', '*.py')
changed = {}
path = None
for line in diff.splitlines():
    if line.startswith('+++ b/'):
        path = line[6:]
        changed.setdefault(path, set())
    elif path and line.startswith('@@'):
        match = re.search(r'\+(\d+)(?:,(\d+))?', line)
        if match:
            start = int(match.group(1))
            count = int(match.group(2) or '1')
            changed[path].update(range(start, start + count))

findings = []
checked = []
for path, lines in changed.items():
    try:
        source = git('show', head + ':' + path)
        tree = ast.parse(source, filename=path)
    except (subprocess.CalledProcessError, SyntaxError) as error:
        checked.append({'path': path, 'status': 'unavailable', 'detail': str(error)})
        continue
    checked.append({'path': path, 'status': 'parsed'})
    for lineno, evidence in find_calls(source, lines):
            findings.append({'severity': 'question', 'location': f'{path}:{lineno}',
                             'finding': 'Изменённый вызов subprocess не задаёт timeout.',
                             'evidence': evidence,
                             'consequence': 'Дочерний процесс может задержать завершение операции.',
                             'fix': 'Проверить требования к времени и при необходимости задать timeout.'})
print(json.dumps({'base': base, 'head': head, 'scope': 'subprocess-timeout-only',
                  'rules_matched': ['subprocess-timeout'] if changed else [],
                  'checked': checked, 'findings': findings}, ensure_ascii=False, indent=2))
