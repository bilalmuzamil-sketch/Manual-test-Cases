#!/usr/bin/env python3
"""revert_to.py — puts every test of run 70 back to the text (title, preconditions, steps, expected) it had at a given moment, read from the library's own version history (QA lead 25 Dec 2026: "I want all the test cases to be reverted into the state where you ended up testing and passing the last remaining test case").
Usage: python3 revert_to.py 2026-12-25T10:53:39 [--apply] [--only id,id]    first run versions_all.py. Present texts are saved in reverted-1225/<id>.json before anything is written; run results are not touched; every test is read back."""
import concurrent.futures as cf, html, json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); src = open(f'{H}/edit_1225.py').read().split('NL = ')[0]; E = type(sys)('E'); E.__file__ = f'{H}/edit_1225.py'; exec(compile(src, 'e', 'exec'), E.__dict__)
M = sys.argv[1]; A = '--apply' in sys.argv; only = sys.argv[sys.argv.index('--only') + 1].split(',') if '--only' in sys.argv else None; V = json.load(open('/tmp/claude-0/shipto/versions.json')); O = f'{H}/reverted-1225'; os.makedirs(O, exist_ok=True); F = ('title', 'preconditions', 'steps', 'expected')
same = lambda a, b: html.unescape(a or '') == html.unescape(b or '')
import time
def patch(i, ch):
    for k in range(6):
        r = E.c('PATCH', f'/cases/{i}', ch)
        if r.get('id') or r.get('data'): return
        time.sleep(3 + 2 * k)
def get(u, need):
    for k in range(8):
        try:
            r = E.c('GET', u); d = r.get('data', r)
            if all(x in d for x in need): return d
        except Exception: pass
        time.sleep(3 + 2 * k)
    raise RuntimeError('no full answer: ' + u)
def one(i):
    try: return one0(i)
    except Exception as e: return i, 'DIFF or error: ' + str(e)[:100]
def one0(i):
    v = V[i]; t = next(x for x in v if x['created_at'][:19] <= M)['version_no']
    if t == v[0]['version_no']: return i, 'unchanged since'
    d = get(f'/cases/{i}', F + ('version_no', 'created_by', 'automation_status')); w = get(f'/cases/{i}/versions/{t}', F)
    if d['version_no'] != v[0]['version_no']: return i, f"SKIPPED: changed by somebody since (version {d['version_no']})"
    if d['created_by'] == 2 or d['automation_status'] == 3: return i, 'SKIPPED: not ours to change'
    ch = {k: w[k] for k in F if not same(w.get(k), d.get(k))}
    if not ch: return i, 'text already the same'
    if not A: return i, 'to revert: ' + ', '.join(ch)
    p = f'{O}/{i}.json'; os.path.exists(p) or json.dump({k: d.get(k) for k in ('id', 'version_no') + F}, open(p, 'w'), indent=1)
    patch(i, ch); E.c('POST', '/runs/70/items/update-version', {'case_ids': [int(i)]}); z = get(f'/cases/{i}', F)
    return i, 'reverted' if all(same(z[k], w[k]) for k in F) else 'READ BACK DIFFERS'
with cf.ThreadPoolExecutor(4) as ex: R = list(ex.map(one, only or list(V)))
import collections; print(collections.Counter(s for _, s in R)); print([r for r in R if 'SKIP' in r[1] or 'DIFF' in r[1]][:10])
