"""Technician Production: put the new build and date in the "Last checked" line of the QA-site tests verified again on it. Nothing else in a test changes.
usage: tms_restamp.py [write] [part/of]   Skipped: staging tests, tests on hold, and SKIP (the report is switched off for a newly made organization)."""
import sys, re, json; from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, 'build/bill-to-bv/tms'); from tms_client import TMS
W = 'write' in sys.argv; p, of = map(int, next((a for a in sys.argv if re.match(r'\d+/\d+$', a)), '1/1').split('/')); SKIP = {10006198, 10006205, 10006351, 10008098}
OLD = re.compile(r'Last checked against build v26\.50\.1-9c5014a \(QA site sv13755\) on 12/2[56]/2026\.'); NEW = 'Last checked against build v26.52.3-c7d8395 (QA site sv13755) on 12/26/2026.'
C = json.load(open(sys.argv[1])); C = C if isinstance(C, list) else list(C.values()); t = TMS()
def one(c):
    i = c['id']
    if i in SKIP or len(OLD.findall(c['expected'] or '')) != 1: return 'skipped', i
    n = t.case(i)
    if n['created_by'] != 4 or n['automation_status'] == 3: return 'not ours or automated', i
    if NEW in n['expected']: return 'done already', i
    if any(n[f] != c[f] for f in ('title', 'preconditions', 'steps', 'expected')): return 'CHANGED BY SOMEONE', i
    e = OLD.sub(NEW, n['expected'])
    if not W: return 'would write', i
    t.update_case(i, {'expected': e}); b = t.case(i); s = lambda x: re.sub(r'<[^>]+>', ' ', x).split()
    return ('written' if s(b['expected']) == s(e) and all(s(b[f]) == s(n[f]) for f in ('preconditions', 'steps')) else 'READ BACK DIFFERS'), i
out = {}
with ThreadPoolExecutor(4) as x:
    for k, i in x.map(one, sorted(C, key=lambda c: c['id'])[p - 1::of]): out.setdefault(k, []).append(i)
for k, v in out.items(): print(k, len(v), v if len(v) < 20 else '')
