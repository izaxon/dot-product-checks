from pathlib import Path
import subprocess
here = Path(__file__).resolve().parent
trace = subprocess.check_output(['node', str(here/'trace.cjs')]).decode('utf-8')
page = (here/'lab.html.in').read_text(encoding='utf-8').replace('TRACE_DATA', trace)
(here.parents[1]/'docs'/'sluten-vag.html').write_text(page, encoding='utf-8', newline='\n')
