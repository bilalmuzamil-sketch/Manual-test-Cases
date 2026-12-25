#!/usr/bin/env python3
"""stamp_1225.py — 25 Dec 2026, correction 4 (QA lead: "yes, make all four corrections"): the "Last checked against build" line becomes today's build, ONLY in tests that passed again on it.
A test qualifies when its newest full script result since --since is a full pass (or its id is in --also: passed by hand, or a picture had to be looked at and was). Only that one line may change: checked before the write and on the read-back.
Usage: python3 stamp_1225.py [--apply] [--also id,id] [--only id,id]   Before-texts: edits-1225/stamp-before.json"""
import concurrent.futures as cf, glob, json, os, re, subprocess, sys
import os as _o, sys as _s; _s.path.insert(0, _o.path.join(_o.popen('git rev-parse --show-toplevel').read().strip(), 'build/testing-tools')); import case_edit_guard
H = os.path.dirname(os.path.abspath(__file__)); T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'; NEW = 'Last checked against build v26.52.3-b97a067 (QA site sv13430) on 12/25/2026.'
RX = re.compile(r'Last checked against build v[\w.\-]+ \(QA site sv13430\) on \d+/\d+/2026\.'); SINCE = 1798189200   # 25 Dec 2026 09:00 UTC: v26.52.3-b97a067 has been on the site since about 08:40
def c(m, u, b=None):
    r = subprocess.run(['curl', '-s', '-m', '60', '-X', m, '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + (['-H', 'Content-Type: application/json', '--data', json.dumps(b)] if b is not None else []) + [B + u], capture_output=True, text=True).stdout; return json.loads(r) if r.strip() else {}
def case(i): d = c('GET', f'/cases/{i}'); return d.get('data', d)
arg = lambda n: sys.argv[sys.argv.index(n) + 1].split(',') if n in sys.argv else []
best = {}
for f in glob.glob('/tmp/claude-0/out/st-s*/*/result.json'):
    m = os.path.getmtime(f)
    if m < SINCE: continue
    j = json.load(open(f))
    if j['id'] not in best or m > best[j['id']][0]: best[j['id']] = (m, j)
exp = {x['id']: sum(map(len, x['exp'].values())) for f in glob.glob(f'{H}/../e2e/cases/*.json') for x in json.load(open(f))}
ok = {i for i, (m, j) in best.items() if not j.get('stopped') and len(j['lines']) >= exp.get(i, 1) and all(l['st'] in ('ok', 'seen') for l in j['lines'])} | set(arg('--also')); ok = set(arg('--only')) & ok if '--only' in sys.argv else ok
print(len(best), 'run again;', len(ok), 'passed; not passed:', sorted(set(best) - ok) if '--only' not in sys.argv else '-')
def do(i):
    d = case(i); e = d['expected']; n = len(RX.findall(e))
    if NEW in e: return i, 'already'
    if d['created_by'] == 2 or n != 1: return i, f'skipped: {n} lines'
    v = RX.sub(NEW, e); assert RX.sub('', v) == RX.sub('', e)
    if '--apply' not in sys.argv: return i, 'would stamp'
    case_edit_guard.require(i, 'case text'); c('PATCH', f'/cases/{i}', {'expected': v}); z = case(i); same = z['expected'] == v and all(z[k] == d[k] for k in ('title', 'preconditions', 'steps')); return i, ('stamped' if same else 'READ BACK DIFFERS'), e
with cf.ThreadPoolExecutor(6) as ex: R = list(ex.map(do, sorted(ok)))
import collections; print(collections.Counter(r[1] for r in R)); [print(r[:2]) for r in R if 'skipped' in r[1] or 'DIFFERS' in r[1]]
done = [int(r[0]) for r in R if r[1] == 'stamped']
if done:
    f = f'{H}/edits-1225/stamp-before.json'; o = json.load(open(f)) if os.path.exists(f) else {}; [o.setdefault(r[0], r[2]) for r in R if r[1] == 'stamped']; json.dump(o, open(f, 'w'), indent=0)
    for k in range(0, len(done), 50): c('POST', '/runs/70/items/update-version', {'case_ids': done[k:k + 50]})
    print('run 70 versions updated', len(done))
