# QA lead's answers of 10 Dec 2026 to the three open Bill To questions:
#  1 "a"  -> add a staging line (location + QuickBooks company) to the nine QuickBooks tests that name only the QA site's company.
#  2 "Move if that makes the test runnable" -> Vladimir's C10005180 moved from production-vs-staging to staging before/after the release,
#    using the before-release screenshot taken on staging 9 Dec (round 2). Named by him, so Rule 38 does not block THIS test only.
#  3 "change it if that makes the test runnable" -> C10005354 expected of steps 2, 6, 10 ("Close the before-release screenshot").
# Guard: version_no re-read just before the write; read back after; run 62 moved to the new versions. DRY=1 prints only.
import json, sys, os, re, html, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tms')); from tms_client import TMS
t = TMS()
def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&#34;').replace("'", '&#039;')
def ul(items): return '<ul>' + ''.join('<li>' + esc(x) + '</li>' for x in items) + '</ul>'
norm = lambda h: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h or ''))).strip()
F = {}

# 1 — nine QuickBooks tests (none is Vladimir's; C10000845 has no QuickBooks company, C10000846 is already staging-only)
QA1 = ('Work at the location "Fort Worth Fleet Center" (the one linked to QuickBooks on this test site). It is connected to the QuickBooks '
       'Online sandbox company "QA 1 CA" (Fort Worth Fleet Center is a Canadian location): in a second tab sign in at https://sandbox.qbo.intuit.com/ '
       'and choose "QA 1 CA"; if another company opens, switch to "QA 1 CA" before looking.')
STG = (' On staging, once Bill To is on staging: work at the location "Staging Heavy Duty - 9919" instead. It sends to the QuickBooks sandbox '
       'company "STAGING Canada": in a second tab sign in at https://sandbox.qbo.intuit.com/; to pick the company open '
       'https://sandbox.qbo.intuit.com/login?deeplinkcompanyid=1 ("Choose your company") and click "STAGING Canada". Check it is the right '
       'company: type S2-42835 in the search bar at the top; it shows an invoice for $316.05.')
for k in [10000841, 10000842, 10000843, 10000844, 10000847, 10001745, 10005346, 10005347, 10005348]:
    c = t.case(k); assert c['created_by'] != 2, k
    p = c['preconditions']; assert p.count(esc(QA1)) == 1, k; assert 'STAGING Canada' not in p, k
    F[k] = (c, {'preconditions': p.replace(esc(QA1), esc(QA1 + STG), 1)})

# 2 — Vladimir's C10005180
FOLDER = "the QA team's Bill To before-values folder (build/bill-to-bv/staging-before in the test-case repository)"
WHEN = 'on staging on 12/9/2026, before the Bill To release reached staging (staging build v26.48.3-12d4bd9)'
c = t.case(10005180); assert c['created_by'] == 2
p0 = c['preconditions']; i = p0.find('</ul>'); tail = p0[i + 5:]; assert 'attachments/5061' in tail
PRE = ['Sign in to staging (app.staging.shopview.com) as the shared Admin user, the user the before values were taken with (its role includes '
       "'Work orders → Create & Edit', 'Invoicing & payments → View' and 'See Financial Data', and it can send invoices and estimates), at the "
       'location "Staging Heavy Duty - 9919". Run this on staging after the Bill To release has reached staging.',
       'Customer "BT-S9-10 Solo" is the staging customer "Test-SV-12289 BT-S9-10 Solo", which no other test uses and bills itself. It has two '
       'contacts with email addresses, added in this order: "Zack Young BT-S9-10" first, then "Bella Baker BT-S9-10", so the order they were '
       'added in differs from A to Z.',
       'Work order BT-S9-10 is its work order S2-43600, billing itself, invoiced %s: invoice INV-S2-43600, total $63.00. The records are owned '
       'by this test, so nothing needs restoring.' % WHEN,
       'Before the release, a screenshot of the invoice\'s email window ("Sending invoice") was saved %s: the file '
       '"BT-S9-10-invoice-email-window-before.png" in %s (below: the before-release screenshot), with the file '
       '"BT-S9-10-invoice-email-window-before.txt" holding the window\'s text. The window was closed without sending.' % (WHEN, FOLDER),
       'Since then, no contact of the customer was added, changed or removed.',
       'The picture attached below ("before-p5-invoice-email.png") only shows what the window looks like, for another customer; compare '
       'against the before-release screenshot named above.',
       "Use the same user and the same location, and make sure the app's time-zone setting and your computer's time zone are both the same as "
       'when the before-release copy above was made (America/Edmonton, Mountain time).',
       'In this same sitting, keep the before-release screenshot open side by side with the screen, and take a screenshot of both sides for each result.']
