"""Bundle the same handlers and graph observer for offline use."""
from pathlib import Path
root=Path(__file__).resolve().parent
def read(name):
    return (root/name).read_text(encoding="utf-8")
js=[]
for file in ["../single/law.cjs","./law.cjs","./bit.cjs","./model.cjs"]:
    if file=="./model.cjs":
        text=read("../clock/local.cjs")
        js.append("const {triangles}=require('../single/law.cjs');bundle['../clock/local.cjs']={mark:"+text[text.index('function mark('):text.index('module.exports')]+"};")
    js.append("bundle['"+file+"']=(()=>{const module={};\n"+read(file)+"\nreturn module.exports})();")
for file,start,end in [("../rewire/scale.cjs","function rng(","function build("),
                       ("run.cjs","function selector(","function run(")]:
    s=read(file)
    js.append(s[s.index(start):s.index(end)])
page=read("lab.html.in").replace("/*RULES*/","\n".join(js))
(root.parents[1]/"docs"/"grannpost.html").write_text(page,encoding="utf-8",newline="\n")
