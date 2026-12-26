"""QA lead, 26 Dec 2026: move the 18 new Ship To tests into a folder named "Stefan's check list" (created inside Ship To, 10000170)."""
import sys, json, re
sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools')
from tms_client import TMS
t = TMS(log_path='ops.jsonl'); un = lambda d: (d or {}).get('data', d)
NAME = "Stefan's check list"; PARENT = 10000170
ids = list(json.load(open('state.json'))['created'].values()); assert len(ids) == 18
def tree():
    d = un(t.call('GET', '/projects/1/sections/tree')[1]); out = []
    def w(n):
        for x in n: out.append(x); w(x.get('children') or [])
    w(d); return out
kids = [x for x in tree() if x.get('parent_id') == PARENT]; print(len(kids), 'subfolders of Ship To')
hit = [x for x in kids if x['name'] == NAME]
if hit: sid = hit[0]['id']
else:
    code, d = t.call('POST', '/projects/1/sections', {'name': NAME, 'parent_id': PARENT, 'description': "New tests made on 26 Dec 2026 from Stefan Mitrovic's test list on SV-13430 (comment 84906). They cover the points on his list that the other Ship To folders did not test yet."})
    t.log('create_section', PARENT, code, NAME); sid = un(d).get('id')
    if code >= 300 or not sid: sys.exit('STOP %s %s' % (code, d))
print('folder', sid)
for i in ids:
    if un(t.case(i))['section_id'] == sid: continue
    t.move_case(i, sid)
b = [un(t.case(i)) for i in ids]
for c in b: t.log('verify_move', c['id'], 200, 'OK' if c['section_id'] == sid else 'MISMATCH')
print('in folder:', sum(c['section_id'] == sid for c in b), '| versions', {c['version_no'] for c in b})
print('folder holds', len(t.get_all('/projects/1/cases', {'section_id': sid})))
it = {x['case_id']: x for x in t.get_all('/runs/70/items')}
print('run 70 items', len(it), '| all 18 in run', all(i in it for i in ids), '| statuses', {it[i]['current_status'] for i in ids})
print([x['name'] for x in tree() if x.get('parent_id') == PARENT and x['id'] == sid])
