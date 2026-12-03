# QA lead, 3 Dec 2026, question 1 "Option B": fix all 112 tests that have results (names and routes), with the last-checked line and
# AUTOMATION line. Guard: live version_no/updated_by equal the fresh read; not Vladimir's; not Automated. Run entries are NOT moved
# (their results stay on the version that was tested). Every write read back. Log: write2-log.jsonl.
import json, sys, os, time, html, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tms'))
from tms_client import TMS
D = os.path.dirname(os.path.abspath(__file__)); P = json.load(open(f'{D}/plan2.json')); I = json.load(open(f'{D}/plan2-info.json'))
done = {json.loads(l)['case'] for l in open(f'{D}/write2-log.jsonl')} if os.path.exists(f'{D}/write2-log.jsonl') else set()
t = TMS(); LOG = open(f'{D}/write2-log.jsonl', 'a')
def log(**k): k['at'] = time.strftime('%H:%M:%S', time.gmtime()); LOG.write(json.dumps(k) + '\n'); LOG.flush(); print(k)
norm = lambda h: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h or ''))).strip()
for k, f in P.items():
    if k in done: continue
    c = t.case(int(k))
    if c['version_no'] != I[k]['base_version'] or c['updated_by'] != I[k]['updated_by'] or c['automation_status'] == 3 or c['created_by'] == 2:
        log(case=k, op='skip', why='changed since the fresh read'); continue
    code, d = t.update_case(int(k), f); g = t.case(int(k)); bad = [x for x in f if norm(g.get(x)) != norm(f[x])]
    log(case=k, op='update', http=code, version=g['version_no'], readback='OK' if not bad else 'DIFF ' + ','.join(bad))
