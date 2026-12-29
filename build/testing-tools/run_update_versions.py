#!/usr/bin/env python3
"""run_update_versions.py — bring every test of a TMS run to the NEWEST wording of its case ("update to the latest version" in the run), so a tester reading the run sees the present words, before a new round starts.
29 Dec 2026: another session reworded about 330 Technician Production tests; run 90 still showed the old words. Changes no test case and no result; retired/skipped tests and Vladimir's are left alone.
Usage: run_update_versions.py --run 90            list only, write nothing
       run_update_versions.py --run 90 --apply    save the state of every test (status, number of results, newest result), update in groups of 50, compare: a lost or changed result = exit 1, nothing more is updated"""
import argparse, concurrent.futures as cf, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import tms_prefix_sweep as t
a = argparse.ArgumentParser(); a.add_argument('--run', type=int, required=True); a.add_argument('--apply', action='store_true'); a = a.parse_args()
I = t.items(a.run)
if len(I) < 10: sys.exit(f'only {len(I)} tests read: the test system did not answer as it should')
def newest(i):
    r = t.c(f"/run-items/{i['id']}/results")
    if 'data' not in r: r = t.c(f"/run-items/{i['id']}/results")
    d = r['data']; return i['id'], (i.get('current_status'), len(d), max((x['id'] for x in d), default=0))
old = [i for i in I if i.get('is_latest_version') is False and i.get('current_status') != 6 and i.get('created_by') not in t.VLADIMIR]
print(f"run {a.run}: {len(I)} tests, {len(old)} show an older wording"); 
if not a.apply or not old: sys.exit(0)
with cf.ThreadPoolExecutor(6) as ex: b = dict(ex.map(newest, old))
for k in range(0, len(old), 50):
    g = old[k:k + 50]; r = t.c(f'/runs/{a.run}/items/update-version', 'POST', {'case_ids': [i['case_id'] for i in g]})
    J = {i['id']: i for i in t.items(a.run)}; miss = [i['id'] for i in old if i['id'] not in J]
    with cf.ThreadPoolExecutor(6) as ex: n = dict(ex.map(newest, [J[i['id']] for i in g if i['id'] in J]))
    bad = [q for q in n if n[q] != b[q]]
    if miss or bad: print('STOPPED: missing', miss, 'changed', [(q, b[q], n[q]) for q in bad], str(r)[:300]); sys.exit(1)
    print(f'{k + len(g)} of {len(old)} updated, results unchanged', flush=True)
left = [i['case_id'] for i in t.items(a.run) if i.get('is_latest_version') is False and i.get('current_status') != 6 and i.get('created_by') not in t.VLADIMIR]
print('still older:', left)
