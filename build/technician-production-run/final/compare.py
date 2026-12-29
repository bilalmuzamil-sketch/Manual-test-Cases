#!/usr/bin/env python3
"""compare.py — the verdicts of this round beside those of 27/28 December (snapshot of the run taken before the start): what was Passed and is not proved now, what is new, what is still open. Reads only: <round>/snap-start.json, the newest result of each test, final/results/posted*.json. Writes final/COMPARE.md."""
import collections, glob, json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); RD = os.environ.get('TP_ROUND', 'final1'); R = f'/tmp/claude-0/tp/final/{RD}'; J = lambda f, d: json.load(open(f)) if os.path.exists(f) else d
ST = {1: 'Passed', 2: 'Blocked', 3: 'Untested', 4: 'Retest', 5: 'Failed', 6: 'Skipped'}; snap = {str(v['case']): v['status'] for v in J(R + '/snap-start.json', {}).values()}; jd = J(H + '/judged.json', {}); posted = {**{k: 'Passed' for k in J(H + '/results/posted.json', {})}, **{k: ST.get(v['status'], v['status']) for k, v in J(H + '/results/posted-hand.json', {}).items()}}; new = {}
for f in glob.glob(R + '/out/*/*/result.json'):
    j = J(f, {}); t = os.path.getmtime(f)
    if (j.get('lines') or j.get('stopped')) and (j['id'] not in new or t > new[j['id']][0]): new[j['id']] = (t, j, os.path.dirname(f))
o = []; n = collections.Counter()
for c in J(H + '/cases.json', []):
    if 'staging' in c['area'].lower(): continue
    i = c['id']; was = ST.get(snap.get(i), str(snap.get(i))); j = new.get(i, (0, None, ''))[1]
    if not j: now = 'no result'
    elif j.get('stopped'): now = 'stopped: ' + j['stopped'][:90]
    else: b = [f"{l['step']}.{l['k']}" for l in j['lines'] if l['st'] == 'fail' and f"{l['step']}.{l['k']}" not in jd.get(i, {})]; k = [f"{l['step']}.{l['k']}" for l in j['lines'] if l['st'] == 'look' and f"{l['step']}.{l['k']}" not in jd.get(i, {})]; now = 'does not match at ' + ', '.join(b) if b else 'a person looks at ' + ', '.join(k) if k else 'every line proved'
    now = posted.get(i, now); n[(was, now if now in ST.values() else now.split(' at ')[0].split(':')[0])] += 1
    if now != was: o.append(f"| C{i} | {c['title'][:90]} | {was} | {now} |")
open(H + '/COMPARE.md', 'w').write('# This round beside 27/28 December\n\nRun: https://tms.shopview.com/runs/90\n\n| Test | Title | Before | Now |\n|---|---|---|---|\n' + '\n'.join(o) + '\n'); print('before → now:', '; '.join(f'{a} → {b}: {k}' for (a, b), k in n.most_common())); print(len(o), 'tests differ, listed in final/COMPARE.md')
