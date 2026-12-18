"""Bundle the same graph rules, bit receiver and measurements for offline use."""
from pathlib import Path
root=Path(__file__).resolve().parent
def read(name):
    return (root/name).read_text(encoding="utf-8")
scale=read("../rewire/scale.cjs")
js=[scale[scale.index("function rng("):scale.index("function build(")],
    "bundle['../rewire/scale.cjs']={rng};"]
for file in ["../mail/bit.cjs","./graph.cjs","./loops.cjs","./pulse.cjs"]:
    js.append("bundle['"+file+"']=(()=>{const module={};\n"+read(file)+"\nreturn module.exports})();")
s=read("run.cjs")
js.append(s[s.index("const {mix"):s.index("const {csv}")])
js.append(s[s.index("function trial("):s.index("function main(")])
page=read("lab.html.in").replace("/*RULES*/","\n".join(js))
(root.parents[1]/"docs"/"sjalvorganisation.html").write_text(page,encoding="utf-8",newline="\n")
