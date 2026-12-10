"""10 Dec 2026 - (1) the six staging deposit tests (C10000837, 838, C10005345, 5521, 5937, 5938): the "deposit link" / "second
browser" wording is replaced by the route walked on staging today with our own records (probe staging-before/p52: "Add Deposit" ->
"Collect In Portal" -> portal tab "Collect Deposit" -> "Continue online" -> "Continue to checkout" -> Sandbox checkout -> "Pay";
DEP-4879), the test card is named (QA lead, 10 Dec 2026), "Submit Deposit" -> "Record Deposit" (the button in the Create Deposit
window), and the checked line says the portal steps were checked on staging. (2) C10000827 / C10000828: "Convert to Billable" was
seen on qb1 today in the run's own results (screenshots 7-8 of each, same build) -> 'Last checked ... 12/10/2026'.
Expected wording untouched (only the checked line). Step count unchanged. Ours only. Fenced by tms_results_guard (Rule 125).
DRY=1 writes nothing and saves the new bodies for check_tester_runnable --bodies."""
import sys, os, json, datetime
sys.path.insert(0, 'tms'); from tms_client import TMS
DRY = os.environ.get('DRY') == '1'
Q = '&#34;'
q = lambda s: s.replace('"', Q).replace("'", '&#039;')
CARD = 'type 4242 4242 4242 4242 in "Card information" with any future date and any 3 digits, any name in "Name on card" and any 5-digit ZIP, then click "Pay"'
STEP = {
 'Create a customer portal deposit link for $25.00 (the existing deposit link action).':
   'Create the $25.00 customer portal deposit link: click "Add Deposit", type 25.00 in "Deposit Amount" and click "Collect In Portal". The customer portal opens in a new tab with a "Collect Deposit" window for this work order; leave that tab open.',
 'In the second browser, open the deposit link.':
   'Go back to the customer portal tab and, in the "Collect Deposit" window, click "Continue online", then "Continue to checkout".',
 'Pay the $25.00 with the test card.':
   'Pay the $25.00 with the test card: ' + CARD + '. (The checkout adds a card fee, so the total it shows is more than $25.00.)',
}
PRE = {
 'A second browser (or a private window) is open for the portal payment page, and a test card is available.':
   'The test card is the payment provider\'s public test card: 4242 4242 4242 4242, any future expiry date, any 3-digit CVC. Staging\'s card checkout is marked "Sandbox" (a test checkout), so no real money moves.',
 'create a customer portal deposit link for $25.00, then click "Create Invoice"':
   'click "Add Deposit", type 25.00 in "Deposit Amount" and click "Collect In Portal" (the customer portal opens in a new tab with a "Collect Deposit" window; leave it open), then, back on the work order tab, click "Create Invoice"',
 'Then, in a second browser or a private window, open the deposit link and pay the $25.00 with a test card.':
   'Then go back to the customer portal tab, click "Continue online", then "Continue to checkout", and pay the $25.00 with the test card: ' + CARD + '.',
 'In a second browser or a private window, open the deposit link and pay the $25.00 with a test card:':
   'Go back to the customer portal tab, click "Continue online", then "Continue to checkout", and pay the $25.00 with the test card (' + CARD + '):',
 'with "Add Deposit" and "Submit Deposit"': 'with "Add Deposit" and "Record Deposit"',
}
OLDLINE = '<p>Partly checked against build v26.48.3-eb29626 (QA site qb1) on 12/9/2026; not yet seen on that build: the customer portal (not reachable from this QA site; the portal runs on staging)'
NEWLINE = '<p>Partly checked against build v26.48.3-eb29626 (QA site qb1) on 12/9/2026; its customer portal steps were checked on staging (build v26.48.3-12d4bd9, before Bill To reached staging) on 12/10/2026'
CB_OLD = '<p>Partly checked against build v26.48.3-eb29626 (QA site qb1) on 12/9/2026; not yet seen on that build: &#34;Convert to Billable&#34; menu item (it shows only on a No Charge work order).</p>'.replace('seen on that build: &#34;', 'seen on that build: the &#34;')
CB_NEW = '<p>Last checked against build v26.48.3-eb29626 (QA site qb1) on 12/10/2026.</p>'
t = TMS(); log = open('apply/write-log-deposit-route-2026-12-10.jsonl', 'a'); done = []; bodies = {}
for cid in [10000837, 10000838, 10005345, 10005521, 10005937, 10005938, 10000827, 10000828]:
    c = t.case(cid); assert str(c['created_by']) == '4', (cid, c['created_by']); new = {}
    st, pr, ex = c['steps'], c['preconditions'], c['expected']; nrep = 0
    for o, n in STEP.items():
        k = st.count(q(o)); assert k <= 1, (cid, o); nrep += k; st = st.replace(q(o), q(n))
    for o, n in PRE.items():
        k = pr.count(q(o)); assert k <= 1, (cid, o); nrep += k; pr = pr.replace(q(o), q(n))
    if cid in (10000827, 10000828):
        assert ex.count(CB_OLD) == 1, cid; ex = ex.replace(CB_OLD, CB_NEW); nrep += 1
    else:
        assert ex.count(OLDLINE) == 1, cid; ex2 = ex.replace(OLDLINE + '.</p>', NEWLINE + '.</p>').replace(OLDLINE + ';', NEWLINE + '; not yet seen:'); assert ex2 != ex, cid; ex = ex2; nrep += 1
        assert 'second browser' not in st + pr and 'deposit link and pay' not in pr and 'Submit Deposit' not in pr, cid
    assert st.count('<li>') == c['steps'].count('<li>'), cid
    if st != c['steps']: new['steps'] = st
    if pr != c['preconditions']: new['preconditions'] = pr
    if ex != c['expected']: new['expected'] = ex
    bodies[str(cid)] = dict(c, **new); print(cid, 'replacements', nrep, 'fields', sorted(new))
    if DRY: continue
    t.update_case(cid, new); r = t.case(cid); ok = all(r[f] == v for f, v in new.items()) and all(r[f] == c[f] for f in ('steps', 'preconditions', 'expected') if f not in new)
    print('  ', c['version_no'], '->', r['version_no'], ok); done += [cid] if ok else []
    log.write(json.dumps({'ts': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'op': 'update_case', 'case': cid, 'fields': sorted(new), 'readback_ok': ok}) + '\n')
json.dump(bodies, open('/tmp/claude-0/s/251706331645/scratchpad/deposit-route-bodies.json', 'w'))
if done: print('update-version:', t.call('POST', '/runs/62/items/update-version', {'case_ids': done}))
