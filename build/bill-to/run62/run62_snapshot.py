"""run62_snapshot.py — 12 Dec 2026 (QA lead: new tests go into the run "ensuring that no test result is lost"): save every run 62 item's id, case,
status and newest result id to <out>.json; with --compare <before.json> report any item that disappeared or whose status / newest result changed.
Usage: python3 run62_snapshot.py <out.json> [--compare <before.json>]"""
import json, sys
sys.path.insert(0, '../../testing-tools'); import tms_prefix_sweep as t
snap = {}
for it in t.items(62):
    res = t.c(f"/run-items/{it['id']}/results").get('data', [])
    newest = max(res, key=lambda r: r.get('created_at', '')) if res else {}
    snap[str(it['id'])] = {'case': it.get('case_id'), 'status': it.get('current_status'), 'results': len(res), 'newest': newest.get('id')}
json.dump(snap, open(sys.argv[1], 'w'), indent=0)
print(len(snap), 'items,', sum(v['results'] for v in snap.values()), 'results saved')
if '--compare' in sys.argv:
    b = json.load(open(sys.argv[sys.argv.index('--compare') + 1])); lost = [k for k in b if k not in snap]
    changed = [k for k in b if k in snap and (b[k]['status'], b[k]['newest'], b[k]['results']) != (snap[k]['status'], snap[k]['newest'], snap[k]['results'])]
    print('before', len(b), 'after', len(snap), '| missing', lost, '| changed', changed, '| new', [k for k in snap if k not in b])
