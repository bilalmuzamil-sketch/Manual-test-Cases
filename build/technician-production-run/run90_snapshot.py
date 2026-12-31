"""run90_snapshot.py — 23 Dec 2026, copied from Bill To (QA lead: new tests go into the run "ensuring that no test result is lost"): save every run 90 item's id, case,
status and newest result id to <out>.json; with --compare <before.json> report any item that disappeared or whose status / newest result changed.
Usage: python3 run90_snapshot.py <out.json> [--compare <before.json>]"""
import json, sys, time
sys.path.insert(0, '../testing-tools'); import tms_prefix_sweep as t
snap = {}
from concurrent.futures import ThreadPoolExecutor
IT = t.items(90)
def read(it):   # 31 Dec 2026: a busy test system answers some requests with nothing, which looked like lost results: ask again until the newest result of the list is there, else stop
    want = (it.get('latest_result') or {}).get('id')
    for n in range(8):
        d = (t.c(f"/run-items/{it['id']}/results") or {}).get('data') or []
        if not want or any(r.get('id') == want for r in d): return d
        time.sleep(1 + 2 * n)
    sys.exit(f"{it['case_id']}: its results could not be read, no snapshot")
with ThreadPoolExecutor(5) as ex: RES = list(ex.map(read, IT))
for it, res in zip(IT, RES):
    newest = max(res, key=lambda r: r.get('created_at', '')) if res else {}
    snap[str(it['id'])] = {'case': it.get('case_id'), 'status': it.get('current_status'), 'results': len(res), 'newest': newest.get('id')}
json.dump(snap, open(sys.argv[1], 'w'), indent=0)
print(len(snap), 'items,', sum(v['results'] for v in snap.values()), 'results saved')
if '--compare' in sys.argv:
    b = json.load(open(sys.argv[sys.argv.index('--compare') + 1])); lost = [k for k in b if k not in snap]
    changed = [k for k in b if k in snap and (b[k]['status'], b[k]['newest'], b[k]['results']) != (snap[k]['status'], snap[k]['newest'], snap[k]['results'])]
    print('before', len(b), 'after', len(snap), '| missing', lost, '| changed', changed, '| new', [k for k in snap if k not in b])
