"""audit90.py — second look at every Passed result of run 90 (like ship-to/run70/audit_passed.py): the newest result is ours, Passed, with all its pictures; the test's text in the library today is the text that was run; the run behind it has one line per expected line; every quoted word and amount of an expected line is in what the screen gave back. Lines left over go to /tmp/claude-0/tp/audit.json for reading by eye."""
import json, glob, os, re, collections, html, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from fetch_run90 import g, f as flat
P = json.load(open('results/posted.json')); J = json.load(open('judged.json')); C = {c['id']: c for c in json.load(open('cases.json'))}; best = {}
for f in glob.glob('/tmp/claude-0/out/tp-*/*/result.json'):
    if '.make' in f: continue
    j = json.load(open(f)); m = os.path.getmtime(f); n = sum(len(v) for v in C[j['id']]['exp'].values()) if j['id'] in C else -1
    if not j.get('stopped') and len(j['lines']) == n and all(l['st'] == 'ok' or f"{l['step']}.{l['k']}" in J.get(j['id'], {}) for l in j['lines']) and (j['id'] not in best or m > best[j['id']][0]): best[j['id']] = (m, j)
def live(i): r = g(f"/run-items/{P[i]['item']}/results")['data']; d = g(f'/cases/{i}'); return i, r, d.get('data', d)
L = {i: (r, d) for i, r, d in ThreadPoolExecutor(8).map(live, P)}; tot = collections.Counter(); prob = []; weak = []
norm = lambda s: re.sub(r'\s+', ' ', re.sub(r'[“”]', '"', str(s or ''))).strip()
for i in P:
    r, d = L[i]; x = max(r, key=lambda q: q['id']); bad = []; c = C[i]
    if x['id'] != P[i]['result']: bad.append(f"newest result {x['id']} is not ours {P[i]['result']}")
    if x.get('status') != 1: bad.append(f"status {x.get('status')}")
    if len(x.get('attachments') or []) < (P[i].get('pictures') or 0): bad.append(f"pictures {len(x.get('attachments') or [])} of {P[i]['pictures']}")
    now = norm(flat(d['steps']) + ' ' + flat(d['expected'])); miss = [s for s in c['steps'] + [e for v in c['exp'].values() for e in v] if norm(s) not in now and re.sub(r'\W', '', norm(s)) not in re.sub(r'\W', '', now)]
    if miss: bad.append('text changed since: ' + miss[0][:90])
    if i not in best: bad.append('no full run in /tmp')
    else:
        for l in best[i][1]['lines']:
            tot['lines'] += 1; j = J.get(i, {}).get(f"{l['step']}.{l['k']}"); seen = norm(j or l.get('seen')); w = [y for y in re.findall(r'"([^"]+)"', norm(l['exp'])) + re.findall(r'\$[\d,.]*\d', l['exp'])]
            m = [y for y in w if y.lower() not in seen.lower()]
            if not seen: tot['no text'] += 1; weak.append([i, l['step'], l['exp'], 'NO TEXT'])
            elif m: tot['words missing'] += 1; weak.append([i, l['step'], l['exp'], 'NOT IN: ' + ' · '.join(m)[:120] + ' || ' + seen[:260]])
            else: tot['eye' if j else 'proved'] += 1
    if bad: prob.append((i, bad))
json.dump(weak, open('/tmp/claude-0/tp/audit.json', 'w'), indent=1, ensure_ascii=False); print(len(P), 'posted', dict(tot)); print('PROBLEM', len(prob)); [print(' ', *p) for p in prob]
