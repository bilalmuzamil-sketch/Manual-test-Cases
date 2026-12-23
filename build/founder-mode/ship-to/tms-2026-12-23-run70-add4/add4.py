"""Add 4 cases to run 70 (QA lead, 23 Dec 2026: "Yes, add the 4 missing tests to run 70"). Union only; every other entry and result compared before/after."""
import sys, json
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools')
from tms_client import TMS
t = TMS('ops.jsonl'); ADD = [10007825, 10007826, 10007838, 10007839]
def snap():
    out = {}
    its = t.get_all('/runs/70/items')
    def one(i):
        r = t.get_all('/run-items/%d/results' % i['id']) if i['latest_result'] else []
        return str(i['id']), {'case': i['case_id'], 'status': i['current_status'], 'assigned_to': i['assigned_to'], 'case_version_id': i['case_version_id'], 'latest': i['latest_result'], 'results': r}
    with ThreadPoolExecutor(4) as ex: out = dict(ex.map(one, its))
    return out
b = snap(); json.dump(b, open('before.json', 'w'))
need = [c for c in ADD if c not in {v['case'] for v in b.values()}]; print('before', len(b), 'to add', need)
if need:
    code, d = t.call('POST', '/runs/70/items', {'selection': {'mode': 'ids', 'case_ids': need}}); t.log('run_add_items', 70, code, json.dumps(need)); print('HTTP', code)
a = snap(); json.dump(a, open('after.json', 'w'))
print('after', len(a), 'new:', [(v['case'], v['status']) for k, v in a.items() if k not in b])
print('lost or changed:', [k for k in b if a.get(k) != b[k]], '| results before/after', sum(len(v['results']) for v in b.values()), sum(len(v['results']) for v in a.values()))
secs = []
def walk(ns, inside):
    for n in ns:
        i = inside or n['id'] == 10000170
        if i: secs.append(n['id'])
        walk(n.get('children') or [], i)
walk(t.tree(1), False)
with ThreadPoolExecutor(4) as ex: F = {c['id'] for r in ex.map(lambda s: t.get_all('/projects/1/cases', {'section_id': s}), secs) for c in r if c['section_id'] in secs}
R = {v['case'] for v in a.values()}; print('folder', len(F), 'missing from run', sorted(F - R), 'in run but not in folder', sorted(R - F))
