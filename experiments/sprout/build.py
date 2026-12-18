from pathlib import Path
import subprocess

here = Path(__file__).resolve().parent
traces = subprocess.check_output(['node', str(here/'trace.cjs')]).decode('utf-8')
page = (here/'lab.html.in').read_text(encoding='utf-8').replace('TRACES', traces)
(here.parents[1]/'docs'/'pulsstart.html').write_text(page, encoding='utf-8', newline='\n')
