# Guarded write of plan.json: apply.py [ids...]. Skips a test changed since the plan; reads each back; log + run 90 moved to the new versions.
import sys, json, os, time; sys.path.insert(0, '../../bill-to-bv/tms'); os.chdir(os.path.dirname(os.path.abspath(__file__)))
from concurrent.futures import ThreadPoolExecutor as P; from tms_client import TMS
t = TMS(); plan = json.load(open('/tmp/claude-0/s/251706331645/scratchpad/techprod/plan.json')); want = [str(10000000 + int(a) % 10000000) for a in sys.argv[1:]] or list(plan)
now = lambda: time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()); done_before = {json.loads(l)['case'] for l in open('write-log.jsonl')} if os.path.exists('write-log.jsonl') else set()
def one(k):
    p = plan[k]; i = int(k)
    if i in done_before: return None
    c = t.case(i)
    if c['created_by'] != 4 or c['automation_status'] == 3 or c['version_no'] != p['version_no'] or any(c[f] != v for f, v in p['old'].items()): return {'case': i, 'result': 'SKIPPED changed since plan', 'at': now()}
    code, _ = t.update_case(i, p['new']); g = t.case(i); same = [f for f in c if f not in (*p['new'], 'version_no', 'updated_at', 'updated_by') and c[f] != g.get(f)]
    ok = all(g[f] == v for f, v in p['new'].items()) and not same
    return {'case': i, 'op': 'build-verify-sv13755', 'http': code, 'before': c['version_no'], 'after': g['version_no'], 'fields': list(p['new']), 'result': 'OK' if ok else f'DIFF {same}', 'at': now()}
with P(4) as ex: R = [r for r in ex.map(one, want) if r]
with open('write-log.jsonl', 'a') as f: [f.write(json.dumps(r) + '\n') for r in R if r['result'][:4] != 'SKIP']
import collections; print(collections.Counter(r['result'] for r in R), [r['case'] for r in R if r['result'] != 'OK'])
ok = [r['case'] for r in R if r['result'] == 'OK']; inrun = {x['case_id'] for x in t.get_all('/runs/90/items')}; m = [i for i in ok if i in inrun]
if m: print('run 90', len(m), str(t.call('POST', '/runs/90/items/update-version', {'case_ids': m}))[:160])
print('not in run', sorted(set(ok) - inrun))
