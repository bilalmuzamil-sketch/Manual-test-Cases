"""make_automation_csv.py — 18 Dec 2026: data for the "Bill To automation on Staging" status page (https://claude.ai/artifact/7s6QR1s2LfMynwB91Qos6A).
Reads the hand-over proof results (/tmp/claude-0/proof/<part>.json or .log, written by build/bill-to/e2e/handover/proof.sh) and the hand-over set
(handover/handover-cases.txt + `playwright test --list`), and writes two CSVs beside this script:
  automation-parts.csv — one row per full run and test file: state (Finished / Running now / Waiting / Not reached), times, passed, failed
  automation-tests.csv — one row per hand-over test: its result in every full run, its newest result, how many runs it failed in
(automation-fixes.csv is written by hand: every cause found and what was changed.) Then upload each CSV as an asset of the page and point its
dataset at it (see refresh_automation_page.sh). Read-only: touches no site. Usage: python3 make_automation_csv.py"""
import json, glob, os, re, csv, subprocess, datetime
HERE = os.path.dirname(os.path.abspath(__file__)); E2E = os.path.join(HERE, '..', 'e2e'); D = '/tmp/claude-0/proof'
RUNS = [('h1', 1, 'Run 1', 'Without a screen'), ('h2', 2, 'Run 2', 'Without a screen'), ('h3', 3, 'Run 3', 'Without a screen'),
        ('headed', 4, 'Run 4', 'With the browser on screen'), ('h4', 5, 'Run 5', 'Without a screen')]
CHAIN = {'h3', 'headed', 'h4'}   # run file by file by the resumable chain (handover/proof-chain-resumable.sh)
FILES = '01 02 03 04 05 06 07 08 08b 09 10 11 12 13 14 15 16 17 18 19 20 22 23'.split()
ids = [l.strip() for l in open(os.path.join(E2E, 'handover', 'handover-cases.txt')) if re.match(r'^\d+$', l.strip())]
lst = json.loads(subprocess.run(['npx', 'playwright', 'test', '-c', 'playwright.handover.config.ts', '--list', '--reporter=json'], cwd=E2E, capture_output=True, text=True).stdout)
info, sect = {}, {}
def walk_list(s, file, top):
    for sp in s.get('specs', []):
        m = re.match(r'^(\d+) · (.*?)\s*(@c\d+)?$', sp['title'])
        if m: info[m.group(1)] = {'file': file, 'title': m.group(2), 'section': top}
    for c in s.get('suites', []): walk_list(c, file, top or c.get('title', ''))
for s in lst.get('suites', []):
    f = s.get('file', ''); fn = re.match(r'^(\d+b?)-', f).group(1)
    tops = [c.get('title', '') for c in s.get('suites', [])]; top = re.sub(r'^\d+ · ', '', tops[0]) if tops else f
    sect[fn] = top; walk_list(s, f, top)
def base(p): m = re.match(r'^(h\d+|headed\d*|fix\d+)(?:[a-z]|-.+)?$', p); return m.group(1) if m else p
res = {}    # (run, id) -> 'Passed' / 'Failed'
where = {}  # (run, id) -> the part (log/json name) that gave that result
def put(P, title, st, part=None):
    m = re.match(r'^(\d+) · ', title.strip())
    if m: res[(P, m.group(1))] = 'Passed' if st in ('passed', 'expected') else 'Skipped' if st == 'skipped' else 'Failed'; where[(P, m.group(1))] = part
def walk(s, P, part=None):
    for sp in s.get('specs', []):
        for t in sp.get('tests', []): put(P, sp['title'], (t.get('results') or [{}])[-1].get('status', t.get('status', '?')), part)
    for c in s.get('suites', []): walk(c, P, part)
def strip(t): return re.sub(r'\x1b\[[0-9;]*[A-Za-z]', '', t)
partinfo = {}   # part -> dict(start, end, json?)
for f in sorted(glob.glob(f'{D}/*.log')):
    part = os.path.basename(f)[:-4]
    if not re.match(r'^(h\d+|headed)', part): continue
    P = base(part); j = f[:-4] + '.json'; pi = {'P': part}
    if os.path.exists(j):
        try:
            jj = json.load(open(j)); [walk(s, P, part) for s in jj.get('suites', [])]
            st = datetime.datetime.fromisoformat(jj['stats']['startTime'].replace('Z', '+00:00')); pi['start'] = st; pi['end'] = st + datetime.timedelta(milliseconds=jj['stats']['duration']); pi['done'] = True
        except Exception: pass
    if not pi.get('done'):
        t = strip(open(f, errors='replace').read())
        started = [m.group(1) for m in re.finditer(r'^\[\d+/\d+\] tests/[^:]+:\d+:\d+ › .* › ([^›\n]+?)\s*$', t, re.M)]
        failed = {m.group(1).strip() for m in re.finditer(r'^\s+\d+\) tests/[^\n]* › ([^›\n]+?)\s*$', t, re.M)}
        for title in started[:-1]: put(P, title, 'failed' if title.strip() in failed else 'passed', part)
        mt = datetime.datetime.fromtimestamp(os.path.getmtime(f), datetime.timezone.utc); m = re.search(r'^(\d\d):(\d\d):(\d\d) ', t, re.M)
        if m:
            st = mt.replace(hour=int(m.group(1)), minute=int(m.group(2)), second=int(m.group(3)), microsecond=0)
            if st > mt: st -= datetime.timedelta(days=1)
            pi['start'] = st
        pi['end'] = mt
    partinfo[part] = pi
# 18 Dec 2026: follow-up runs (proof_repair.sh) are named headed2-NN, h5-NN …; each new code becomes its own run, in the order it started
_known = {c for c, *_ in RUNS}; _extra = {}
for part, pi in partinfo.items():
    c = base(part)
    if c not in _known and re.match(r'^(h\d+|headed\d+)$', c) and pi.get('start'): _extra[c] = min(_extra.get(c, pi['start']), pi['start'])
