#!/usr/bin/env python3
"""Rule 125 guard — no run may ever lose a result because of our activity (QA lead, 2026-12-10).

    python3 build/testing-tools/tms_results_guard.py snapshot <out.json> --runs 62,73      # before any write
    python3 build/testing-tools/tms_results_guard.py snapshot <out.json> --section 10000025  # every run holding that folder's tests
    python3 build/testing-tools/tms_results_guard.py snapshot <out.json> --runs 62,73 --only-section 10000025
                                     # only the entries of that folder tree's tests (the nightly runs hold the whole project:
                                     # 148k entries / 24k with results on 2026-12-10, too slow to read whole)
    python3 build/testing-tools/tms_results_guard.py compare  <out.json>                     # after the write: exit 1 on any loss

The snapshot records, for every entry of every run in scope: the case, its status and how many results it holds.
`compare` re-reads the same runs and fails (exit 1) if any entry that had a result is gone, holds fewer results,
or changed status. A failure means: stop, report it to the QA lead, and restore before doing anything else.
Read-only. Needs the TMS key (Rule 82: /tmp/tms/creds.json or TMS_API_KEY).
"""
import json, os, sys, threading
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'bill-to-bv', 'tms'))
from tms_client import TMS

def section_cases(t, root):
    def find(ns):
        for n in ns:
            if n['id'] == root: return n
            r = find(n.get('children') or [])
            if r: return r
    def walk(n):
        yield n['id']
        for c in n.get('children') or []:
            yield from walk(c)
    secs = set(walk(find(t.tree(1))))
    return {c['id'] for s in secs for c in t.get_all('/projects/1/cases', {'section_id': s})}

def runs_for_section(t, root):
    cases = section_cases(t, root)
    rids = [r['id'] for r in t.get_all('/projects/1/runs')]
    with ThreadPoolExecutor(WORKERS) as ex:
        hits = ex.map(lambda r: any(i['case_id'] in cases for i in _t().get_all('/runs/%d/items' % r)), rids)
        return [r for r, h in zip(rids, hits) if h]

_tl = threading.local()
def _t():
    # one client (one HTTP session) per worker thread; requests.Session is not shared across threads
    if not hasattr(_tl, 't'): _tl.t = TMS()
    return _tl.t

WORKERS = int(os.environ.get('GUARD_WORKERS', '8'))  # parallel reads (2026-12-10: sequential took >30 min for 30 runs)

def read(t, runs, only=None):
    snap = {}
    with ThreadPoolExecutor(WORKERS) as ex:
        per_run = list(ex.map(lambda r: (r, _t().get_all('/runs/%d/items' % r)), runs))
        jobs = [(r, it) for r, its in per_run for it in its if only is None or it['case_id'] in only]
        def one(job):
            r, it = job
            n = len(_t().get_all('/run-items/%d/results' % it['id'])) if it.get('latest_result') else 0
            return '%d:%d' % (r, it['case_id']), {'status': it['current_status'], 'results': n}
        for k, v in ex.map(one, jobs): snap[k] = v
    return snap

def main(a):
    t = TMS()
    if a[0] == 'snapshot':
        runs = [int(x) for x in a[a.index('--runs') + 1].split(',')] if '--runs' in a else runs_for_section(t, int(a[a.index('--section') + 1]))
        only = sorted(section_cases(t, int(a[a.index('--only-section') + 1]))) if '--only-section' in a else None
        s = read(t, runs, set(only) if only else None)
        json.dump({'runs': runs, 'only_cases': only, 'entries': s}, open(a[1], 'w'))
        print('snapshot: %d runs, %d entries, %d with results' % (len(runs), len(s), sum(1 for v in s.values() if v['results'])))
        return 0
    old = json.load(open(a[1]))
    now = read(t, old['runs'], set(old['only_cases']) if old.get('only_cases') else None); bad = []
    for k, v in old['entries'].items():
        if not v['results']: continue
        w = now.get(k)
        if w is None: bad.append((k, 'ENTRY GONE', v))
        elif w['results'] < v['results']: bad.append((k, 'RESULTS LOST', v, w))
        elif w['status'] != v['status'] and w['results'] == v['results']: bad.append((k, 'STATUS CHANGED WITHOUT A NEW RESULT', v, w))
    for b in bad: print('LOSS', *b)
    print('compare: %d entries with results checked, %d problems' % (sum(1 for v in old['entries'].values() if v['results']), len(bad)))
    return 1 if bad else 0

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
