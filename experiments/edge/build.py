from pathlib import Path
import subprocess
root=Path(__file__).resolve().parent
examples=subprocess.check_output(['node',str(root/'examples.cjs')]).decode('utf-8')
law=(root/'law.cjs').read_text(encoding='utf-8').split('module.exports=')[0]
page=(root/'lab.html.in').read_text(encoding='utf-8')
(root.parents[1]/'docs'/'en-bit.html').write_text(
    page.replace('/*LAW*/',law).replace('EXAMPLES',examples),
    encoding='utf-8',newline='\n')
