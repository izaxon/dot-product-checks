"""Build the self-contained reader using the tested Node rule verbatim."""
from pathlib import Path
import csv,json
root=Path(__file__).parent
with (root/'exact.csv').open(encoding='utf-8') as f:
    data=list(csv.DictReader(f))
lab=(root/'lab.html.in').read_text(encoding='utf-8')
law=(root/'law.cjs').read_text(encoding='utf-8').split('if(typeof module')[0]
(root.parents[1]/'docs'/'en-puls.html').write_text(lab.replace('/*LAW*/',law).replace('RESULTS',json.dumps(data)),encoding='utf-8')
