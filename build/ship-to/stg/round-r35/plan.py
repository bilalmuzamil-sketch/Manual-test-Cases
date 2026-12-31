#!/usr/bin/env python3
"""plan.py — which tests round r35 runs and what is left of them. Reads lists.json (nothing on a site or in the test system).
Usage: plan.py check                 what would run, by group and by lane, minutes with 1 to 4 browsers; exit 1 when a list is wrong
       plan.py pool first|second     the jobs of a phase that are not done yet, one per line (run.sh)
       plan.py ids <lane>|all        the tests of a lane that are not done yet
       plan.py open                  tests that should have a result of their own and have none on this version
A test is done when it finished after /tmp/claude-0/shipto/r35.start and its own log shows the version VER. ONLY="print credit" = only these groups."""
import csv, glob, heapq, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); P = json.load(open(H + '/lists.json')); VER = os.environ.get('VER', '16c3ca9'); ST = '/tmp/claude-0/shipto/r35.start'
G = {g: v['tests'] for g, v in P['groups'].items()}; ONLY = os.environ.get('ONLY', '').split() or list(G); bad = [g for g in ONLY if g not in G]
if bad: sys.exit(f'no such group: {bad}; groups: {list(G)}')
WANT = {i for g in ONLY for i in G[g]}
CASES = {}
for f in sorted(glob.glob(H + '/../../e2e/cases/[0-8][0-9].json')):
    for c in json.load(open(f)): CASES[c['id']] = (os.path.basename(f)[:2], c['title'])
def done():
    D = set()
    if not os.path.exists(ST): return D
    t0 = float(open(ST).read())
    for f in glob.glob('/tmp/claude-0/out/st-g*/*/result.json'):
        if os.path.getmtime(f) <= t0: continue
        j = json.load(open(f)); lg = '/tmp/claude-0/' + f.split('/')[-3] + '.log'; v = re.findall(r'app-version=(v[0-9.]+-[0-9a-f]+)', open(lg, errors='replace').read()) if os.path.exists(lg) else []
        if not j.get('stopped') and v and VER in v[-1]: D.add(j['id'])
    return D
def left(lane, D): return [i for i in P['lanes'].get(lane, []) if i in WANT and i not in D]
def batches(lane, D):   # four tests of one section together, as lanes_new_tester.sh does; the longest first
    B = {}
    for i in left(lane, D): B.setdefault(CASES[i][0], []).append(i)
    L = [v[k:k + 4] for v in B.values() for k in range(0, len(v), 4)]; return sorted(L, key=lambda b: -sum(P['minutes'][i] for i in b))
def chains(D): return [n for n, ls in (('US', ('us_report', 'us', 'us_old')), ('CA', ('ca', 'ca_old')), ('RD', ('release_day',)), ('PT', ('portal',)), ('SP', ('spare',))) if any(i in WANT for l in ls for i in P['lanes'][l])]
def span(jobs, n):   # jobs in this order on n browsers
    q = [0.0] * n
    for m in jobs: heapq.heapreplace(q, q[0] + m)
    return max(q)
def minutes(n):
    M = P['minutes']; s = lambda ls: sum(M[i] for l in ls for i in P['lanes'][l] if i in WANT); wait = 10 if 'quickbooks' in ONLY else 0   # the tax report of QuickBooks is read before and after four US tests
    one = [x for x in (s(('us_report', 'us', 'us_old')) + wait, s(('ca', 'ca_old')), s(('release_day',)), s(('portal',)), s(('spare',)) + (1 if s(('spare',)) else 0)) if x]
    a = span(one + [sum(M[i] for i in b) + .3 for b in batches('first', set())], n); solo = s(('solo', 'last')) + 1; b = [sum(M[i] for i in x) + .3 for x in batches('second', set())]
    return a, max(solo, span(b, n - 1) if b else 0) if n > 1 else solo + sum(b)
if __name__ == '__main__':
    what = sys.argv[1]
    if what == 'pool':
        D = done(); ph = sys.argv[2]
        if ph == 'first': print('\n'.join('C ' + c for c in chains(D)))
        for k, b in enumerate(batches(ph, D)): print(f"T r35{'a' if ph == 'first' else 'b'}{k:02d} {','.join(b)}")
    elif what == 'open':   # portal, release day and old QuickBooks documents leave pictures, no result file
        D = done(); print(' '.join(i for l in P['lanes'] if l not in ('read_only', 'release_day', 'last') for i in left(l, D) if i not in ('10005777', '10005778', '10005779')) or 'none')
    elif what == 'ids':
        D = done(); print(' '.join(i for l in (P['lanes'] if sys.argv[2] == 'all' else [sys.argv[2]]) for i in left(l, D)))
    else:
        allg = [i for v in G.values() for i in v]; alll = [i for v in P['lanes'].values() for i in v]; run = {r['case'] for r in csv.DictReader(open(H + '/../../run70/PLAN.csv')) if r['status'] != 'Skipped'}
        err = [f'twice in a group: {sorted({i for i in allg if allg.count(i) > 1})}'] * (len(allg) != len(set(allg))) + [f'twice in a lane: {sorted({i for i in alll if alll.count(i) > 1})}'] * (len(alll) != len(set(alll))) + [f'group and lane differ: {sorted(set(allg) ^ set(alll))}'] * (set(allg) != set(alll)) + [f'not in run 70: {sorted(set(allg) - run)}'] * bool(set(allg) - run) + [f'no words: {sorted(set(allg) - set(CASES))}'] * bool(set(allg) - set(CASES))
        D = done(); print(f'{len(WANT)} tests of {len(run)} in run 70 · done already on {VER}: {len(D & WANT)}')
        for g in ONLY: print(f'  {g:14} {len(G[g]):3}  {P["groups"][g]["why"]}')
        print('how they run:', ' · '.join(f'{l} {len(left(l, D))}' for l in P['lanes'] if left(l, D)))
        for n in (1, 2, 3, 4): a, b = minutes(n); print(f'  {n} browser{"s" if n > 1 else ""}: about {a + b:.0f} minutes ({a:.0f} + {b:.0f})')
        if '-v' in sys.argv: [print(' ', g, i, CASES[i][0], CASES[i][1]) for g in ONLY for i in G[g]]
        print('\n'.join('WRONG ' + e for e in err) or 'lists: right'); sys.exit(1 if err else 0)
