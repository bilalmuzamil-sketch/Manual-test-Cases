#!/usr/bin/env python3
"""look.py — the round so far: what ran, what stopped, what is new against the last round, and (with -v) every line a person must look at, with its picture and the words of the last round as a help. Reads files only.
Usage: look.py [-v] [group or test numbers …]   groups as in lists.json (print, credit, quickbooks …); nothing = all"""
import collections, glob, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); R = H + '/../../run70/'; P = json.load(open(H + '/lists.json')); S = '/tmp/claude-0/shipto/r32.start'
if not os.path.exists(S): sys.exit('round r32 has not started')
t0 = float(open(S).read()); A = [a for a in sys.argv[1:] if a != '-v'] or list(P['groups']); W = [i for a in A for i in (P['groups'][a]['tests'] if a in P['groups'] else [a])]; new, old = {}, {}
for f in glob.glob('/tmp/claude-0/out/st-g*/*/result.json'):
    m = re.search(r'c(\d{8})/', f)
    if '/st-g91' in f or '/st-g92' in f or not m or m.group(1) not in W: continue   # 91, 92: control runs with one wrong letter on purpose
    t = os.path.getmtime(f); d = new if t > t0 else old; i = m.group(1)
    if i not in d or t > d[i][0]: d[i] = (t, f)
J = {n: json.load(open(f'{R}judged-{n}.json')) if os.path.exists(f'{R}judged-{n}.json') else {} for n in ('r32', 'r31', 'staging')}
key = lambda l: (l['step'], l.get('k'), l['exp'][:40]); st = collections.Counter(); ver = collections.Counter(); out = []
for i in W:
    if i not in new: continue
    f = new[i][1]; j = json.load(open(f)); lg = '/tmp/claude-0/' + f.split('/')[-3] + '.log'; v = re.findall(r'app-version=(\S+)', open(lg, errors='replace').read()) if os.path.exists(lg) else ['?']; ver[v[-1] if v else '?'] += 1
    if j.get('stopped'): st['stopped'] += 1; out.append(f"{i} STOPPED {j['stopped'][:200]}\n   log {lg}"); continue
    B = [l for l in j['lines'] if l['st'] != 'ok']
    if not B: st['all lines proved by the screen'] += 1; continue
    o = {key(l): l['st'] for l in json.load(open(old[i][1])).get('lines', [])} if i in old else {}; N = [l for l in B if o.get(key(l)) in (None, 'ok')]
    st['new against the last round' if N else 'to look at, as in the last round'] += 1
    for l in (B if '-v' in sys.argv else N):
        k = f"{l['step']}.{l.get('k')}"
        if k in J['r32'].get(i, {}): continue
        out.append(f"{i} {k} {l['st']}{' NEW' if l in N else ''} {os.path.dirname(f)}/step-{l['step']}.png\n   EXPECTED {(l.get('was') or l['exp'])[:300]}\n   SEEN     {str(l.get('seen'))[:300]}\n   LAST     {(next((v[i][k] for n, v in J.items() if n != 'staging' and k in v.get(i, {})), '') or J['staging'].get(i, {}).get(k) or '')[:300]}")
print(len(W), 'tests ·', len(new), 'with a result ·', dict(st), '· versions', dict(ver)); print('\n'.join(out))
