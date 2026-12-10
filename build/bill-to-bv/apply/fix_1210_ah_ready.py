"""10 Dec 2026 (evening) - the four Accounting Hub tests made for Bill To (ours, created_by 4): C10000848, C10000850, C10000851, C10000852.
Accounting Hub now receives ShopView's invoices on the Bill To test site (Dipesh, Slack 10 Dec: Go Live done; our invoices S-20282/83/
304/312 listed under Test-SV-12289 PV Payer - probe q46). Everything below was SEEN on sv12289 build v26.48.3-8cd0422 today (q46, q47, q48):
  - preconditions: the "On hold" line goes; lines added (only where the test uses them): the Admin role's Accounting permissions; how an
    invoice is numbered and found in AccountingHub; how to open a customer's account; where AR aging is.
  - steps (wording only, same count): 850 "Reverse the invoice." -> three dots -> "Reverse"; 850 step 8 -> the payers' "Transaction
    History" (the AccountingHub invoice page has no history control); 851 payment step -> "New Payment" window labels.
  - expected: checked line re-stamped; marker READY. Expected wording untouched.
Vladimir Tomovic's C10005190 is NOT touched (Rule 38). Fenced by tms_results_guard (Rule 125). DRY=1 writes nothing."""
import sys, os, json, datetime, re
sys.path.insert(0, 'tms'); from tms_client import TMS
DRY = os.environ.get('DRY') == '1'; Q = '&#34;'
q = lambda s: s.replace('"', Q)
HOLD = ('<li>On hold: AccountingHub is switched on for the Bill To test site, but on 12/10/2026 nothing from ShopView had reached it yet '
        '(its Customers and Invoices lists were empty), so this test cannot be run there yet.</li>')
ROUTE_KEY = 'you open AccountingHub by clicking'
L_ROLE = q('On the Bill To test site the "Admin" role has everything ticked (Settings, "Roles &amp; Permissions", "Admin" says "This role has '
           'every permission enabled"), including "Accounting access" and the "Sales" and "Reports" ticks under "Accounting", so a user with the '
           '"Admin" role covers this test, AccountingHub included.')
L_INV = q('In AccountingHub an invoice is listed under a shorter number: "S-" and the last part of the work order number (for example '
          'ShopView invoice INV-S12289-20304 is "S-20304" there). Click "Invoices" (under Sales), type that number in the "Filter" box and '
          'click the row. A new invoice can take a few minutes to arrive in AccountingHub.')
L_CUST = q('A customer\'s account in AccountingHub: click "Customers" (under Sales), type the name in the search box and click the row; '
           'the page shows "Open balance", "Deposits held" and "Transaction History".').replace("'", '&#039;')
L_AR = q('AR aging in AccountingHub: click "All reports" (under Reports), then "AR aging" (under Accounts receivable); it has one row per customer.')
ADD = {10000848: [L_ROLE, L_INV, L_AR], 10000850: [L_ROLE, L_CUST], 10000851: [L_ROLE, L_CUST], 10000852: [L_ROLE, L_INV]}
STEPS = {10000850: [('<li>Reverse the invoice.</li>', q('<li>On the Finance tab, click the three dots on the invoice, then "Reverse".</li>')),
                    (q('<li>In AccountingHub, open the history of work order BT-S18-2&#039;s invoice number.</li>').replace('&#34;', '"'),
                     q('<li>In AccountingHub, open the account of "BT-S18-2 Payer" and then of "BT-S18-2 New Payer", and read their "Transaction History".</li>'))],
         10000851: [(q('<li>Record a payment of $160.00 from "BT-S18-3 Payer" on the invoice.</li>'),
                     q('<li>Click "New Payment"; in the "New Customer Payment" window pick a "Payment Method", type 160.00 in the Payment box on the invoice&#039;s row and click "Make Payment".</li>'))]}
OLDCHK = 'Partly checked against build v26.48.3-eb29626 (QA site qb1) on 12/9/2026; not yet seen on that build: AccountingHub (the Accounting module is not switched on for this test site).'
NEWCHK = {c: 'Last checked against build v26.48.3-8cd0422 (QA site sv12289) on 12/10/2026.' for c in ADD}
NEWCHK[10000850] = ('Last checked against build v26.48.3-8cd0422 (QA site sv12289) on 12/10/2026; its "Bill To" steps after "Reverse" were '
                    'checked on build v26.48.3-eb29626 (QA site qb1) on 12/9/2026. Not yet seen: how a reversed invoice is shown in '
                    'AccountingHub (that is this test&#039;s own step 2, not done while checking).').replace('"', Q)
OLDM = 'AUTOMATION: HOLD - AccountingHub on this test site does not receive anything from ShopView yet'; NEWM = 'AUTOMATION: READY'
t = TMS(); log = open('apply/write-log-ah-ready-2026-12-10.jsonl', 'a'); done = []; bodies = {}
for cid, adds in ADD.items():
    c = t.case(cid); assert str(c['created_by']) == '4', cid; assert c.get('automation_status') != 3, cid
    p, s, e = c['preconditions'], c['steps'], c['expected']
    assert p.count(HOLD) == 1, (cid, 'hold'); p = p.replace(HOLD, '')
    p, nfix = re.subn(r'</li>([^<]+)<li>', r'</li><li>\1</li><li>', p)
    if p.startswith('<ul>') and not p.startswith('<ul><li>'): p, k = re.subn(r'^<ul>([^<]+)<li>', r'<ul><li>\1</li><li>', p); nfix += k
    i = p.index(ROUTE_KEY); end = p.index('</li>', i) + 5; p = p[:end] + ''.join('<li>' + a + '</li>' for a in adds) + p[end:]
    assert not re.search(r'</li>[^<]+<li>', p) and p.count('<li>') == p.count('</li>'), cid
    for o, n in STEPS.get(cid, []):
        if s.count(o) != 1: o = o.replace('"', Q)
        assert s.count(o) == 1, (cid, o[:50]); s = s.replace(o, n)
    assert s.count('<li>') == c['steps'].count('<li>')
    assert e.count(OLDCHK) == 1 and e.count(OLDM) == 1, (cid, 'expected lines')
    e = e.replace(OLDCHK, NEWCHK[cid]).replace(OLDM, NEWM)
    new = {'preconditions': p, 'steps': s, 'expected': e}; bodies[str(cid)] = dict(c, **new)
    if DRY: print(cid, 'DRY ok, loose lines put in list:', nfix); continue
    t.update_case(cid, new); r = t.case(cid); ok = all(r[k] == v for k, v in new.items())
    print(cid, c['version_no'], '->', r['version_no'], ok); done += [cid] if ok else []
    log.write(json.dumps({'ts': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'op': 'update_case', 'case': cid,
                          'fields': 'preconditions (hold line out, route lines in), steps (wording, same count), expected (checked line, marker READY)',
                          'readback_ok': ok}) + '\n')
json.dump(bodies, open('/tmp/claude-0/s/251706331645/scratchpad/ah-ready-bodies.json', 'w'))
if done: print('update-version:', t.call('POST', '/runs/62/items/update-version', {'case_ids': done}))
