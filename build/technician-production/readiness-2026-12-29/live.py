"""Readiness check of every live test of run 90 before build verification (read only): fetches the live text and writes it where tester_readiness_check.py reads it."""
import sys, json, time; sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools')
from concurrent.futures import ThreadPoolExecutor
from tms_client import TMS
D = '/home/user/Manual-test-Cases/build/technician-production/readiness-2026-12-29/'; S = '/tmp/claude-0/s/009377708766/scratchpad/'
snap = json.load(open(D + '../tms-2026-12-29b/snap-after.json')); ids = [int(i) for i in snap['cases']]
def get(i):
    for k in range(5):
        try:
            c = TMS().case(i); c = c.get('data', c)
            if c.get('id') == i: return c
        except Exception: pass
        time.sleep(1 + k)
    raise SystemExit('cannot read %d' % i)
C = list(ThreadPoolExecutor(8).map(get, ids)); json.dump(C, open(S + 'live443.json', 'w'))
drift = [c['id'] for c in C if c['version_no'] != snap['cases'][str(c['id'])]['version_no'] or c['section_id'] != snap['cases'][str(c['id'])]['section_id']]
json.dump({str(c['id']): {'fields': {k: c.get(k) for k in ('title', 'preconditions', 'steps', 'expected')}} for c in C}, open(D + 'authoring/proposals.json', 'w'))
print('read', len(C), 'changed since this morning', drift)