STEPS = ['Open the before-release screenshot of work order BT-S9-10\'s invoice email window, "BT-S9-10-invoice-email-window-before.png".',
         'Close the before-release screenshot.',
         "On staging, open work order BT-S9-10's Finance tab (type S2-43600 in the search box at the top of the page and click its row in the "
         'results, then the Finance tab).',
         'Open the invoice\'s email window (the envelope icon "Send email" in the row of icons at the top right of the Finance tab).',
         'Take a screenshot of the window.',
         'Close the window without sending (the cross at its top right).']
EXP = ['The window lists "Zack Young BT-S9-10" and "Bella Baker BT-S9-10". Note which of them are ticked, or that none is.',
       'The screenshot closes.',
       'The Finance tab shows the invoice.',
       'The window lists "Zack Young BT-S9-10" and "Bella Baker BT-S9-10", and exactly the contacts noted in step 1 are ticked.',
       'The two screenshots show the same contacts ticked.',
       'The window closes and no email is sent.']
STD = 'AUTOMATION: HOLD - needs the before values taken on staging before Bill To reaches staging; run on staging after it arrives'
e = ''.join('<p><strong>Step %d:</strong></p><ul><li>%s</li></ul>' % (n + 1, esc(x)) for n, x in enumerate(EXP)) + '<p></p><p>' + esc(STD) + '</p>'
F[10005180] = (c, {'title': 'Self-billed send window ticks the same contacts before and after the release',
                   'preconditions': ul(PRE) + tail, 'steps': '<ol>' + ''.join('<li>' + esc(x) + '</li>' for x in STEPS) + '</ol>', 'expected': e})

# 3 — C10005354 steps 2, 6, 10
c = t.case(10005354); x = c['expected']
for n in (2, 6, 10):
    a = '<p><strong>Step %d:</strong></p><ul><li>The window closes and nothing is sent.</li></ul>' % n
    assert x.count(a) == 1, n; x = x.replace(a, '<p><strong>Step %d:</strong></p><ul><li>The screenshot closes.</li></ul>' % n)
F[10005354] = (c, {'expected': x})

log = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'write-log-answers-2026-12-10.jsonl'), 'a'); done = []
for k, (c, f) in F.items():
    if os.environ.get('DRY'): print('==', k, json.dumps({y: norm(z)[:900] for y, z in f.items()}, ensure_ascii=False)); continue
    assert t.case(k)['version_no'] == c['version_no'], k
    code, d = t.update_case(k, f); g = t.case(k)
    ok = all((g[y] == f[y]) if y == 'title' else norm(g[y]) == norm(f[y]) for y in f) and all(g[y] == c[y] for y in ('preconditions', 'steps', 'expected', 'title') if y not in f)
    rec = dict(case=k, op='update', http=code, from_version=c['version_no'], version=g['version_no'], fields=sorted(f), readback='OK' if ok else 'DIFF',
               at=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), why='QA lead 10 Dec 2026 answers 1a / 2 move / 3 change')
    log.write(json.dumps(rec) + '\n'); log.flush(); print(rec); done.append(k)
if done: print('run62', t.call('POST', '/runs/62/items/update-version', {'case_ids': done}))
