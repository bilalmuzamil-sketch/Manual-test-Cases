#!/usr/bin/env python3
"""Rule 142 photograph for this write: the 7 edited cases in EVERY run (status, results, assignee, pinned version) + every item of run 70.
Same output format as build/testing-tools/tms_results_snapshot.py, so its `compare` reads it. Other runs are searched with q=C<id> (exact case number), proven equal to a full read (snap-before-fast.json). Read-only. usage: snap.py out.json"""
import sys, json, threading
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools')
from tms_client import TMS
CASES = [10007827, 10005674, 10005675, 10005699, 10005767, 10005768, 10007835]; RUN = 70; loc = threading.local()
def T():
    if not hasattr(loc, 't'): loc.t = TMS()
    return loc.t
def one(r):
    out = {}
    items = T().get_all('/runs/%d/items' % r['id']) if r['id'] == RUN else [x for c in CASES for x in T().get_all('/runs/%d/items' % r['id'], {'q': 'C%d' % c})]
    for it in {x['id']: x for x in items}.values():
        if it['case_id'] not in CASES and r['id'] != RUN: continue
        rec = {'run': r['id'], 'case': it['case_id'], 'status': it['current_status'], 'latest': it['latest_result'], 'assigned_to': it['assigned_to'], 'case_version_id': it['case_version_id'], 'results': []}
        if it['latest_result']: rec['results'] = [{k: x.get(k) for k in ('id', 'status', 'comment', 'defects', 'created_at', 'created_by')} for x in T().get_all('/run-items/%d/results' % it['id'])]
        out[str(it['id'])] = rec
    return r, out
s = {'section': None, 'tms_folder': None, 'cases': sorted(CASES), 'runs': {}, 'items': {}, 'case_state': {}}
for c in CASES:
    d = T().case(c); d = d.get('data', d); s['case_state'][str(c)] = {k: d.get(k) for k in ('version_no', 'updated_by', 'updated_at', 'section_id', 'deleted_at')}
runs = T().get_all('/projects/1/runs')
with ThreadPoolExecutor(8) as ex:
    for r, out in ex.map(one, runs):
        s['items'].update(out)
        if out: s['runs'][str(r['id'])] = {'name': r['name'], 'counts': r['counts'], 'is_closed': r['is_closed']}
json.dump(s, open(sys.argv[1], 'w'))
print('DONE', len(runs), 'runs read;', len(s['runs']), 'hold these cases;', len(s['items']), 'items;', sum(len(v['results']) for v in s['items'].values()), 'results')
