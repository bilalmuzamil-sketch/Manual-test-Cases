#!/usr/bin/env python3
"""check.py [--quiet] — start_staging.sh --check: is Technician Production on Staging, does the sign-in work, is the "before" reading of every test there, do the scripts load? Changes nothing. Last line: READY, WAITING FOR THE RELEASE (everything prepared, the report is not on Staging yet) or NOT READY."""
import glob, json, os, re, subprocess, sys, tempfile
H = os.path.dirname(os.path.abspath(__file__)); F = H + '/../final'; bad = []; sh = lambda a, **k: subprocess.run(a, capture_output=True, text=True, **k); U = 'https://app.staging.shopview.com'
sso = open('/tmp/qa-cookies/staging-sso.txt').read().strip().split('=', 1)[-1]
with tempfile.NamedTemporaryFile('w', suffix='.cfg', delete=False) as f: f.write(f'header = "Cookie: sv_sso_session={sso}"\n'); cfg = f.name
os.chmod(cfg, 0o600); r = sh(['curl', '-s', '-m', '60', '-o', '/dev/null', '-w', '%{http_code}', '-K', cfg, '-X', 'POST', '-H', 'Content-Type: application/json', '-H', 'Accept: application/json', '-d', '{"key":"admin"}', 'https://api.staging.shopview.com/api/quick-login']).stdout
h = sh(['curl', '-s', '-m', '60', '-L', '-K', cfg, U + '/']).stdout; v = re.search(r'app-version" content="([^"]+)', h); m = re.search(r'src="(/js/index[^"]+)"', h); js = sh(['curl', '-s', '-m', '90', '-K', cfg, U + m.group(1)]).stdout if m else ''; os.unlink(cfg); there = 'technician-production' in js
print('sign-in on Staging:', r, '| version', v.group(1) if v else 'not read', '| Technician Production in the code:', 'YES' if there else f'NO (read {len(js) // 1024} KB of the main program)')
if r != '200': bad.append('the sign-in of Staging does not answer 200: a new sign-in is needed (https://app.staging.shopview.com)')
if len(js) < 200_000: bad.append('the program of Staging was not read')
C = [c for c in json.load(open(F + '/cases.json')) if c['site'] == 'staging']; T = [c['id'] for c in C]; none = {'10008158': 'measures loading time, needs no reading before', '10008164': 'measures loading time, needs no reading before'}; miss = [i for i in T if i not in none and not os.path.exists(f'{H}/before/{i}.json')]
vs = {}; [vs.setdefault(json.load(open(f))['version'], []).append(1) for f in glob.glob(H + '/before/*.json')]; print(f"tests for Staging: {len(T)} | read before the release: {len(T) - len(none) - len(miss)}, not needed: {len(none)}, missing: {miss or 'none'} | versions of the readings: { {k: len(x) for k, x in vs.items()} }")
if miss: bad.append('no reading before the release for ' + ' '.join(miss))
Q = json.load(open(H + '/queue.json')); q = [i for g in Q for i in g['ids']]; notin = [i for i in T if i not in q]; twice = {i for i in q if q.count(i) > 1}; print(f'in the plan: {len(set(q))}, missing {notin}, twice {sorted(twice)}')
if notin or twice: bad.append('the plan is not complete')
l = sh(['npx', 'playwright', 'test', '-c', '../../technician-production-run/staging/e2e/playwright.config.ts', '--list', 'after.spec.ts', 'snap.spec.ts'], cwd=f'{H}/../../bill-to/e2e', env={**os.environ, 'TP_ROUND': 'staging1', 'SNAP_DIR': tempfile.gettempdir(), 'TP_IDS': ','.join(T), 'BT_APP': U}); n = len(re.findall(r'› run \d+', l.stdout)); print('scripts load:', n, 'tests and the page reader')
if n != len(T): bad.append('scripts do not load: ' + (l.stdout + l.stderr)[-300:])
for b in bad: print('PROBLEM:', b)
print('NOT READY' if bad else 'READY' if there else 'WAITING FOR THE RELEASE (everything prepared; Technician Production is not on Staging yet)'); sys.exit(1 if bad else 0 if there else 3)
