import os
import sys

deps = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'pytest-postgresql', '.test-deps'))
sys.path.insert(0, deps)
os.environ['PYTHONPATH'] = deps

if __name__ == '__main__':
    from mutmut.__main__ import cli
    cli()
