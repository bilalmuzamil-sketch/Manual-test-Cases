#!/usr/bin/env python3
"""check.py — start.sh --check: is everything ready to start? Signs in to sv13755 (POST quick-login must answer 200), asks the site's version, proves every test-site test is in the plan exactly once, lets the runner read every script, looks at the clock (month end, week day). Makes nothing, changes nothing. Last line READY or NOT READY."""
import datetime as dt, json, os, re, subprocess, sys, zoneinfo
H = os.path.dirname(os.path.abspath(__file__)); bad = []; warn = []
def sh(a, **k): return subprocess.run(a, capture_output=True, text=True, **k)
sso = open('/tmp/qa-cookies/sv13755-sso.txt').read().strip().split('=', 1)[-1]; host = 'sv13755'
import tempfile
with tempfile.NamedTemporaryFile('w', suffix='.cfg', delete=False) as f: f.write(f'header = "Cookie: sv_sso_session={sso}"\n'); cfg = f.name
os.chmod(cfg, 0o600); api = re.search(r"APIH\s*=\s*(.+)", open(f'{H}/../../bill-to/e2e/fixtures/boot.ts').read()); hosts = [f'{host}api.qa.shopview.com', f'{host}.qa.shopview.com']; got = ''
for h in hosts:
    r = sh(['curl', '-s', '-m', '60', '-o', '/dev/null', '-w', '%{http_code}', '-K', cfg, '-X', 'POST', '-H', 'Content-Type: application/json', '-H', 'Accept: application/json', '-d', '{"key":"admin"}', f'https://{h}/api/quick-login']).stdout; got += f'{h.split(".")[0]} {r}; '
    if r == '200': break
v = re.search(r'app-version" content="([^"]+)', sh(['curl', '-s', '-m', '60', '-L', '-K', cfg, f'https://{host}.qa.shopview.com/']).stdout); os.unlink(cfg)
print('sign-in:', got, '| version', v.group(1) if v else 'not read'); 
if r != '200': bad.append('the sign-in of sv13755 does not answer 200: the site is asleep or a new sign-in is needed (https://sv13755.qa.shopview.com)')
WD = json.load(open(f'{H}/waitdev.json'))
if v and v.group(1) != WD['version']: warn.append(f"the version is no longer {WD['version']}: look whether the changes the {len(WD['ids'])} held tests wait for are there now ({' '.join(WD['ids'])}); take the ones that are out of hold.json, waiting.json and waitdev.json")
else: print(f"{len(WD['ids'])} tests wait for a developer's change that is not in this version: run late, nothing of them is posted")
p = sh([sys.executable, f'{H}/plan.py']); print(p.stdout.strip()); 
if p.returncode: bad.append('the plan is not complete')
d = json.load(open(f'{H}/dry.json')); k = [i for i, q in d.items() if q['setup'] or q['steps']]; print(f'set-up and steps understood: {len(d) - len(k)} of {len(d)}'); 
if k: bad.append('set-up or steps not understood: ' + ' '.join(k))
l = sh(['npx', 'playwright', 'test', '-c', '../../technician-production-run/e2e/playwright.config.ts', '--list', 'tests/100-final.spec.ts', 'tests/101-setup.spec.ts', 'tests/8'], cwd=f'{H}/../../bill-to/e2e', env={**os.environ, 'TP_ROUND': 'final1', 'TP_IDS': ','.join(d), 'KEY': 'fa', 'CO': 'x', 'LOC': 'x', 'DEP': 'x', 'BT_APP': 'https://sv13755.qa.shopview.com'}); n = len(re.findall(r'› run \d+', l.stdout)); print('scripts read by the runner:', n, 'tests'); 
if n != len(d): bad.append('the runner cannot read every script: ' + (l.stdout + l.stderr)[-300:])
if not os.path.exists('/tmp/tms/token'): bad.append('no key for the test system (/tmp/tms/token)')
if not os.path.exists('/tmp/claude-0/tp/prep-10006309.json'): warn.append('10006309: its three-day records are not at hand')
sys.path.insert(0, H); import zones; z = zones.pick(); m = dt.datetime.now(zoneinfo.ZoneInfo(z['main'])); print(f"clock: the test locations would work in {z['main']} ({m:%a %d %b %H:%M}), the two-day tests in {z['night']} (midnight in {z['wait']} min)")
if m.day == 1: warn.append('it is the 1st of the month there: tests with work of yesterday or "This month" need another day')
if m.day < 3: warn.append('10008598 needs the 3rd of the month or later')
if m.weekday() > 4: warn.append('10008604 wants Monday to Friday')
if (m + dt.timedelta(hours=14)).month != m.month: warn.append('the month ends during the run')
if m.year == 2027: warn.append('January 2027: "This month" no longer holds the ready records of 26 to 28 December (10006254, 10006255, 10006269, 10006309, 10006326, 10008057, 10008096, 10008650 read their date step)')
ST = f"/tmp/claude-0/tp/final/{os.environ.get('TP_ROUND', 'final1')}"; print('round folder:', 'already started, start.sh goes on where it stopped' if os.path.exists(ST + '/queue.json') else 'empty, a fresh start')
for w in warn: print('note:', w)
for b in bad: print('PROBLEM:', b)
print('NOT READY' if bad else 'READY'); sys.exit(1 if bad else 0)
