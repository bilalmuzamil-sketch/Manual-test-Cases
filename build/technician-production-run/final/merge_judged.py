#!/usr/bin/env python3
"""merge_judged.py — joins the helpers' judged-part1..4.json and cleared-part1..4.json into judged.json and cleared.json. Refuses: two different texts for one line, an unknown test or line, a test in hold.json being cleared, an empty or lazy text ("ok"). Nothing is written when something is refused."""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); J = lambda f, d: json.load(open(f'{H}/{f}')) if os.path.exists(f'{H}/{f}') else d
C = {c['id']: c for c in J('cases.json', [])}; j, c, hold, bad = J('judged.json', {}), J('cleared.json', []), J('hold.json', {}), []
for k in (1, 2, 3, 4):
    for i, L in J(f'judged-part{k}.json', {}).items():
        for l, t in L.items():
            s, n = l.split('.')
            if i not in C or int(n) > len(C[i]['exp'].get(s, [])): bad.append(f'part {k}: {i} has no line {l}')
            elif len(t.strip()) < 12: bad.append(f'part {k}: {i} {l}: say what the picture shows, not "{t}"')
            elif j.get(i, {}).get(l, t) != t: bad.append(f'part {k}: {i} {l} was judged with other words before')
            else: j.setdefault(i, {})[l] = t
    for i in J(f'cleared-part{k}.json', []):
        if i not in C: bad.append(f'part {k}: no test {i}')
        elif i in hold: bad.append(f'part {k}: {i} is on hold ({hold[i][:70]})')
        elif i not in c: c.append(i)
if bad: print('\n'.join(bad)); sys.exit('nothing written')
json.dump(j, open(H + '/judged.json', 'w'), indent=1, ensure_ascii=False); json.dump(sorted(c), open(H + '/cleared.json', 'w')); print(sum(map(len, j.values())), 'lines judged in', len(j), 'tests,', len(c), 'first runs cleared')
