#!/usr/bin/env python3
"""check_all.py [--offline] — start_all.sh --check: is the repeat of the test-site tests on Staging ready? Proves the words, set-ups, steps, plan and times without any site (round staging2-dry); then, unless --offline, asks Staging for the sign-in, the version and whether Technician Production is in it (../check.py). Makes nothing on a site. Last line READY, READY OFFLINE, WAITING (…) or NOT READY."""
import collections, datetime as dt, heapq, json, os, re, subprocess, sys, zoneinfo
H = os.path.dirname(os.path.abspath(__file__)); T = os.path.abspath(H + '/../..'); G = H + '/gen-dry'; OFF = '--offline' in sys.argv; bad, wait, note = [], [], []; sh = lambda a, **k: subprocess.run(a, capture_output=True, text=True, **k); O = json.load(open(H + '/not-on-staging.json')); J = lambda f, d=None: json.load(open(f)) if os.path.exists(f) else d
p = sh([H + '/prep.sh', 'staging2-dry']); print(p.stdout.strip()); 
if p.returncode: print('PROBLEM: the scripts could not be prepared:', p.stderr[-400:]); print('NOT READY'); sys.exit(1)
C = {c['id']: c for c in J(G + '/cases.json')}; dry = J(G + '/dry.json'); k = [i for i, q in dry.items() if (q['setup'] or q['steps']) and i not in O['out']]; print(f"set-up and steps understood: {len(dry) - len(k) - len(O['out'])} of {len(dry) - len(O['out'])}; {sum(len(q['look']) for q in dry.values())} expected lines need a person's eye")
if k: bad.append('not understood: ' + ' '.join(k))
q = sh([sys.executable, G + '/plan.py', '--hold', ','.join(O['out']), '--out', '/tmp/claude-0/tp/final/staging2-dry/queue.json']); print(q.stdout.strip().split(' | about')[0]); 
if q.returncode: bad.append('the plan is not complete')
Q = J('/tmp/claude-0/tp/final/staging2-dry/queue.json', []); SLOW = 1.15
def lanes(n):   # the order sched.py keeps: groups that measure loading and the last one run alone; the two-day halves wait for midnight and are filled in around it
    over = {1: 1, 2: 1.08, 3: 1.12, 4: 1.18}[n]; par = [g['sec'] for g in Q if g['mode'] not in ('alone', 'last')]; one = sum(g['sec'] for g in Q if g['mode'] in ('alone', 'last')); h = [0.0] * n; [heapq.heappush(h, heapq.heappop(h) + s * over * SLOW) for s in par]; return (max(h) + one * SLOW + 1500 + 1800) / 3600
print(f"time: {len(Q)} groups, {sum(g['sec'] for g in Q) / 3600:.1f} h of work as measured on the test site; on Staging (reckoned 15% slower, with 25 min of set-up and 30 min of second tries): " + ', '.join(f'{lanes(n):.1f} h with {n} browsers' for n in (2, 3, 4)))
# 10006300 and 10008077 only read the shop's own work
P = J(G + '/plan.json'); hd = [x['id'] for x in P if x['at'].startswith('Staging ') and x['make'] and x['id'] not in O['out'] and x['id'] not in ('10006300', '10008077')]; prot = re.compile(r'S2-5499[89]|S2-5500[0-4]|S2-69830|S2-15119|S2-33016'); hit = [i for i, c in C.items() if c['site'] == 'test' and prot.search(json.dumps(c))]; print(f"kept apart: no repeated test names a protected record ({hit or 'none'}); tests that make a job at Heavy Duty, dated today: {' '.join(hd) or 'none'}")
if hit: bad.append('a protected Staging record is named in ' + ' '.join(hit))
d = dt.datetime.now(zoneinfo.ZoneInfo('America/Edmonton')).date()
if (d - dt.timedelta(1)) <= dt.date(2026, 12, 26): bad.append('too early: yesterday must lie after 26 Dec 2026')
if d.year == 2027: note.append('January 2027: "Last year" is now 2026; look at the tests with a year of work and at 10006300, 10008077')
if d.day == 1 or (d + dt.timedelta(1)).month != d.month: note.append('the month changes: tests with work of yesterday or "This month" want another day')
print(f"words: {len(O['out'])} tests cannot run ({' '.join(O['out'])}); {len(O['words'])} run with other records or names than their words say, their results are held ({' '.join(O['words'])}); {len(O['example_only'])} name the test site only as an example")
l = sh(['npx', 'playwright', 'test', '-c', '../../technician-production-run/e2e-stg-dry/playwright.config.ts', '--list', 'tests/100-final', 'tests/101-setup', 'tests/110-standing', 'tests/111-people', 'tests/04-roles', 'tests/8'], cwd=T + '/../bill-to/e2e', env={**os.environ, 'TP_ROUND': 'staging2-dry', 'TP_IDS': ','.join(dry), 'KEY': 'sa', 'CO': 'x', 'LOC': 'x', 'DEP': 'x', 'BT_SSO': 'x', 'BT_APP': 'https://app.staging.shopview.com'}); n = len(re.findall(r'› run \d+', l.stdout)); s = sum(w in l.stdout for w in ('› standing', '› people', '› roles', '› zones and locations', '› role and users')); print('scripts read by the runner:', n, 'tests,', s, 'of 5 set-up steps')
if n != len(dry) or s != 5: bad.append('the runner cannot read every script: ' + (l.stdout + l.stderr)[-300:])
R1 = '/tmp/claude-0/tp/final/staging1'; done = [x for x in ('pages1', 'pages2', 'look', 'speed', 'useup') if os.path.exists(f'{R1}/done-{x}')]; print('the 35 before/after tests:', 'finished' if len(done) == 5 else f"{len(done)} of 5 groups finished")
if len(done) < 5: wait.append('the 35 before/after tests come first (../start_staging.sh): they need untouched data')
f1 = '/tmp/claude-0/tp/final/final1/DONE'; print('the round on the test site:', 'finished' if os.path.exists(f1) else 'not finished')
if not os.path.exists(f1): wait.append('the round on the test site is not finished')
if not os.path.exists('/tmp/tms/token'): bad.append('no key for the test system (/tmp/tms/token)')
if not OFF:
    c = sh([sys.executable, H + '/../check.py']); print('\n'.join(c.stdout.strip().split('\n')[:1])); 
    if c.returncode == 3: wait.append('Technician Production is not on Staging yet')
    elif c.returncode: bad.append('Staging: ' + ' '.join(x for x in c.stdout.split('\n') if x.startswith('PROBLEM')))
for w in note: print('note:', w)
for b in bad: print('PROBLEM:', b)
for w in wait: print('waits for:', w)
print('NOT READY' if bad else 'WAITING (everything prepared' + ('; Staging itself not asked' if OFF else '') + ')' if wait else 'READY OFFLINE (Staging not asked)' if OFF else 'READY'); sys.exit(1 if bad else 3 if wait else 0)
