# Round 2 (9 Dec 2026, evening), Rule 121: two of our Bill To release-day tests move to staging with the before values taken in p34_round2.mjs
# (records-round2.json). 10005947: Preconditions list + AUTOMATION line, step 1 gets its click route; "Attached pictures" kept byte for byte.
# 10005354: Preconditions + steps rewritten to before-release screenshots vs staging after Bill To; in Expected only "production" wording and the
# AUTOMATION line change (Rules 57/114). 10005180 is Vladimir Tomovic's (TMS user 2): never written here (Rule 38).
#   DRY=1 python3 round2_tms.py   -> prints the new bodies
#   python3 round2_tms.py         -> guarded write (live version_no == the one read, created_by != 2), read back, write-log-round2.jsonl, run 62 moved
import json, sys, os, re, html, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'tms')); from tms_client import TMS
R = json.load(open(os.path.join(HERE, 'records-round2.json')))
def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&#34;').replace("'", '&#039;')
def ul(items): return '<ul>' + ''.join('<li>' + esc(x) + '</li>' for x in items) + '</ul>'
def ol(items): return '<ol>' + ''.join('<li>' + esc(x) + '</li>' for x in items) + '</ol>'
FOLDER = "the QA team's Bill To before-values folder (build/bill-to-bv/staging-before in the test-case repository)"
WHEN = 'on staging on 12/9/2026, before the Bill To release reached staging (staging build v26.48.3-12d4bd9)'
SIGN = 'Sign in to staging (app.staging.shopview.com) as the shared Admin user, the user the before values were taken with (its role includes %s), at the location "Staging Heavy Duty - 9919". Run this on staging after the Bill To release has reached staging.'
SAME = "Use the same user and the same location, and make sure the app's time-zone setting and your computer's time zone are both the same as when the before-release copy above was made (America/Edmonton, Mountain time) (and the same as-of date, where one applies)."
SIDE = 'In this same sitting, keep the before-release copy open side by side with the screen, and take a screenshot of both sides for each result.'
STD = 'AUTOMATION: HOLD - needs the before values taken on staging before Bill To reaches staging; run on staging after it arrives'
SEARCH = "(type its number, %s, in the search box at the top of the page and click its row in the results, then the Finance tab)"

C13, W13 = R['r2Rel13Customer'], R['r2Rel13WO']
F = {}
# ---- 10005947 BT-REL-13 ----
F[10005947] = dict(
  pre=[SIGN % "'Work orders → Create & Edit'",
       'Customer "BT-REL-13 Solo" is the staging customer "%s", which bills itself (it has no saved "Bill Invoices To") and has two contacts: "BT-REL-13 Contact 1" is "%s" and "BT-REL-13 Contact 2" is "%s".' % (C13['name'], C13['contacts'][0], C13['contacts'][1]),
       'Work order BT-REL-13 is its work order %s, made %s, with contact "%s". It is Approved (its one line is marked Line Approved, line total $50.00) and holds one $10.00 deposit taken on its Finance tab then (Add Deposit → Create Deposit, Payment Method %s, Deposit Amount 10.00, Reference Number %s → Record Deposit), not reversed; the Finance tab lists it as "(Deposit) Dec 9, 2026 - %s $10.00".' % (W13['number'], WHEN, C13['contacts'][0], W13['deposit']['method'], W13['deposit']['reference'], W13['deposit']['method']),
       'Before the release, a screenshot of its Customer card was saved %s, by the same user, at the same location you use now: the file "BT-REL-13-customer-card-before.png" in %s (the whole Finance tab: "BT-REL-13-finance-tab-before.png"). In it, "Change Customer" (the two arrows at the top right of the card) is greyed out, and its tip reads "%s".' % (WHEN, FOLDER, W13['customerCard']['tooltip']),
       'The attached pictures show a work order billed to someone else; this test uses a work order that bills itself.',
       SAME, SIDE],
  steps=[("Open work order BT-REL-13's Finance tab.", "Open work order BT-REL-13's Finance tab " + SEARCH % W13['number'] + '.')],
  exp=[])

# ---- 10005354 BT-REG-13 ---- (REG13 below)

def build(c, f):
    out = {}
    p0 = c['preconditions']; i = p0.find('</ul>'); tail = p0[i + 5:] if i >= 0 else ''
    out['preconditions'] = ul(f['pre']) + tail
    s = c['steps']
    if f.get('steps_full'): s = ol(f['steps_full'])
    for a, b in f.get('steps', []):
        n = s.count('<li>' + esc(a) + '</li>'); assert n == 1, (c['id'], a, n); s = s.replace('<li>' + esc(a) + '</li>', '<li>' + esc(b) + '</li>')
    if s != c['steps']: out['steps'] = s
    e = c['expected']
    for a, b in f.get('exp', []):
        n = e.count(esc(a)); assert n >= 1, (c['id'], a); e = e.replace(esc(a), esc(b))
    for junk in f.get('exp_drop', []):
        assert e.count(junk) == 1, (c['id'], junk); e = e.replace(junk, '')
    m = re.search(r'<p>(AUTOMATION:[^<]*)</p>\s*$', e); assert m, c['id']
    out['expected'] = e[:m.start()] + '<p>' + esc(STD) + '</p>' + e[m.end():]
    return out

norm = lambda h: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h or ''))).strip()
t = TMS(); only = [int(x) for x in os.environ['ONLY'].split(',')] if os.environ.get('ONLY') else sorted(F)
log = open(os.path.join(HERE, 'write-log-round2.jsonl'), 'a'); done = []
for k in only:
    c = t.case(k)
    if c['created_by'] == 2:
        print(k, 'SKIP: created by Vladimir Tomovic (TMS user 2) - never changed'); continue
    f = build(c, F[k])
    if os.environ.get('DRY'):
        print('=====', k, 'v%d' % c['version_no'], c['title'])
        for x, y in f.items(): print('--', x); print(html.unescape(re.sub(r'</li>', '\n', re.sub(r'<li>', '  - ', re.sub(r'</?(ul|ol)>', '', y)))) if x != 'expected' else norm(y))
        continue
    v0 = c['version_no']; c2 = t.case(k)
    if c2['version_no'] != v0 or c2['created_by'] == 2:
        log.write(json.dumps({'case': k, 'op': 'update', 'http': None, 'result': 'skipped: changed since read', 'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}) + '\n'); print(k, 'SKIP changed'); continue
    code, d = t.update_case(k, f); g = t.case(k)
    ok = all(g[x] == f[x] for x in f) and g['title'] == c['title'] and all(g[x] == c[x] for x in ('preconditions', 'steps', 'expected') if x not in f)
    rec = dict(case=k, op='update', fields=sorted(f), http=code, version_before=v0, version_after=g['version_no'], readback='OK' if ok else 'DIFF', at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), why='Rule 121 round 2, 9 Dec 2026 evening')
    log.write(json.dumps(rec) + '\n'); print(rec)
    if ok: done.append(k)
if done:
    r = t.call('POST', '/runs/62/items/update-version', {'case_ids': done}); print('run62', r[0], str(r[1])[:200])
    log.write(json.dumps({'op': 'run62-update-version', 'case_ids': done, 'http': r[0], 'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}) + '\n')
