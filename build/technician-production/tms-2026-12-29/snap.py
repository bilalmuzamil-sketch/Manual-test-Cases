#!/usr/bin/env python3
"""Rule 142 photograph for a create-only write: every entry of run 90 (status, results, assignee, pinned version) and every case's version/editor. Read-only. usage: snap.py out.json"""
import sys, json, threading
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools')
from tms_client import TMS
loc = threading.local()
def T():
    if not hasattr(loc, 't'): loc.t = TMS()
    return loc.t
items = T().get_all('/runs/90/items')
def res(it):
    r = [{k: x.get(k) for k in ('id', 'status', 'comment', 'defects', 'created_at', 'created_by')} for x in T().get_all('/run-items/%d/results' % it['id'])] if it['latest_result'] else []
    return str(it['id']), {'case': it['case_id'], 'status': it['current_status'], 'latest': it['latest_result'], 'assigned_to': it['assigned_to'], 'case_version_id': it['case_version_id'], 'results': r}
def cs(c):
    d = T().case(c); d = d.get('data', d); return str(c), {k: d.get(k) for k in ('title', 'version_no', 'updated_by', 'updated_at', 'section_id', 'deleted_at')}
with ThreadPoolExecutor(16) as ex:
    s = {'items': dict(ex.map(res, items)), 'cases': dict(ex.map(cs, sorted({i['case_id'] for i in items})))}
json.dump(s, open(sys.argv[1], 'w'))
print('DONE items', len(s['items']), 'results', sum(len(v['results']) for v in s['items'].values()), 'cases', len(s['cases']))