for c in sorted(_extra, key=_extra.get):
    RUNS.append((c, len(RUNS) + 1, f'Run {len(RUNS) + 1}', 'With the browser on screen' if c.startswith('headed') else 'Without a screen'))
# which part is running now: a playwright process whose output folder names it
ps = subprocess.run(['pgrep', '-af', 'playwright test'], capture_output=True, text=True).stdout
running = set(re.findall(r'--output=\S*/proof-([\w-]+)', ps))
now = datetime.datetime.now(datetime.timezone.utc); iso = lambda d: d.strftime('%Y-%m-%dT%H:%M:%SZ') if d else ''
rows = []
for code, order, label, mode in RUNS:
    for fn in FILES:
        tids = [i for i in ids if re.match(rf'^tests/{fn}-', 'tests/' + os.path.basename(info.get(i, {}).get('file', '')))]
        if not tids: continue   # files 15 and 16 have no test in the hand-over set
        p = sum(1 for i in tids if res.get((code, i)) == 'Passed'); fl = sum(1 for i in tids if res.get((code, i)) == 'Failed')
        part = f'{code}-{fn}'; pi = partinfo.get(part, {}); st = None; en = None
        if part in running: state = 'Running now'; st = pi.get('start')
        elif code in CHAIN and pi.get('done'): state = 'Finished'; st, en = pi.get('start'), pi.get('end')
        elif p + fl == len(tids) and tids: state = 'Finished'; st, en = pi.get('start'), pi.get('end')
        elif p + fl: state = 'Partly run'
        elif any(res.get((c2, i)) for c2, *_ in RUNS[order:] for i in ids) or code in ('h1', 'h2'): state = 'Not reached'
        else: state = 'Waiting'
        mins = round((en - st).total_seconds() / 60, 1) if st and en else ''
        rows.append({'step': part, 'run_order': order, 'run': label, 'mode': mode, 'file_no': fn, 'section': sect.get(fn, fn), 'tests': len(tids),
                     'status': state, 'started_at': iso(st), 'finished_at': iso(en), 'passed': p, 'failed': fl, 'minutes': mins})
with open(os.path.join(HERE, 'automation-parts.csv'), 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
SHARED = ['fixtures', 'global-setup.ts', 'login.ts', 'playwright.config.ts', 'playwright.handover.config.ts', 'package-lock.json']
_ct = {}
def changed_at(fn):
    if fn not in _ct:
        f = [os.path.relpath(x, E2E) for x in glob.glob(os.path.join(E2E, 'tests', f'{fn}-*.spec.ts'))]
        out = subprocess.run(['git', 'log', '-1', '--format=%ct', '--', *SHARED, *f], cwd=E2E, capture_output=True, text=True).stdout.strip()
        # an uncommitted change to those files counts as made now
        dirty = subprocess.run(['git', 'status', '--porcelain', '--', *SHARED, *f], cwd=E2E, capture_output=True, text=True).stdout.strip()
        _ct[fn] = now if dirty else datetime.datetime.fromtimestamp(int(out or 0), datetime.timezone.utc)
    return _ct[fn]
trows = []
for i in ids:
    r = {'test': i, 'file_no': re.match(r'^(\d+b?)-', os.path.basename(info.get(i, {}).get('file', '00-'))).group(1), 'section': info.get(i, {}).get('section', ''), 'title': info.get(i, {}).get('title', '')}
    newest = ''; newest_run = ''; nf = 0
    for code, order, label, mode in RUNS:
        v = res.get((code, i), ''); r[f'run{order}'] = v or 'Not run'
        if v in ('Passed', 'Failed'): newest, newest_run = v, label
        if v == 'Failed': nf += 1
    r['newest'] = newest or 'Not run yet'; r['newest_run'] = newest_run; r['runs_failed'] = nf
    # READY TO HAND OVER (QA lead 18 Dec: the % must mean "tested and verified to run in the nightly cloud run, headless and headed, not flaky"):
    # a result counts only if it came from a WHOLE-FILE part of a full run (as the nightly run runs it) that STARTED after the last change to this
    # test's file or to the shared code; ready = such a pass with the browser on screen AND such a pass without a screen, and no such failure.
    since = changed_at(r['file_no']); hl = hd = bad = False
    for code, order, label, mode in RUNS:
        v = res.get((code, i)); part = where.get((code, i)); st0 = partinfo.get(part, {}).get('start') if part else None
        if v not in ('Passed', 'Failed') or not st0 or st0 < since: continue
        if v == 'Failed': bad = True
        elif mode == 'With the browser on screen': hd = True
        else: hl = True
    r['current_headless'] = 'Passed' if hl else ''; r['current_headed'] = 'Passed' if hd else ''
    r['ready'] = 'Failed on the current tests' if bad else 'Ready to hand over' if (hl and hd) else 'Passed without a screen; needs the on-screen run' if hl else 'Passed on screen; needs the run without a screen' if hd else 'Not yet run on the current tests'
    r['code_changed'] = since.strftime('%Y-%m-%dT%H:%M:%SZ')
    trows.append(r)
with open(os.path.join(HERE, 'automation-tests.csv'), 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=list(trows[0])); w.writeheader(); w.writerows(trows)
print('ready:', {k: sum(1 for t in trows if t['ready'] == k) for k in sorted({t['ready'] for t in trows})}); print('parts', len(rows), 'running', sorted(running), 'tests', len(trows), 'newest:', {k: sum(1 for t in trows if t['newest'] == k) for k in ('Passed', 'Failed', 'Not run yet')})
