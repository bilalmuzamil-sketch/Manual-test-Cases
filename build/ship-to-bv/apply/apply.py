# Guarded TMS write of plan.json (Ship To build verification on sv13430, 23 Dec 2026). Usage: apply.py <plan dir> [limit]
# Rule 125: tms_results_guard.py snapshot is taken before and compared after (see README). A test with a result is still updated and its result kept (QA lead, 22 Dec 2026).
# Per test, right before its write: live version_no and updated_by equal the plan's read, not Automated, created by TMS user 4. Every write is read back.
import json, sys, os, time, html, re
from concurrent.futures import ThreadPoolExecutor
from threading import Lock
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', '..', 'bill-to-bv', 'tms'))
os.chdir(os.path.join(HERE, '..', '..', 'bill-to-bv'))
from tms_client import TMS
D = sys.argv[1]; LIM = int(sys.argv[2]) if len(sys.argv) > 2 else None
P = json.load(open(f'{D}/plan.json')); I = json.load(open(f'{D}/plan-info.json')); L = os.path.join(HERE, os.environ.get('LOG', 'write-log.jsonl'))
done = {json.loads(l)['case'] for l in open(L)} if os.path.exists(L) else set(); LOG = open(L, 'a'); lk = Lock()
def log(**k):
    k['at'] = time.strftime('%H:%M:%S', time.gmtime())
    with lk: LOG.write(json.dumps(k) + '\n'); LOG.flush()
norm = lambda h: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h or ''))).strip()
def one(k):
    t = TMS(); f = P[k]; c = t.case(int(k))
    if c['version_no'] != I[k]['base_version'] or c['updated_by'] != I[k]['updated_by'] or c['automation_status'] == 3 or c['created_by'] != 4:
        return log(case=k, op='skip', why='changed since the plan was made', live=c['version_no'], plan=I[k]['base_version'])
    code, d = t.update_case(int(k), f); g = t.case(int(k)); bad = [x for x in f if norm(g.get(x)) != norm(f[x])] + [x for x in ('title', 'preconditions', 'steps') if x not in f and norm(g.get(x)) != norm(c.get(x))]
    log(case=k, op='update', http=code, version=g['version_no'], readback='OK' if not bad else 'DIFF ' + ','.join(bad))
todo = [k for k in P if k not in done][:LIM]
with ThreadPoolExecutor(4) as p: list(p.map(one, todo))
R = [json.loads(l) for l in open(L)]; import collections
print(len(todo), 'done now;', collections.Counter((r['op'], r.get('readback') or r.get('why')) for r in R))
