# Read-only survey of TMS section 91454 (Credit Terms) for build verification, 3 Dec 2026.
# Lists every case in the section's subtree and every run item holding one of them, with its results,
# so cases that carry any test result are excluded from every write (QA lead, 3 Dec 2026).
import json, os, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tms_client import TMS
ROOT = int(sys.argv[1]) if len(sys.argv) > 1 else 91454
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'survey-%d.json' % ROOT)
t = TMS()
def find(nodes, sid):
    for n in nodes:
        if n['id'] == sid: return n
        r = find(n.get('children') or [], sid)
        if r: return r
def walk(n, path=''):
    p = (path + ' > ' if path else '') + n['name']
    yield n['id'], p
    for c in n.get('children') or []: yield from walk(c, p)
root = find(t.tree(1), ROOT)
secs = dict(walk(root))
cases = {}
for sid in secs:
    for c in t.get_all('/projects/1/cases', {'section_id': sid}):
        if c['section_id'] == sid: cases[c['id']] = c
items = []
runs = t.get_all('/projects/1/runs')
for r in runs:
    for it in t.get_all('/runs/%d/items' % r['id']):
        if it['case_id'] in cases:
            res = t.get_all('/run-items/%d/results' % it['id']) if it.get('latest_result') else []
            items.append({'run': r['id'], 'run_name': r['name'], 'closed': r.get('is_closed'), 'item': it['id'], 'case': it['case_id'],
                          'status': it.get('current_status'), 'assigned_to': it.get('assigned_to'), 'case_version_id': it.get('case_version_id'),
                          'results': [{k: x.get(k) for k in ('id', 'status', 'created_at', 'created_by')} for x in res]})
json.dump({'root': ROOT, 'sections': secs, 'cases': cases, 'runs_scanned': len(runs), 'items': items}, open(OUT, 'w'), indent=1)
withres = sorted({i['case'] for i in items if i['results']})
print('sections', len(secs), '| cases', len(cases), '| runs scanned', len(runs), '| run items', len(items), '| cases with a result', len(withres))
print('runs holding these cases:', dict(collections.Counter((i['run'], i['run_name']) for i in items)))
print('results by run:', dict(collections.Counter(i['run'] for i in items if i['results'])))
print('created_by:', dict(collections.Counter(c['created_by'] for c in cases.values())), '| automation_status:', dict(collections.Counter(c['automation_status'] for c in cases.values())))
for s, p in secs.items(): print(s, sum(1 for c in cases.values() if c['section_id'] == s), p)
