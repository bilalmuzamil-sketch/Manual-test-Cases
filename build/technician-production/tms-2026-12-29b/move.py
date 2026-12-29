#!/usr/bin/env python3
"""29 Dec 2026, QA lead: "for those test cases which need to wait till midnight move them to the separate folder and any test case on which we are waiting for nikla move it to on hold".
Only moves tests between folders: no text, no result changed. Rule 161: every test is read right before its move and skipped if it changed since snap-before.json."""
import sys, json
sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools')
from tms_client import TMS
D = '/home/user/Manual-test-Cases/build/technician-production/tms-2026-12-29b/'
ROOT = 10000216
PLAN = [
 ('Prepare the day before - needs a wait past midnight',
  'Set these tests up one day and run them the next day: a clock or a finished line has to be from yesterday. Both days must be in the same month.',
  [10008609, 10008623, 10008625, 10008627, 10008629, 10006230, 10006458, 10008085, 10008089]),
 ('On hold - waiting for the developer',
  'Do not run these yet. They wait for a change, a fix or a record from the developer (Nikola Mitrovic). They go back to their story folders once it is on the test site.',
  [10008397, 10008398, 10008399, 10008400, 10008401, 10008592, 10008593, 10008651, 10008596, 10008394, 10008395]),
]
before = json.load(open(D + 'snap-before.json'))['cases']
t = TMS(log_path=D + 'ops-move.jsonl'); out = []
def find(nodes, i):
    for n in nodes:
        if n['id'] == i: return n
        r = find(n.get('children') or [], i)
        if r: return r
kids = {n['name']: n['id'] for n in find(t.tree(1), ROOT)['children']}
for name, desc, ids in PLAN:
    sid = kids.get(name)
    if not sid:
        code, d = t.create_section(1, name, ROOT, desc); assert code in (200, 201), (code, d)
        sid = d.get('data', d)['id']
    for i in ids:
        c = t.case(i); c = c.get('data', c); b = before[str(i)]
        if c['section_id'] == sid: continue
        if c['version_no'] != b['version_no'] or c['section_id'] != b['section_id']: print('CHANGED SINCE, skipped', i); continue
        code, d = t.move_case(i, sid); assert code == 200, (i, code, d)
        n = t.case(i); n = n.get('data', n); assert n['section_id'] == sid and n['title'] == c['title'] and n['steps'] == c['steps'], i
        out.append({'id': i, 'title': c['title'], 'from': b['section_id'], 'to': sid})
    print(name, sid, len(ids))
json.dump(out, open(D + 'moved.json', 'w'), indent=1); print('moved', len(out))
