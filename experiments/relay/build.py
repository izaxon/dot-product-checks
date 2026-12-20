"""Build the stand-alone simulator from the two fixed rule tables."""
from search import HERE, json
four=json.loads((HERE/"search.json").read_text())["rules"][0]
six=json.loads((HERE/"detour.json").read_text())[0]
rules=[{k:v[k] for k in ("r","table")} for v in (six,four)]
page=(HERE/"page.html.in").read_text(encoding="utf-8").replace("RULE_TABLES",json.dumps(rules))
(HERE.parent.parent/"docs"/"en-bit-i-taget.html").write_text(page,encoding="utf-8",newline="\n")
