"""Technician Production, 29 Dec 2026: the "Last checked" line on every READY test looked at again on v26.52.3-6efa9de. Nothing else in a test changes.
usage: tms_stamp_1229.py <all90.json> <ids.json> [write] [part/of]. NOT_WRITTEN = tests with an open finding (build/technician-production-bv/findings-2026-12-29.md)."""
import sys, re, json; from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, 'build/bill-to-bv/tms'); from tms_client import TMS, no_ending
W = 'write' in sys.argv; p, of = map(int, next((a for a in sys.argv if re.match(r'\d+/\d+$', a)), '1/1').split('/'))
NOT_WRITTEN = {10008616, 10008625, 10006378, 10008648, 10008610, 10008629, 10008647, 10006391, 10008627}
LINE = 'Last checked against build v26.52.3-6efa9de (QA site sv13755) on 12/29/2026.'; END = f'<p></p><p>{LINE}</p><p>AUTOMATION: READY</p>'
C = json.load(open(sys.argv[1])); C = {c['id']: c for c in (C if isinstance(C, list) else C.values())}; ids = [i for i in json.load(open(sys.argv[2])) if i not in NOT_WRITTEN]; t = TMS(); s = lambda x: re.sub(r'<[^>]+>', ' ', x or '').split()
def one(i):
    c, n = C[i], t.case(i)
    if n['created_by'] != 4 or n['automation_status'] == 3: return 'not ours or automated', i
    if LINE in n['expected']: return 'done already', i
    if any(s(n[f]) != s(c[f]) for f in ('title', 'preconditions', 'steps', 'expected')): return 'CHANGED BY SOMEONE', i
    if not re.search(r'<p>AUTOMATION: READY</p>\s*$', n['expected']): return 'not Ready', i
    e = no_ending(n['expected']) + END
    if 'Last checked' in no_ending(n['expected']): return 'TWO LINES', i
    if not W: return 'would write', i
    t.update_case(i, {'expected': e}); b = t.case(i)
    return ('written' if s(b['expected']) == s(e) and all(s(b[f]) == s(n[f]) for f in ('title', 'preconditions', 'steps')) else 'READ BACK DIFFERS'), i
out = {}
with ThreadPoolExecutor(4) as x:
    for k, i in x.map(one, sorted(ids)[p - 1::of]): out.setdefault(k, []).append(i)
for k, v in out.items(): print(k, len(v), v if len(v) < 30 else '')
