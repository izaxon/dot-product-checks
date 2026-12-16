"""Generate the offline phase viewer without rerunning the experiment."""
import base64
import json
from pathlib import Path
import numpy as np
root=Path(__file__).resolve().parent
tr=np.load(root/'curves.npz')
data={}
for key,curves in tr.items():
    # Keep double precision for the small forbidden harmonics.
    data[key]=base64.b64encode(curves.astype('<f8').tobytes()).decode('ascii')
html=(root/'report.html').read_text(encoding='utf-8')
(root.parents[1]/'docs'/'tva-paket.html').write_text(
    html.replace('__DATA__',json.dumps(data)),encoding='utf-8')
