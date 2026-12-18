"""Embed measured graph snapshots in a single offline document."""
import json
from pathlib import Path
import subprocess

root = Path(__file__).resolve().parent
examples = json.loads(subprocess.check_output(['node', str(root/'examples.cjs')]))
page = (root/'lab.html.in').read_text(encoding='utf-8')
assert page.count('MEASURED') == 1
(root.parents[1]/'docs'/'tva-pulser.html').write_text(
    page.replace('MEASURED', json.dumps(examples, separators=(',', ':'))),
    encoding='utf-8', newline='\n')
