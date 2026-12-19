"""post_staging.py — 16 Dec 2026: post the Bill To Playwright PASSES from Staging into TMS run 62 (QA lead: Staging results go into the existing run).
For each test of a finished section whose output folder holds a passing run (test-finished-*.png, no test-failed-*.png):
  * the case's Expected is read live from TMS and split into its "Step N:" lines;
  * every step gets one picture — the step-N.png the test took at that step (stepShot), else the next later step's, else the final screen —
    annotated with a banner that says what it shows (annotate_v2.py), numbered "Screenshot k";
  * the comment follows Rules 122/148: first line status + where/when, then what the test checks, then "Step N: <expected line> → Verified (Screenshot k)";
  * POST /run-items/<item>/results (status 1, version = build), pictures attached in order; ledger results/stg-1216/posted.json stops double posting.
Failed tests are NOT posted here (they are judged by hand: Rules 135/140/143). Pictures stay in the scratch folder (TMS holds the attached copies).
Usage: python3 post_staging.py <section-output-dir> <section-log> [--dry] [--only c10000626,...]"""
import csv, glob, html, json, os, re, subprocess, sys
from datetime import datetime, timezone
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'
OUTD, LOG = sys.argv[1], sys.argv[2]; DRY = '--dry' in sys.argv
ONLY = set(sys.argv[sys.argv.index('--only') + 1].split(',')) if '--only' in sys.argv else None
# 19 Dec 2026: FINAL_PASS=<tag> (e.g. final-1219) posts a final-pass result (Rule 168 TMS Evidence Run): own ledger, first line says "Final pass".
FINAL = os.environ.get('FINAL_PASS', '')
RES = os.path.join(HERE, 'results', FINAL or 'stg-1216'); os.makedirs(RES, exist_ok=True)
PICS = '/tmp/claude-0/' + (FINAL + '-pics' if FINAL else 'stg-pics'); os.makedirs(PICS, exist_ok=True)
LEDGER = os.path.join(RES, 'posted.json'); posted = json.load(open(LEDGER)) if os.path.exists(LEDGER) else {}
ITEM = {r['case_id']: r['run_item'] for r in csv.DictReader(open(os.path.join(ROOT, 'build/bill-to/e2e/TMS-MAPPING.csv')))}

def c(a):
    r = subprocess.run(['curl', '-s', '--max-time', '90', '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + a, capture_output=True, text=True)
    try: return json.loads(r.stdout)
    except Exception: return {'raw': r.stdout[:300]}
def plain(h): return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h or ''))).strip()
def steps_of(expected):
    """{step number: [expected lines]} from the case's Expected (<p><strong>Step N:</strong></p><ul><li>…</li></ul>), stopping at the provenance part."""
    out, cur = {}, None
    for m in re.finditer(r'<p>(.*?)</p>|<li>(.*?)</li>', expected or '', re.S):
        p, li = m.group(1), m.group(2)
        if p is not None:
            t = plain(p); s = re.match(r'^Steps? (\d+)', t)
            if s: cur = int(s.group(1)); out.setdefault(cur, [])
            elif t and cur is not None and re.match(r'^(Last checked|Source|QA lead|AUTOMATION|Fails? against|This test follows)', t): cur = None
            elif t and cur is not None and not out[cur]: out[cur].append(t)
        elif cur is not None and li is not None: out[cur].append(plain(li))
    return out

log = re.sub(r'\x1b\[[0-9;]*[A-Za-z]', '', open(LOG, errors='ignore').read())
mp = re.search(r'^\s+(\d+) passed', log, re.M); MAXPASS = int(mp.group(1)) if mp else 0   # never post more passes than the section's own summary counts
SKIPS = bool(re.search(r'^\s+\d+ skipped', log, re.M))
JSONST = None
jf = LOG[:-4] + '.json' if LOG.endswith('.log') else None
if jf and os.path.exists(jf):
    JSONST = {}
    def walk(su):
        for sp in su.get('specs', []):
            m = re.search(r'@c(\d{8})', sp.get('title', ''))
            if m:
                rs = [r.get('status') for t in sp.get('tests', []) for r in t.get('results', [])]
                JSONST[m.group(1)] = 'passed' if rs and rs[-1] == 'passed' else (rs[-1] if rs else 'skipped')
        for x in su.get('suites', []): walk(x)
    for su in json.load(open(jf)).get('suites', []): walk(su)
bm = re.findall(r'app-version=(v[\w.\-]+)', log); build = bm[-1] if bm else 'unknown'
dirs = {}
for d in glob.glob(os.path.join(OUTD, '*')):
    m = re.search(r'-c(\d{8})(?:-retry\d+)?$', d)
    if m: dirs.setdefault(m.group(1), []).append(d)
