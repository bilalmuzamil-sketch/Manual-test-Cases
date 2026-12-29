#!/usr/bin/env python3
"""words.py — old and new lines of every test whose words differ from the copy the scripts were last prepared for (prepared-cases.json; first use: the committed cases.json). Usage: words.py [ids]"""
import difflib, json, os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); P = H + '/prepared-cases.json'
A = json.load(open(P)) if os.path.exists(P) else json.loads(subprocess.run(['git', 'show', 'HEAD:./cases.json'], cwd=H, capture_output=True, text=True).stdout); A = {c['id']: c for c in A}; B = {c['id']: c for c in json.load(open(H + '/cases.json'))}
flat = lambda c: [c['title'], 'section ' + c['area']] + ['P ' + p for p in c['pre']] + [f'{i}. {s}' for i, s in enumerate(c['steps'], 1)] + [f'  {k} => {l}' for k, v in c['exp'].items() for l in v]
want = sys.argv[1:]
for i, b in B.items():
    if want and i not in want: continue
    if i not in A: print(f'\n## {i} NEW'); print('\n'.join('+ ' + l for l in flat(b))); continue
    d = [l for l in difflib.ndiff(flat(A[i]), flat(b)) if l[0] in '+-']
    if d: print(f"\n## {i} {b['title']} [{b['area'][:30]}]"); print('\n'.join(d))
for i in A:
    if i not in B and not want: print(f"\n## {i} no longer in the run: {A[i]['title']}")
