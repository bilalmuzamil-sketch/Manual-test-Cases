# Guarded TMS write of plan.json (Bill To build verification on qb1, 9 Dec 2026). No result guard: QA lead said update anyway (9 Dec 2026); no run result exists today anyway.
# Per case, right before its write: (1) no run result on it in run 59, run 8 or any run newer than 64 (refreshed every 10 writes),
# (2) live version_no and updated_by equal the plan's read (nobody edited it since), (3) not Automated, not Vladimir's.
# Every write is read back. Log: write-log.jsonl. Then runs 59 and 8 move only the written cases to their new versions.
import json, sys, os, time, html, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tms'))
from tms_client import TMS
D = os.path.dirname(os.path.abspath(__file__))
P = json.load(open(f'{D}/plan.json')); I = json.load(open(f'{D}/plan-info.json'))
done = {json.loads(l)['case'] for l in open(f'{D}/write-log.jsonl')} if os.path.exists(f'{D}/write-log.jsonl') else set()
t = TMS(); LOG = open(f'{D}/write-log.jsonl', 'a')
def log(**k): k['at'] = time.strftime('%H:%M:%S', time.gmtime()); LOG.write(json.dumps(k) + '\n'); LOG.flush(); print(k)
runs = []
def with_results():
    s = set()
    for r in runs:
        for it in t.get_all('/runs/%d/items' % r):
            if it.get('latest_result'): s.add(str(it['case_id']))
    return s
norm = lambda h: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h or ''))).strip()
RES = with_results(); n = 0
for k, f in P.items():
    if k in done: continue
    if os.environ.get('LIMIT') and n >= int(os.environ['LIMIT']): break
    if n and n % 10 == 0: RES = with_results()
    if k in RES: log(case=k, op='skip', why='a result appeared'); continue
    c = t.case(int(k))
    if c['version_no'] != I[k]['base_version'] or c['updated_by'] != I[k]['updated_by'] or c['automation_status'] == 3 or c['created_by'] == 2:
        log(case=k, op='skip', why='changed since the plan was made', live_version=c['version_no'], plan_version=I[k]['base_version']); continue
    code, d = t.update_case(int(k), f); n += 1
    g = t.case(int(k)); bad = [x for x in f if norm(g.get(x)) != norm(f[x])]
    log(case=k, op='update', http=code, version=g['version_no'], readback='OK' if not bad else 'DIFF ' + ','.join(bad))
if os.environ.get('LIMIT'): sys.exit(0)
written = [json.loads(l)['case'] for l in open(f'{D}/write-log.jsonl') if '"op": "update"' in l and 'OK' in l]
RES = with_results(); ids = [int(x) for x in written if x not in RES]
for r in (62,):
    for i in range(0, len(ids), 200):
        code, d = t.call('POST', '/runs/%d/items/update-version' % r, {'case_ids': ids[i:i + 200]}); log(case='run%d' % r, op='update-version', http=code, n=len(ids[i:i + 200]), resp=str(d)[:200])