done = []
for case, ds in sorted(dirs.items()):
    if ONLY and f'c{case}' not in ONLY: continue
    d = sorted(ds)[-1]
    # 16 Dec 2026 fix (14 false passes): with screenshots ON a FAILED test also saves test-finished-1.png and no test-failed-*.png — a failure is
    # recognised by error-context.md / trace.zip (trace is kept only on failure). A SKIPPED test leaves test-finished-1.png and nothing else, so in a
    # section whose summary counts any skipped test, a test counts as passed only with at least one step picture; a JSON report, when present, decides.
    if glob.glob(os.path.join(d, 'test-failed-*.png')) or os.path.exists(os.path.join(d, 'error-context.md')) or os.path.exists(os.path.join(d, 'trace.zip')): continue
    if not glob.glob(os.path.join(d, 'test-finished-*.png')): continue
    if JSONST is not None:
        if JSONST.get(case) != 'passed': continue
    elif SKIPS and not glob.glob(os.path.join(d, 'step-*.png')): print('skipped-or-unproven, not posted:', case); continue
    if len(done) >= MAXPASS: print('STOP: already as many posts as the summary has passes (', MAXPASS, ') - not posting', case); continue
    item = ITEM.get(case)
    if not item: print('no run item for', case); continue
    if posted.get(item, {}).get('build') == build and not posted[item].get('corrected_by'): continue
    cs = c([f'{B}/cases/{case}']); cs = cs.get('data', cs)
    title = re.sub(r'^(SV-\d+(, SV-\d+)* - )|^Staging - ', '', cs.get('title') or '')
    st = steps_of(cs.get('expected'))
    if not st: print('no Step N: lines in Expected for', case, '- skipped (post by hand)'); continue
    shots = {}
    for f in glob.glob(os.path.join(d, 'step-*.png')):
        m = re.match(r'step-(\d+)([a-z]?)\.png$', os.path.basename(f)); shots.setdefault(int(m.group(1)), []).append((m.group(2), f))
    final = sorted(glob.glob(os.path.join(d, 'test-finished-*.png')))[-1]
    when = datetime.fromtimestamp(os.path.getmtime(final), timezone.utc).strftime('%d %b %Y, %H:%M UTC')
    lines, pics, k, num = [], [], 0, {}
    for n in sorted(st):
        later = [x for x in sorted(shots) if x >= n]
        src = sorted(shots[later[0]])[-1][1] if later else final
        own = bool(later) and later[0] == n
        if src not in num:
            k += 1; num[src] = k; out = os.path.join(PICS, f'{case}-Screenshot-{k}.png')
            shown = later[0] if later else None; exp1 = (st.get(shown) or st[n] or [''])[0]
            ttl = (f'Screenshot {k} · Step {shown}' if shown else f'Screenshot {k} · End of the test') + f' · Staging {build}: {exp1}'
            if not DRY: subprocess.run(['/usr/bin/python3', os.path.join(ROOT, 'build/testing-tools/annotate_v2.py'), src, out, '--title', ttl[:160], '--scale', '1'], capture_output=True)
            pics.append(out)
        sk = num[src]; note = '' if own else (f', the screen at step {later[0]}' if later else ', the screen at the end of the test')
        for e in (st[n] or ['(no expected line written for this step)']): lines.append(f'- Step {n}: {e} → Verified (Screenshot {sk}{note})')
    body = '\n'.join([f'Passed - {"Final pass on " if FINAL else ""}Staging (app.staging.shopview.com), build {build} - {when}, run by the automated test, which follows the test\'s steps and checks each expected result.',
                      f'- What the test checks holds: {title}.'] + lines)
    open(os.path.join(RES, f'{item}.txt'), 'w').write(body + '\n')
    if DRY: print('DRY', item, case, len(pics), 'pictures'); done.append(item); continue
    pics = [p for p in pics if os.path.exists(p)]
    if len(pics) < k: print('picture missing for', case, '- not posted'); continue
    j = c(['-X', 'POST', '-H', 'Content-Type: application/json', '--data', json.dumps({'status': 1, 'comment': body, 'version': build}), f'{B}/run-items/{item}/results'])
    if 'id' not in j: print('POST FAILED', item, case, str(j)[:200]); continue
    att = [c(['-X', 'POST', '-F', f'file=@{p};type=image/png', f'{B}/results/{j["id"]}/attachments']).get('id') for p in pics]
    posted[item] = {'case': case, 'result': j['id'], 'build': build, 'pictures': len(att), 'missing_att': sum(1 for a in att if not a)}
    json.dump(posted, open(LEDGER, 'w'), indent=1); done.append(item); print('posted', item, case, j['id'], len(att), 'pictures')
print(json.dumps({'section': os.path.basename(OUTD), 'build': build, 'posted_now': len(done)}))
