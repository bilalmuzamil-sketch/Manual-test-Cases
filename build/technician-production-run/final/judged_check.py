#!/usr/bin/env python3
"""judged_check.py <round> [fail|look] — before posting a repeated round: every line that is taken from judged.json (written for an EARLIER run), with what THIS run saw beside it, so old values are not posted as new ones. Also names the open lines (no note yet)."""
import glob, json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); R = f'/tmp/claude-0/tp/final/{sys.argv[1]}'; want = sys.argv[2] if len(sys.argv) > 2 else ''; J = json.load(open(f'{H}/judged.json')); b = {}
for f in glob.glob(f'{R}/out/*/*/result.json'):
    j = json.load(open(f))
    if (j.get('lines') or j.get('stopped')) and (j['id'] not in b or os.path.getmtime(f) > b[j['id']][0]): b[j['id']] = (os.path.getmtime(f), j, os.path.dirname(f))
for i in sorted(b):
    _, j, d = b[i]
    if j.get('stopped'): continue
    for l in j['lines']:
        if l['st'] == 'ok' or (want and l['st'] != want): continue
        k = f"{l['step']}.{l['k']}"; n = J.get(i, {}).get(k); print(f"{i} {k} {l['st']}{'' if n else ' OPEN'}\n   EXP  {l['exp'][:330]}\n   SEEN {str(l.get('seen'))[:330]}" + (f"\n   NOTE {n[:330]}" if n else ''))
