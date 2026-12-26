"""audit_passed.py — second look at every Passed result posted for a site (QA lead 26 Dec 2026: "you have quickly marked 100s of tests as passed can you check if that is not a mistake?"). For each test: the posted result is live, Passed, names the build, has all its pictures;
the run behind it has one judged line per expected line, all ok, with today's library text; and every quoted word and amount of an expected line is searched in what the screen gave back ("got"). Lines without such proof are listed for eyes. Usage: python3 audit_passed.py → /tmp/claude-0/shipto/audit.json"""
import json, glob, os, re, subprocess, html, collections
from concurrent.futures import ThreadPoolExecutor
H = os.path.dirname(os.path.abspath(__file__)); T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'
def c(u):
    for _ in range(3):
        r = subprocess.run(['curl', '-s', '--max-time', '60', '-H', 'Authorization: Bearer ' + T, '-H', 'Accept: application/json', B + u], capture_output=True, text=True).stdout
        try: return json.loads(r)
        except Exception: pass
P = json.load(open(H + '/results/posted-staging.json')); best = {}
for f in glob.glob('/tmp/claude-0/out/st-g*/*/result.json'):
    j = json.load(open(f)); m = os.path.getmtime(f); n = sum(len(v) for v in j['text']['exp'].values()); good = not j.get('stopped') and len(j['lines']) >= n and all(l['st'] == 'ok' for l in j['lines'])
    if good and (j['id'] not in best or m > best[j['id']][0]): best[j['id']] = (m, j, f, n)
q = lambda s: re.sub(r'[“”]', '"', s or '')
def live(i):
    r = c(f"/run-items/{P[i]['item']}/results"); r = r.get('data', r) if isinstance(r, dict) else r; x = r[0]; d = c('/cases/' + i); d = d.get('data', d); return i, x, d
L = {i: (x, d) for i, x, d in ThreadPoolExecutor(8).map(live, P)}; out = []; tot = collections.Counter()
plain = lambda s: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s or ''))).strip()
for i in P:
    x, d = L[i]; bad = []
    if x.get('status') != 1: bad.append(f"newest result is {x.get('status')}")
    if 'v26.52.3-96e24f7' not in str(x.get('version')): bad.append('build ' + str(x.get('version')))
    if len(x.get('attachments') or []) < (P[i].get('pictures') or 0): bad.append(f"pictures {len(x.get('attachments') or [])} of {P[i].get('pictures')}")
    if i not in best: out.append((i, d['title'], bad + ['no full Staging run behind it'], [])); tot['no run'] += 1; continue
    m, j, f, n = best[i]; txt = plain(d['steps'])
    for s in j['text']['steps']:
        if plain(s) not in txt: bad.append('step text differs from the library: ' + s[:80]); break
    weak = []
    for l in j['lines']:
        tot['lines'] += 1; got = re.sub(r'\s+', ' ', q(str(l.get('got') or ''))); w = re.findall(r'"([^"]+)"', q(l['was'])) + re.findall(r'\$[\d,.]*\d', l['was'])
        if not got: weak.append((l['step'], l['was'], 'no text kept')); tot['no text'] += 1
        elif [y for y in w if y.lower() not in got.lower()]: weak.append((l['step'], l['was'], 'not in text: ' + ' · '.join(y for y in w if y.lower() not in got.lower())[:150] + ' || ' + got[:160])); tot['words not in text'] += 1
        else: tot['proved by text'] += 1
    out.append((i, d['title'], bad, weak))
json.dump(out, open('/tmp/claude-0/shipto/audit.json', 'w'), indent=1); print(len(P), 'posted', dict(tot)); print('WITH A PROBLEM', [(i, b) for i, _, b, _ in out if b])
