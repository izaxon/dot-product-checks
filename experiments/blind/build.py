from pathlib import Path
import json
here=Path(__file__).parent
data=json.loads((here/"outcomes.json").read_text())
page=(here/"page.html.in").read_text(encoding="utf-8").replace("OUTCOME_DATA",json.dumps(data))
(here.parent.parent/"docs"/"fyra-utfall.html").write_text(page,encoding="utf-8",newline="\n")
