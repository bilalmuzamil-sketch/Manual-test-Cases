"""tms_expected_114c.py — 17 Dec 2026: change ONE case's `expected` field ONLY under a 114(c) instruction the QA lead gave in that conversation
for that named case (first use: 10006520 step 6 → PRD v35 S16-E1, QA lead "A", 17 Dec 2026). Refuses Vladimir's (created_by 2 in TMS) cases,
keeps title/preconditions/steps byte-identical, refreshes the run item to the new case version and proves the item's results survived.
Usage: /usr/bin/python3 tms_expected_114c.py <case_id> <run_id> <new_expected.html> [run_item_id]"""
import json, subprocess, sys
import os as _o, sys as _s; _s.path.insert(0, _o.path.join(_o.popen('git rev-parse --show-toplevel').read().strip(), 'build/testing-tools')); import case_edit_guard
T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'
def c(a):
    r = subprocess.run(['curl', '-s', '--max-time', '60', '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + a, capture_output=True, text=True)
    try: return json.loads(r.stdout)
    except Exception: return {'raw': r.stdout[:300]}
cid, run, newexp = sys.argv[1], sys.argv[2], open(sys.argv[3]).read()
cs = c([f'{B}/cases/{cid}']); cs = cs.get('data', cs); assert cs.get('created_by') not in (2,), "Vladimir's case: never changed (Rule 38)"
items = c([f'{B}/runs/{run}/items?case_id={cid}']); items = items.get('data', items)
item = [i for i in (items if isinstance(items, list) else []) if i.get('case_id') == int(cid)] or ([{'id': int(sys.argv[4])}] if len(sys.argv) > 4 else [])
before = {i['id']: len((c([f'{B}/run-items/{i["id"]}/results']).get('data') or [])) for i in item}
case_edit_guard.require(cid, 'expected result'); p = c(['-X', 'PATCH', '-H', 'Content-Type: application/json', '--data', json.dumps({'expected': newexp}), f'{B}/cases/{cid}'])
uv = c(['-X', 'POST', '-H', 'Content-Type: application/json', '--data', json.dumps({'case_ids': [int(cid)]}), f'{B}/runs/{run}/items/update-version'])
cs2 = c([f'{B}/cases/{cid}']); cs2 = cs2.get('data', cs2)
after = {i: len((c([f'{B}/run-items/{i}/results']).get('data') or [])) for i in before}
print(json.dumps({'case': cid, 'version': [cs.get('version_no'), cs2.get('version_no')], 'expected_ok': cs2.get('expected') == newexp,
  'title_same': cs2.get('title') == cs.get('title'), 'pre_same': cs2.get('preconditions') == cs.get('preconditions'), 'steps_same': cs2.get('steps') == cs.get('steps'),
  'run_items_results_before': before, 'after': after, 'update_version': str(uv)[:160]}))

# 20 Dec 2026, RULE 169: a reworded test's Playwright script is corrected in the same pass — name it now.
import os as _os; subprocess.run([sys.executable, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '../../testing-tools/script_for_case.py'), cid])
