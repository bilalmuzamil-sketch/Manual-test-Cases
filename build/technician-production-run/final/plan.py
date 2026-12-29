#!/usr/bin/env python3
"""plan.py — turns plan.json (one row per test, tests/94-plan) into the queue of the final round and proves it is complete: every test-site test of run 90 exactly once. Usage: plan.py [--hold id,id] [--zones zones.json] [--out queue.json]; without --out it only prints the proof and the listing.
Order: the "yesterday" halves of the two-day tests first (before that location's midnight) · new and reworked tests (so a script that needs a repair shows early) · everything else, one location at a time · tests that measure loading alone · the second halves · the 50,000-row test last."""
import collections, json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); P = json.load(open(H + '/plan.json')); a = sys.argv; opt = lambda k, d: a[a.index(k) + 1] if k in a else d
HOLD = [i for i in opt('--hold', '').split(',') if i]; Z = json.load(open(opt('--zones', ''))) if '--zones' in a else {}; SIZE = 9
C = [c for c in json.load(open(H + '/cases.json'))]; want = [c['id'] for c in C if c['site'] == 'test']; stg = [c['id'] for c in C if c['site'] == 'staging']; off = [c['id'] for c in C if c['site'] == 'hold']; PART = {i: int(k) for k, v in (json.load(open(H + '/bv.json')) if os.path.exists(H + '/bv.json') else {}).items() for i in v}
ids = [p['id'] for p in P]; twice = [i for i, n in collections.Counter(ids).items() if n > 1]; missing = [i for i in want if i not in ids and i not in HOLD]; extra = [i for i in ids if i not in want]; P = [p for p in P if p['id'] in want]   # extra = retired or moved to Staging since the plan was made: left out and named
OWN = {'fresh', 'TP Main'} | {f'TP S{n}' for n in (3, 5, 6, 7, 8, 9)} | {f'TP D{n}' for n in range(1, 9)} | {f'TP Location-{l}' for l in ('A', 'B', 'C')}
def zone(p): return 'MAIN' if p['at'] in OWN or p['at'] in ('TP Location-East',) else Z.get(p['at'], 'America/Los_Angeles')
Q = []
def add(name, ps, mode, **k):
    if ps: Q.append(dict(name=name, mode=mode, make=int(any(p['make'] for p in ps)), ids=[p['id'] for p in ps], tz=k.pop('tz', zone(ps[0])), at=ps[0]['at'] if ps[0]['at'] not in ('fresh',) else 'TP Main', sec=sum(p['sec'] + 6 + (22 if p['make'] else 0) for p in ps) + 60, **k))
live = [p for p in P if p['id'] not in HOLD]; by = collections.defaultdict(list); [by[p['kind']].append(p) for p in live]
def chunks(ps, tag):
    g = collections.defaultdict(list)
    for p in ps: g[(zone(p), p['at'])].append(p)
    small = collections.defaultdict(list)
    for (z, l), v in sorted(g.items(), key=lambda t: -len(t[1])):
        v.sort(key=lambda p: p['need'])
        while len(v) >= SIZE: small[z].append(v[:SIZE]); v = v[SIZE:]
        if v:
            for s in small[z]:
                if len(s) + len(v) <= SIZE + 1: s += v; break
            else: small[z].append(v)
    n = 0
    for z in small:
        for v in small[z]: n += 1; add(f'{tag}{n:02d}', v, 'run', need=max(p['need'] for p in v))
# 29 Dec 2026, his order: 10006378 alone and first · three easy tests · the two-day tests · failed before · never run · changed words · the others
first = [p for p in by['normal'] if p['id'] in ('10006201', '10006214', '10006223')]; rest = [p for p in by['normal'] if p not in first]; grp = lambda *k: [p for p in rest if PART.get(p['id'], 6) in k]
add('csv50k', by['last'], 'last'); add('first', first, 'run', need=0); add('night1', by['night'], 'day-1', tz='NIGHT'); add('late1', by['late'], 'make'); chunks(grp(1, 2, 3), 'two'); chunks(grp(4), 'new'); chunks(grp(5), 'chg'); add('shop', by['shop'], 'shop', tz='America/Los_Angeles'); chunks(grp(6), 'run')
chunks(by['noon'], 'noon')
for i, z in enumerate(sorted({zone(p) for p in by['alone']})): add(f'alone{i + 1}', [p for p in by['alone'] if zone(p) == z], 'alone')
chunks(by['waitdev'], 'wait'); add('late2', by['late'], 'late'); add('night2', by['night'], 'day0', tz='NIGHT', need=max([p['need'] for p in by['night']] or [0]))
inq = collections.Counter(i for q in Q if q['name'] not in ('night1', 'late1') for i in q['ids']); notin = [i for i in want if i not in inq and i not in HOLD]; dbl = [i for i, n in inq.items() if n > 1]; t = sum(q['sec'] for q in Q)
print(f"run 90: {len(want)} test-site tests, {len(stg)} Staging tests and {len(off)} on hold (not run now) | in the plan {len(ids)}, twice {twice}, missing {missing}, no longer in the run {extra} | in the queue {len(inq)} + held {len([h for h in HOLD if h in want])}, twice {dbl}, missing {notin} | {len(Q)} groups, about {t / 3600:.1f} h of work = {t / 3600 / 2 * 1.08:.1f} h with 2 lanes, {t / 3600 / 3 * 1.12:.1f} h with 3")
if '--list' in a: [print(f"{q['name']:8} {q['mode']:6} {q['tz'][:20]:20} {q['at'][:28]:28} {len(q['ids']):3} tests {q['sec'] // 60:3} min  {' '.join(q['ids'])}") for q in Q]
if '--out' in a: json.dump(Q, open(opt('--out', ''), 'w'), indent=0)
json.dump(sorted({p['id'] for p in P if p['why'] == 'new' or p['own']}), open(H + '/firstrun.json', 'w'))
sys.exit(1 if twice or missing or dbl or notin else 0)
