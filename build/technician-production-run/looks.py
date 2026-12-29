#!/usr/bin/env python3
"""looks.py [ids] — for the newest run of each test: every expected line still to be judged by hand (look / fail) with the rows the report showed at that step, so it can be judged from the values (the picture is step-<n>.png in the printed folder)."""
import glob, json, sys, os
ids = set(sys.argv[1:]); RD = os.environ.get('TP_ROUND', ''); O = f'/tmp/claude-0/tp/final/{RD}/out/' if RD else '/tmp/claude-0/out/'; H = os.path.dirname(os.path.abspath(__file__)) + ('/final' if RD else ''); J = json.load(open(H + '/judged.json')) if os.path.exists(H + '/judged.json') else {}; new = {}
for f in glob.glob(O + ('*' if RD else 'tp-*') + '/*/result.json'):
    if '.make' in f: continue
    j = json.load(open(f)); t = os.path.getmtime(f)
    if j['lines'] and (j['id'] not in new or t > new[j['id']][0]): new[j['id']] = (t, f, j)
for i, (t, f, j) in sorted(new.items()):
    if ids and i not in ids: continue
    L = [l for l in j['lines'] if l['st'] != 'ok' and f"{l['step']}.{l['k']}" not in J.get(i, {})]
    if not L: continue
    print(f"\n## {i} {j['title']} [{j['tag']}] {os.path.dirname(f) if RD else os.path.dirname(f)[len(O):]}{' STOPPED ' + j['stopped'][:140] if j.get('stopped') else ''}")
    for l in L:
        print(f"  {l['step']}.{l['k']} {l['st']}: {l['exp']}" + (f"  → {l['seen']}" if l.get('seen') else ''))
        q = (j.get('other') or {}).get(str(l['step']))
        if q: print('     other report:', q['url'], q['chips']); print('     ', q.get('heads')); [print('     ', r) for r in q.get('rows', [])]
        g = j['grids'].get(str(l['step']))
        if g and (l['st'] == 'look' or ids):
            tg = 'TP-'; print('     heads:', ' | '.join(h for h in g['heads'] if h))
            for r in [r for r in g['rows'] if r['k'] != 'line' and (j['tag'] + ' ' in r['n'] or r['k'] == 'totals')][:4] + [r for r in g['rows'] if r['k'] == 'line'][:6]: print('     ', r['k'], r['n'], '·', ' | '.join(f"{k} {v}" for k, v in r['c'].items() if v and k not in ('technician',)), r.get('tag') or '')
