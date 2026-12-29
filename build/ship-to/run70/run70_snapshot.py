"""run70_snapshot.py — 23 Dec 2026, copied from Bill To (QA lead: new tests go into the run "ensuring that no test result is lost"): save every run 70 item's id, case,
status and newest result id to <out>.json; with --compare <before.json> report any item that disappeared or whose status / newest result changed.
Usage: python3 run70_snapshot.py <out.json> [--compare <before.json>]"""
import json, sys
sys.path.insert(0, '../../testing-tools'); import tms_prefix_sweep as t
snap = {}
from concurrent.futures import ThreadPoolExecutor
import time
for k in range(8):   # refused ("too many requests") = an empty run: ask again; two readings must agree on the number of tests
    IT = t.items(70)
    if len(IT) > 500: break
    time.sleep(5 + 3 * k)
else: sys.exit(f'the run could not be read ({len(IT)} tests came back), nothing saved')
import time
def res(it):   # 29 Dec 2026: "too many requests" came back as an empty list and looked like 143 lost results: ask again, and stop rather than save a wrong picture
    for k in range(12):
        j = t.c(f"/run-items/{it['id']}/results")
        if isinstance(j, dict) and isinstance(j.get('data'), list): return j['data']
        time.sleep(3 + 2 * k)
    sys.exit(f"item {it['id']}: no answer after 12 tries ({str(j)[:150]}), nothing saved")
with ThreadPoolExecutor(4) as ex: RES = list(ex.map(res, IT))
for it, res in zip(IT, RES):
    newest = max(res, key=lambda r: r.get('created_at', '')) if res else {}
    snap[str(it['id'])] = {'case': it.get('case_id'), 'status': it.get('current_status'), 'results': len(res), 'newest': newest.get('id')}
json.dump(snap, open(sys.argv[1], 'w'), indent=0)
print(len(snap), 'items,', sum(v['results'] for v in snap.values()), 'results saved')
if '--compare' in sys.argv:
    b = json.load(open(sys.argv[sys.argv.index('--compare') + 1])); lost = [k for k in b if k not in snap]
    changed = [k for k in b if k in snap and (b[k]['status'], b[k]['newest'], b[k]['results']) != (snap[k]['status'], snap[k]['newest'], snap[k]['results'])]
    print('before', len(b), 'after', len(snap), '| missing', lost, '| changed', changed, '| new', [k for k in snap if k not in b])
