# Writes the second round: pictures for C10006420, then plan2.json (guarded, read back), then run 90: add C10006222, move the changed tests to their new versions. Never removes a run item.
import sys, json, os, time, subprocess, collections; sys.path.insert(0, '../../bill-to-bv/tms'); os.chdir(os.path.dirname(os.path.abspath(__file__)))
from concurrent.futures import ThreadPoolExecutor as P; from tms_client import TMS
S = '/tmp/claude-0/s/251706331645/scratchpad/techprod/'; t = TMS(); now = lambda: time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()); what = sys.argv[1]
def log(r): open('write-log-2.jsonl', 'a').write(json.dumps({**r, 'at': now()}) + '\n')
if what == 'pics':
    A = json.load(open('pics-6420.json')) if os.path.exists('pics-6420.json') else {}
    for i in range(1, 8):
        k = f'INV-06-before-Timesheet-Activities-2026-12-25-part{i:02d}.png'
        if k in A: continue
        with open(f'{S}walk/ts-before/part{i:02d}.png', 'rb') as f: r = t.s.post(t.base + '/projects/1/case-images', files={'file': (k, f, 'image/png')}, timeout=60)
        d = r.json(); d = d.get('data', d); assert r.status_code < 300 and d.get('id'), r.text[:200]; A[k] = d['id']; json.dump(A, open('pics-6420.json', 'w'), indent=1); log({'op': 'picture', 'name': k, 'id': d['id'], 'http': r.status_code})
    print(A)
if what == 'write':
    plan = json.load(open(S + 'plan2.json')); done = {json.loads(l).get('case') for l in open('write-log-2.jsonl')} if os.path.exists('write-log-2.jsonl') else set()
    def one(k):
        p = plan[k]; i = int(k)
        if i in done: return None
        c = t.case(i)
        if c['created_by'] != 4 or c['automation_status'] == 3 or c['version_no'] != p['version_no'] or any(c[f] != v for f, v in p['old'].items()): return {'case': i, 'result': 'SKIPPED changed since plan'}
        code, _ = t.update_case(i, p['new']); g = t.case(i); same = [f for f in c if f not in (*p['new'], 'version_no', 'updated_at', 'updated_by') and c[f] != g.get(f)]
        return {'case': i, 'op': 'round 2', 'http': code, 'before': c['version_no'], 'after': g['version_no'], 'fields': list(p['new']), 'result': 'OK' if all(g[f] == v for f, v in p['new'].items()) and not same else f'DIFF {same}'}
    with P(4) as ex: R = [r for r in ex.map(one, plan) if r]
    [log(r) for r in R if r['result'][:4] != 'SKIP']; print(collections.Counter(r['result'] for r in R), [r for r in R if r['result'] != 'OK'])
if what == 'runlook':
    r = t.ok('GET', '/runs/90'); I = t.get_all('/runs/90/items'); print({k: v for k, v in r.items() if not isinstance(v, (list, dict))}); print(I[0]); print(collections.Counter(str(x.get('assigned_to')) for x in I))
if what == 'run':
    I = {x['case_id']: x for x in t.get_all('/runs/90/items')}
    if 10006222 not in I: print('add', t.call('POST', '/runs/90/items', {'selection': {'mode': 'ids', 'case_ids': [10006222]}})); print('assign', t.call('POST', '/runs/90/items/assign', {'case_ids': [10006222], 'assigned_to': 6}))
    old = [c for c, x in I.items() if not x['is_latest_version']]; print('behind', len(old), t.call('POST', '/runs/90/items/update-version', {'case_ids': old}) if old else '')
    I = t.get_all('/runs/90/items'); print('items', len(I), 'behind', sum(not x['is_latest_version'] for x in I), 'results', sum(bool(x['latest_result']) for x in I), collections.Counter(str(x['assigned_to']) for x in I)); log({'op': 'run 90: C10006222 added, versions moved', 'items': len(I), 'moved': len(old)})
