"""Run the narrow reviewer on three fixed historical comparisons."""
import json
import os
import subprocess
import sys

repo = os.path.abspath('pytest-postgresql')
cases = [
    ('1182-rich', 'df79bb92c1af283eb4c3ca6ae9a4f58db299b881', 'd912c6a'),
    ('1398-trap-candidate', '10f708ed13a188411e39e86987b5ea80e10eae67', '0dc3b97'),
    ('1366-refactor', '36ce0be9a675e6426c261aefb123e5519c7a9797', '6bb7d8a'),
]
for name, base, head in cases:
    env = dict(os.environ, PYTHONIOENCODING='utf-8')
    result = subprocess.run([sys.executable, 'review_timeout.py', repo, base, head],
                            capture_output=True, encoding='utf-8', check=True, env=env)
    output = json.loads(result.stdout)
    with open('review-' + name + '.json', 'w', encoding='utf-8') as file:
        json.dump(output, file, ensure_ascii=False, indent=2)
    print(name, 'parsed=', len(output['checked']), 'findings=', len(output['findings']))
