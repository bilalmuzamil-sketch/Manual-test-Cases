#!/usr/bin/env python3
"""summary.py [name-pattern] [-v] — newest result.json per test from /tmp/claude-0/out/tp-*: counts, and every line that is not ok."""
import glob, json, os, re, sys
pat = next((a for a in sys.argv[1:] if not a.startswith('-')), ''); v = '-v' in sys.argv; best = {}
for f in glob.glob(f"/tmp/claude-0/tp/final/{os.environ['TP_ROUND']}/out/*/*/result.json" if os.environ.get('TP_ROUND') else '/tmp/claude-0/out/tp-*/*/result.json'):
    if pat and not re.search(pat, f): continue
    j = json.load(open(f)); k = j['id']
    if k not in best or os.path.getmtime(f) > os.path.getmtime(best[k][0]): best[k] = (f, j)
n = dict(clean=0, look=0, fail=0, stopped=0)
for k, (f, j) in sorted(best.items(), key=lambda t: t[0]):
    bad = [l for l in j['lines'] if l['st'] == 'fail']; lk = [l for l in j['lines'] if l['st'] == 'look']; s = 'stopped' if j.get('stopped') else 'fail' if bad else 'look' if lk else 'clean'; n[s] += 1
    if s == 'clean' and not v: continue
    print(k, s.upper(), j['title'][:80], '·', f.split('/')[-3]); 
    if j.get('stopped'): print('    STOP', j['stopped'][:260].replace('\n', ' '))
    for l in bad: print(f"    FAIL {l['step']}.{l['k']} {l['exp'][:170]} → {l.get('seen', '')[:260]}")
    if '-l' in sys.argv: [print(f"    look {l['step']}.{l['k']} {l['exp'][:200]}") for l in lk]
print(len(best), 'tests', n)
