"""edit_case.py — 10 Dec 2026, Bill To run 62: apply the QA lead's 10 Dec rulings ("Go with your recommendations for all ten", 114(c)/(d) for the
named cases only): exact old→new replacements in a case's preconditions / steps / expected, refuse Vladimir's (user 2) and Automated (3),
read back, refresh the run 62 item to the new version, keep a before/after copy in rewrites-2026-12-10/<case>.{before,after}.json.
Usage: /usr/bin/python3 edit_case.py <case_id> <spec.json>   spec = {"preconditions": [[old,new],…], "steps": […], "expected": […], "title": "…"}"""
import json, subprocess, sys, os
T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'; D = os.environ.get('OUTDIR') or os.path.dirname(os.path.abspath(__file__)); RUN = os.environ.get('RUN', '62')  # RUN=66 OUTDIR=… for Credit Terms (11 Dec)
def c(a):
    r = subprocess.run(['curl', '-s', '--max-time', '60', '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + a, capture_output=True, text=True)
    try: return json.loads(r.stdout)
    except Exception: return {'raw': r.stdout[:300]}
cid, spec = sys.argv[1], json.load(open(sys.argv[2]))
cs = c([f'{B}/cases/{cid}']); cs = cs.get('data', cs)
assert str(cs.get('created_by')) not in ('1', '2') or os.environ.get('ALLOW_VLADIMIR_CASE') == str(cid), 'Vladimir (Rule 38)';  # 11 Dec: ALLOW_VLADIMIR_CASE=<case id> only when the QA lead names that case (he did for 10005175)
assert cs.get('automation_status') != 3, 'Automated - QA lead first (Rule 71)'
json.dump(cs, open(f'{D}/{cid}.before.json', 'w'), indent=1); body = {}
for f in ('preconditions', 'steps', 'expected'):
    v = cs.get(f) or ''
    for old, new in spec.get(f, []):
        assert v.count(old) == 1, f'{f}: old text found {v.count(old)} times: {old[:80]}'
        v = v.replace(old, new)
    if v != (cs.get(f) or ''): body[f] = v
if spec.get('title'): body['title'] = spec['title']
for f in ('steps', 'expected', 'preconditions'):
    if isinstance(spec.get('set_' + f), str): body[f] = spec['set_' + f]  # full replacement (Q1 rewrites)
r = c(['-X', 'PATCH', '-H', 'Content-Type: application/json', '--data', json.dumps(body), f'{B}/cases/{cid}'])
a = c([f'{B}/cases/{cid}']); a = a.get('data', a); json.dump(a, open(f'{D}/{cid}.after.json', 'w'), indent=1)
ok = all(a.get(k) == v for k, v in body.items())
uv = c(['-X', 'POST', '-H', 'Content-Type: application/json', '--data', json.dumps({'case_ids': [int(cid)]}), f'{B}/runs/{RUN}/items/update-version'])
print(json.dumps({'case': cid, 'changed': list(body), 'read_back_ok': ok, 'update_version': uv, **({} if ok else {'patch_reply': r})})[:500])  # 11 Dec: say why a write did not land (e.g. 409 case deleted)
