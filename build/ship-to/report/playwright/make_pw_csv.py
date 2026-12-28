"""make_pw_csv.py — data of the "Ship To automation on Staging" page from the proof runs (/tmp/claude-0/proof-st/<run>/log, made by handover-src/prove.sh) and runs.json. Writes tests.csv, parts.csv, left.csv; fixes.csv is written by hand. Prints the state per run and the tests that are not steady. Usage: python3 make_pw_csv.py"""
import csv, json, os, re, collections, datetime
H = os.path.dirname(os.path.abspath(__file__)); P = os.environ.get('PW_PKG') or f'{H}/../../playwright'; D = '/tmp/claude-0/proof-st'; J = json.load(open(f'{H}/runs.json'))
M = list(csv.DictReader(open(f'{P}/TMS-MAPPING.csv'))); area = lambda m: re.search(r'tests/(\d+)-', m['spec']).group(1); iso = lambda t: datetime.datetime.fromtimestamp(t, datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
st = open('/tmp/claude-0/shipto.status').read().split('\n'); R = []
for k, r in enumerate(J['runs'], 1):
    f = f"{D}/{r['name']}/log"; res = {}; t0 = t1 = None; more = []
    # a run of two parts ("more"): the same tests once more, straight after; both results count
    for m2 in r.get('more', []):
        if os.path.exists(f"{D}/{m2}/log"):
            s = re.sub(r'\x1b\[[0-9;]*[A-Za-z]', '', open(f"{D}/{m2}/log", errors='ignore').read()); more.append(({i: {'✓': 'Passed', '✘': 'Failed'}[mk] for mk, i in re.findall(r'^\s*(✓|✘)\s+\d+ .*?› (\d{8}) ·', s, re.M)}, 'SHIP TO SUITE:' in s, os.path.getmtime(f"{D}/{m2}/log"), os.path.getmtime(f"{D}/{m2}/started")))
    if os.path.exists(f):
        s = re.sub(r'\x1b\[[0-9;]*[A-Za-z]', '', open(f, errors='ignore').read())
        for mk, i in re.findall(r'^\s*(✓|✘|-)\s+\d+ .*?› (\d{8}) ·', s, re.M): res[i] = {'✓': 'Passed', '✘': 'Failed'}.get(mk, res.get(i, 'Not run'))
        done = 'SHIP TO SUITE:' in s and len(more) == len(r.get('more', [])) and all(x[1] for x in more); t0 = r.get('started') or os.path.getctime(f'{D}/{r["name"]}/started') if os.path.exists(f'{D}/{r["name"]}/started') else os.path.getmtime(f); t1 = max([os.path.getmtime(f)] + [x[2] for x in more]) if done else None
        state = 'Finished' if done else 'Running now'
    else: state = 'Waiting'
    each = [res] + [x[0] for x in more]; res = {i: 'Failed' if any(e.get(i) == 'Failed' for e in each) else each[0].get(i) or 'Not run' for i in {i for e in each for i in e}}
    R.append({**r, 'k': k, 'res': res, 'each': [(t0, each[0])] + [(x[3], x[0]) for x in more], 't0': t0, 't1': t1, 'state': state})
ch = J['changed']; T = []
for m in M:
    i = m['case']; c = max([ch[x] for x in ('*', i) if x in ch] or ['']); o = {'test': i, 'file_no': area(m), 'section': m['area'], 'title': m['title']}; newest = ('Not run yet', ''); bad = 0; ok = collections.Counter(); fl = 0
    for r in R:
        v = r['res'].get(i, 'Not run'); o[f"run{r['k']}"] = v
        if v in ('Passed', 'Failed'):
            newest = (v, f"Run {r['k']}"); bad += v == 'Failed'
            ok.update((r['mode'], e[i]) for t, e in r['each'] if e.get(i) in ('Passed', 'Failed') and (not c or (t and iso(t) >= c)))
    for k in range(len(R) + 1, 8): o[f'run{k}'] = 'Not run'
    f = sum(n for (_, v), n in ok.items() if v == 'Failed'); h = ok[('Without a screen', 'Passed')]; s = ok[('With the browser on screen', 'Passed')]
    o.update(newest=newest[0], newest_run=newest[1], runs_failed=bad, ready='Failed on the current tests' if f else 'Ready to hand over' if h >= 2 and s >= 2 else 'Partly proved' if h + s else 'Not yet run on the current tests', code_changed=c); T.append(o)
A = collections.OrderedDict((area(m), m['area']) for m in M); parts = []
for r in R:
    for a, n in A.items():
        ids = [m['case'] for m in M if area(m) == a]; p = sum(r['res'].get(i) == 'Passed' for i in ids); f = sum(r['res'].get(i) == 'Failed' for i in ids)
        parts.append({'step': f"{r['name']}-{a}", 'run_order': r['k'], 'run': f"Run {r['k']}", 'mode': r['mode'], 'file_no': a, 'section': n, 'tests': len(ids), 'status': r['state'] if r['state'] != 'Running now' else 'Finished' if p + f == len(ids) else 'Running now' if p + f else 'Waiting', 'started_at': iso(r['t0']) if r['t0'] else '', 'finished_at': iso(r['t1']) if r['t1'] else '', 'passed': p, 'failed': f})
WHY = {'Design': 'A person compares the screen with the design pictures', 'Release': 'Need records made before the release', 'Needed values': 'A before and after comparison cannot be repeated', 'Customer portal': 'Needs its own sign-in', 'QuickBooks': 'Needs a separate sign-in that ends after some hours', 'Needed a dev': 'ShopView itself cannot make those records', 'Better by hand': 'Special set-up, about 25 minutes long, judged by eye, or needs an invoice of an earlier day', 'Special conn': 'No internet, a slowed connection, or a made-up server failure', 'Depends on': 'Can pass once and fail once with no real fault', 'Not steady': 'Did not pass every proof run'}
L = collections.Counter(x['kind'] for x in csv.DictReader(open(f'{P}/handover-scope.csv')) if x['kind'])
def w(n, rows): d = csv.DictWriter(open(f'{H}/{n}', 'w', newline=''), fieldnames=list(rows[0])); d.writeheader(); d.writerows(rows)
w('tests.csv', T); w('parts.csv', parts); w('left.csv', [{'kind': k, 'tests': n, 'why': next((v for q, v in WHY.items() if k.startswith(q)), '')} for k, n in L.most_common()])
print(collections.Counter(t['ready'] for t in T))
for r in R: print(r['name'], r['state'], dict(collections.Counter(r['res'].values())), [i for i, v in r['res'].items() if v == 'Failed'])
# progress.csv (QA lead 28 Dec 2026: "add the sesction to show this progress … I want to track everything/progress on that artifact and keep on updating the artifact every 20minutes"): one row per update, newest first; --note "<what is happening>" adds a row
import sys
if '--note' in sys.argv:
    now = datetime.datetime.now(datetime.timezone.utc); cur = next((r for r in R if r['state'] == 'Running now'), None) or next((r for r in reversed(R) if r['state'] == 'Finished'), None)
    v = collections.Counter(cur['res'].values()) if cur else {}; p, f = v.get('Passed', 0), v.get('Failed', 0); n = p + f; N = cur.get('tests', len(M)) if cur else len(M); end = all_end = ''
    done_runs = [r for r in R if r['state'] == 'Finished']; left = sum(r['state'] == 'Waiting' for r in R)
    W = lambda r: r.get('tests', len(M)) * (2 if r.get('more') else 1); todo = [r for r in R if r['state'] == 'Waiting']; big = [r for r in done_runs if W(r) > 300]; more_t = lambda per: sum(W(r) * ((big[-1]['t1'] - big[-1]['t0']) / W(big[-1]) if big and W(r) > 300 else per) + 240 for r in todo)  # a small run takes longer per test than a whole one
    if cur and cur['state'] == 'Running now' and n >= 20:
        el = now.timestamp() - cur['t0']; one = el / n * N; e = cur['t0'] + one; end = iso(e); all_end = iso(e + (el if cur.get('more') and len(cur['each']) == 1 else 0) + more_t(el / n))
    elif done_runs and left: one = done_runs[-1]['t1'] - done_runs[-1]['t0']; all_end = iso(now.timestamp() + more_t(one / W(done_runs[-1])))
    if cur and cur['state'] == 'Finished': end = iso(cur['t1']); all_end = all_end or iso(max(r['t1'] for r in done_runs))  # the page's boxes "The last run ended at" / "All runs were done at"
    row = {'at': iso(now.timestamp()), 'run': f"Run {cur['k']}" if cur else '', 'mode': cur['mode'] if cur else '', 'state': cur['state'] if cur else '', 'finished': n, 'total': N, 'passed': p, 'failed': f, 'run_started': iso(cur['t0']) if cur and cur['t0'] else '', 'run_end': end, 'all_end': all_end, 'all_finished': sum(x in ('Passed', 'Failed') for r in R for x in r['res'].values()), 'all_total': sum(W(r) for r in R), 'what': sys.argv[sys.argv.index('--note') + 1]}
    F = f'{H}/progress.csv'; old = list(csv.DictReader(open(F))) if os.path.exists(F) else []; w('progress.csv', [row] + old); print(row)
