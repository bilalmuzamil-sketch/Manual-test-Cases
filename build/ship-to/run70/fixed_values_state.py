#!/usr/bin/env python3
"""fixed_values_state.py — which of the reworded Ship To tests ran right with their new words (newest result.json per test in /tmp/claude-0/out/st-g*fv*): prints the right ones (--ids: only their numbers, for edit_fixed_values.py --apply --only) and, for the others, what differs. 30 Dec 2026."""
import glob, json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); O = {str(o['id']): o for o in json.load(open(f'{H}/../proposed-fixed-values-1230.json')) if o['changes'] and o['auto'] != 3}; B = {}
for p in glob.glob('/tmp/claude-0/out/st-*fv*/*/result.json'):
    r = json.load(open(p)); i = str(r['id'])
    if i in O and (i not in B or os.path.getmtime(p) > B[i][0]): B[i] = (os.path.getmtime(p), r, p)
DESIGN = {str(o['id']) for o in json.load(open(f'{H}/../e2e/cases/18.json'))}; EYE = set(json.load(open(f'{H}/fixed_values_eye.json'))) if os.path.exists(f'{H}/fixed_values_eye.json') else set()   # design tests: "seen" words are judged in their own design round; EYE = looked at by hand
ok, bad = [], []
for i, (_, r, p) in B.items():
    new = [c['new'] for c in O[i]['changes']]; have = r['text']['steps'] + [e for v in r['text']['exp'].values() for e in v] if 'text' in r else []
    n = sum(len(v) for v in r['text']['exp'].values()) if 'text' in r else 0; miss = [w for w in new if w not in have]
    (ok if not r.get('stopped') and n and len(r['lines']) >= n and all(l['st'] == 'ok' or (i in DESIGN and l['st'] in ('seen', 'look')) or f"{i} {l['step']}.{l['k']}" in EYE for l in r['lines']) and not miss else bad).append((i, r.get('stopped') or [(l['step'], l['k'], l['st'], l['was'][:140], str(l.get('got'))[:140]) for l in r['lines'] if l['st'] != 'ok'][:3], f'{len(r["lines"])} of {n} lines', 'old words' if miss else '', p))
if '--ids' in sys.argv: print(','.join(x[0] for x in ok))
else: print('right', len(ok), 'other', len(bad), 'not run', len(O) - len(ok) - len(bad)); [print(*b[:4]) for b in bad]
