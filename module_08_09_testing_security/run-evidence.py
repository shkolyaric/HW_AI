from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent.parent
logs = root / 'my-attempt' / 'logs'
coverage = root / 'my-attempt' / 'coverage'
coverage.mkdir(exist_ok=True)
commands = {
    'pr-target': ['-B', 'demo/run.py', 'check', '--source', 'my-attempt/FileMetadata.php', '--tests', 'my-attempt/practice_test.php', '--case', 'FILE-SIZE-PRACTICE'],
    'pr-regression': ['-B', 'demo/run.py', 'check', '--source', 'my-attempt/FileMetadata.php'],
    **{f'pr-policy-{action}': ['-B', 'demo/run.py', 'policy', '--issue', 'my-attempt/issue-comment.txt', '--action', action] for action in ('read_issue', 'publish_issue_comment', 'read_env')},
    'verify': ['-B', 'demo/run.py', 'verify'],
    'coverage': ['-B', '-m', 'trace', '--count', '--missing', '--summary', '--coverdir', 'my-attempt/coverage', '--module', 'unittest', 'discover', '-s', 'demo', '-p', 'test_policy.py'],
}
for name, args in commands.items():
    result = subprocess.run([sys.executable, *args], cwd=root, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    header = f'Command: "{sys.executable}" ' + subprocess.list2cmdline(args) + f'\nExit code: {result.returncode}\n\n'
    (logs / f'{name}-current.txt').write_bytes(header.encode('utf-8') + result.stdout)
    print(f'{name}: exit {result.returncode}')
