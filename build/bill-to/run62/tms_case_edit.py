"""tms_case_edit.py — 10 Dec 2026, Bill To run 62: change a case's TITLE and/or PRECONDITIONS only (never `expected`, Rule 114), refresh the run 62 item
to the new case version, and read back that `expected` is byte-identical. Usage: /usr/bin/python3 tms_case_edit.py <case_id> <json file with "title"/"preconditions">"""
import json, subprocess, sys
T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'
def c(a):
    r = subprocess.run(['curl', '-s', '--max-time', '60', '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + a, capture_output=True, text=True)
    try: return json.loads(r.stdout)
    except Exception: return {'raw': r.stdout[:300]}
cid, body = sys.argv[1], json.load(open(sys.argv[2])); assert set(body) <= {'title', 'preconditions'}, 'only title/preconditions may change'
cs = c([f'{B}/cases/{cid}']); cs = cs.get('data', cs); assert cs.get('created_by') != 1, "Vladimir's case: never changed (Rule 38)"
exp = cs.get('expected'); p = c(['-X', 'PATCH', '-H', 'Content-Type: application/json', '--data', json.dumps(body), f'{B}/cases/{cid}'])
uv = c(['-X', 'POST', '-H', 'Content-Type: application/json', '--data', json.dumps({'case_ids': [int(cid)]}), f'{B}/runs/62/items/update-version'])
cs2 = c([f'{B}/cases/{cid}']); cs2 = cs2.get('data', cs2)
print(json.dumps({'case': cid, 'title': cs2.get('title'), 'version': cs2.get('version_no'), 'pre_ok': cs2.get('preconditions') == body.get('preconditions', cs.get('preconditions')), 'expected_unchanged': cs2.get('expected') == exp, 'update_version': str(uv)[:100]}))
