"""A narrow, deliberately conservative timeout check."""
import ast


def find_calls(source, changed_lines):
    findings = []
    for node in ast.walk(ast.parse(source)):
        if not isinstance(node, ast.Call) or not any(n in changed_lines for n in range(node.lineno, node.end_lineno + 1)):
            continue
        fn = node.func
        if (isinstance(fn, ast.Attribute) and isinstance(fn.value, ast.Name)
                and fn.value.id == 'subprocess' and fn.attr in ('run', 'check_output', 'check_call')
                and not any(k.arg == 'timeout' for k in node.keywords)):
            findings.append((node.lineno, ast.get_source_segment(source, node)))
    return findings
