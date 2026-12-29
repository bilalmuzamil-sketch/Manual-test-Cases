#!/usr/bin/env python3
"""final/diff.py — every difference in words between the tests as they read now (final/cases.json) and the copy the scripts were made for and run with on 27/28 Dec (../cases.json, its last committed state): final/DIFF.md. New tests are only listed."""
import json, os, collections
H = os.path.dirname(os.path.abspath(__file__)); A = {c['id']: c for c in json.load(open(H + '/../cases.json'))}; B = {c['id']: c for c in json.load(open(H + '/cases.json'))}; import difflib
def flat(c): return [('title', c['title'])] + [('pre', p) for p in c['pre']] + [(f'step {i}', s) for i, s in enumerate(c['steps'], 1)] + [(f'expected {k}', l) for k, v in c['exp'].items() for l in v]
o = ['# Words that changed since the copy the scripts ran with', '']; n = collections.OrderedDict()
for i, b in B.items():
    if i not in A: continue
    a = flat(A[i]); c = flat(b); s = difflib.SequenceMatcher(None, [f'{x[1]}' if x[0] in ('title', 'pre') else f'{x[0].split()[0]}|{x[1]}' for x in a], [f'{x[1]}' if x[0] in ('title', 'pre') else f'{x[0].split()[0]}|{x[1]}' for x in c], autojunk=False); L = []
    for t, i1, i2, j1, j2 in s.get_opcodes():
        if t != 'equal': L += [f'- was ({x[0]}): {x[1]}' for x in a[i1:i2]] + [f'- **now** ({x[0]}): {x[1]}' for x in c[j1:j2]]
    if L: n[i] = L; o += [f"## C{i} {b['title']}"] + L + ['']
new = [i for i in B if i not in A]; gone = [i for i in A if i not in B]
o[1:1] = ['', f'{len(B)} tests now · {len(new)} new without a script: {", ".join(new)} · {len(gone)} no longer in the run: {", ".join(gone)} · {len(n)} with other words: {", ".join(n)}']
open(H + '/DIFF.md', 'w').write('\n'.join(o) + '\n'); print(len(new), 'new;', len(gone), 'gone', gone, ';', len(n), 'reworded')
