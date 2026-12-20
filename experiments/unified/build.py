from verify import HERE,RULE,OLD,json
source=json.loads((HERE/"shared.json").read_text())
rules=[RULE,dict(r=4,table=source["exact"],masks=source["masks"]),dict(r=OLD["r"],table=OLD["table"])]
page=(HERE/"page.html.in").read_text(encoding="utf-8").replace("RULE_DATA",json.dumps(rules))
(HERE.parent.parent/"docs"/"samma-rytm.html").write_text(page,encoding="utf-8",newline="\n")
