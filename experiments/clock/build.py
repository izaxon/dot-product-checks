"""Bundle the actual graph rules and a small observer. No network imports."""
from pathlib import Path
root=Path(__file__).resolve().parent
def read(name):
    return (root/name).read_text(encoding="utf-8")
js=[]
for key,file in [("../single/law.cjs","../single/law.cjs"),("../twin/law.cjs","../twin/law.cjs"),
                 ("./law.cjs","law.cjs"),("./local.cjs","local.cjs")]:
    js.append("bundle['"+key+"']=(()=>{const module={};\n"+read(file)+"\nreturn module.exports})();")
for file,start,end in [("../rewire/scale.cjs","function rng(","function build("),
                       ("run.cjs","function driver(","function run(")]:
    s=read(file)
    js.append(s[s.index(start):s.index(end)])
page=read("lab.html.in").replace("/*RULES*/","\n".join(js))
(root.parents[1]/"docs"/"utan-klocka.html").write_text(page,encoding="utf-8",newline="\n")
