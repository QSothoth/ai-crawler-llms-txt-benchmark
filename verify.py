"""Check the public summary, including unknown flags and the excluded test row."""
from evidence import build, SLUGS
import csv
import json
from collections import Counter
from pathlib import Path

base = Path(__file__).resolve().parent
data = base / "data/ai-crawler-benchmark-summary"
source = json.loads(data.with_suffix(".json").read_text())
with data.with_suffix(".csv").open(newline="") as f:
    records = list(csv.DictReader(f))
expected = [{k: "" if v is None else str(v).lower() if isinstance(v, bool) else v
             for k, v in row.items()} for row in source["domains"]]
assert records == expected, "CSV and JSON must match field by field"
rows = [r for r in records if r["sector"] != "_canary_verification"]
assert len(rows) == len(set(r["domain"] for r in rows)) == 500
assert len(records) == 501 and Counter(Counter(r["sector"] for r in rows).values()) == {100: 5}
assert all(r["report_url"] == "https://clawdecade.com/check/" + r["domain"] + "/" for r in rows)
assert sum(r["blocks_ai_training"] == "true" for r in rows) == 63
assert sum(r["blocks_ai_training"] == r["allows_ai_search"] == "true" for r in rows) == 32
assert sum(r["has_llms_txt"] == "true" for r in rows) == 199
print("Verified 500 domains, five sectors, one excluded test row and all report URLs")
page = (base / 'docs/index.html').read_text()
embedded = page.split('id="sample">')[1].split('</script>')[0]
assert json.loads(embedded) == [r for r in source['domains'] if r['sector'] != '_canary_verification']
print("Explorer matches all 500 source records")

for name, text in build().items():
    assert (base/'docs'/name).read_bytes() == text.encode(), f'Rebuild {name} with python3 evidence.py'
with (base/'docs/search-access.csv').open(newline='') as f:
    tab = list(csv.DictReader(f))
assert len(tab) == 18
for group in tab:
    state = {'Not detected':'false', 'Detected':'true', 'Unknown':''}[group['llms_txt']]
    subset = [r for r in rows if r['has_llms_txt'] == state and group['sector'] in (r['sector'],'All sectors')]
    assert len(subset) == int(group['domains'])
    for label,value in [('allowed','true'),('blocked','false'),('unknown','')]:
        assert int(group['oai_searchbot_'+label]) == sum(r['allows_ai_search'] == value for r in subset)
assert {s:sum(r['sector']==s and r['blocks_ai_training']=='true' for r in rows) for s in SLUGS} == dict(zip(SLUGS,[3,3,1,8,48]))
assert all(not str(v).lstrip().startswith(('=', '+','-','@')) for r in rows for v in r.values())
print("Verified all 18 cross-tab rows, five industry counts and the static research note")
