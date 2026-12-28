#!/usr/bin/env python3
"""Rule 142 photograph before and after a TMS write, in about a minute (the full read takes 5): the named cases in EVERY run (searched with q=C<id>) plus every item of the feature's own run.
  TMS_API_KEY=dummy python3 tms_snapshot_fast.py snap <run_id> <case,case,...> out.json      (read-only)
  python3 tms_snapshot_fast.py compare before.json after.json                                 (exit 1 if an entry or a result is gone)
Same format as tms_results_snapshot.py. The q= search was proven equal to the full read on 23 Dec 2026 (594 of 594 entries)."""
import sys, json, os, threading
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def snap(run, cases, out):
    from tms_client import TMS
    loc = threading.local()
    def T():
        if not hasattr(loc, 't'): loc.t = TMS()
        return loc.t
    def one(r):
        res = {}
        full = r['id'] == run or (r['counts'].get('total') or 0) <= 250 * len(cases)  # whichever needs fewer calls: every page of the run, or one search per case
        items = T().get_all('/runs/%d/items' % r['id']) if full else [x for c in cases for x in T().get_all('/runs/%d/items' % r['id'], {'q': 'C%d' % c})]
        for it in {x['id']: x for x in items}.values():
            if it['case_id'] not in cases and r['id'] != run: continue
            rec = {'run': r['id'], 'case': it['case_id'], 'status': it['current_status'], 'latest': it['latest_result'], 'assigned_to': it['assigned_to'], 'case_version_id': it['case_version_id'], 'results': []}
            if it['latest_result']: rec['results'] = it['id']
            res[str(it['id'])] = rec
        return r, res
    def results(iid):
        return iid, [{k: x.get(k) for k in ('id', 'status', 'comment', 'defects', 'created_at', 'created_by')} for x in T().get_all('/run-items/%d/results' % iid)]
    s = {'section': None, 'tms_folder': None, 'cases': sorted(cases), 'runs': {}, 'items': {}, 'case_state': {}}
    def cs(c):
        d = T().case(c); d = d.get('data', d); return str(c), {k: d.get(k) for k in ('version_no', 'updated_by', 'updated_at', 'section_id', 'deleted_at')}
    with ThreadPoolExecutor(12) as ex: s['case_state'] = dict(ex.map(cs, cases))
    runs = T().get_all('/projects/1/runs')
    with ThreadPoolExecutor(12) as ex:
        for r, res in ex.map(one, runs):
            s['items'].update(res)
            if res: s['runs'][str(r['id'])] = {'name': r['name'], 'counts': r['counts'], 'is_closed': r['is_closed']}
        for iid, got in ex.map(results, [v['results'] for v in s['items'].values() if v['results']]): s['items'][str(iid)]['results'] = got
    json.dump(s, open(out, 'w'))
    print('DONE', len(runs), 'runs read;', len(s['runs']), 'hold these cases;', len(s['items']), 'entries;', sum(len(v['results']) for v in s['items'].values()), 'results')

def compare(a, b):
    a, b = json.load(open(a)), json.load(open(b)); A, B = a['items'], b['items']
    gone = [k for k in A if k not in B]; lost = [k for k in A if k in B and any(r not in B[k]['results'] for r in A[k]['results'])]
    print('entries', len(A), '->', len(B), '| gone', gone, '| entries that lost a result', lost)
    print('new entries by run', {r: n for r in {v['run'] for v in B.values()} if (n := sum(1 for k, v in B.items() if k not in A and v['run'] == r))})
    for k in A:
        if k in B and A[k] != B[k]: print('  changed: run %s C%s' % (A[k]['run'], A[k]['case']), [f for f in A[k] if A[k][f] != B[k][f]], 'status', A[k]['status'], '->', B[k]['status'])
    for c in a['case_state']: print('  C%s v%s -> v%s' % (c, a['case_state'][c]['version_no'], b['case_state'].get(c, {}).get('version_no')))
    print('Every change listed must be one you made; anything else is another session (check ops.jsonl) or a fault.'); return 1 if gone or lost else 0

if __name__ == '__main__':
    if len(sys.argv) == 5 and sys.argv[1] == 'snap': snap(int(sys.argv[2]), [int(x) for x in sys.argv[3].split(',')], sys.argv[4])
    elif len(sys.argv) == 4 and sys.argv[1] == 'compare': sys.exit(compare(sys.argv[2], sys.argv[3]))
    else: sys.exit(__doc__)
