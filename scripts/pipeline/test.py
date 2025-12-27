import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TESTS = os.path.join(ROOT, 'source', 'designdoc', 'tests')

env = dict(os.environ, PYTHONPATH=TESTS)
script = os.path.join(TESTS, 'integration', 'test_generate_file_pdf.py')
sys.exit(subprocess.call([sys.executable, script], cwd=ROOT, env=env))
