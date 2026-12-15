"""Bill To 15 Dec 2026: new case for PRD v35 S16-E1 (online deposit refund emails only the shop). Dry run adds it to authoring/proposals.json;
APPLY=1 creates it in folder 10000040 and adds it to run 62 (union only). Rule 142 snapshots are taken outside this script."""
import json, os, sys, html as H
sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools')
from tms_client import TMS, case_payload
e = lambda s: H.escape(s, quote=True).replace('&#x27;', '&#039;').replace('&quot;', '&#34;')
TITLE = 'An online deposit refunded after the Bill To changed emails only the shop'
PRE = [
 'The customer portal release with Bill To support is live, and the shop uses the customer portal; its online checkout is a test checkout marked "Sandbox".',
 "Sign in as a user whose role has 'View and Manage AP/AR Data', 'Work orders → Create & Edit', 'Invoicing & payments → View' and 'See Financial Data' and can take deposits.",
 'In the customer portal, Settings: Payments → Payment Notifications is on, with a shop email address whose mailbox you can read.',
 'Three customers exist that no other test uses: "BT-S16-14 Fleet", the customer the work is for, with a portal contact "BT-S16-14 Fleet Contact" whose mailbox you can read; "BT-S16-14 Payer"; and "BT-S16-14 New Payer".',
 'Work order BT-S16-14, for "BT-S16-14 Fleet", is Approved, billed to "BT-S16-14 Payer", with no deposit taken.',
 'The test card is the payment provider\'s public test card that always asks for authentication: 4000 0027 6000 3184, any future expiry date, any 3-digit security code. Asking for authentication gives you time to change the Bill To after you click "Pay" and before the payment goes through.',
]
STEPS = [
 "Open work order BT-S16-14's Finance tab (type its number in the search box at the top of the page and click its row in the results, then click the Finance tab).",
 'Click "Add Deposit", type 25.00 in "Deposit Amount" and click "Collect In Portal".',
 'In the customer portal tab that opens, in the "Collect a deposit" window, click "Continue online", then "Continue to checkout".',
 'Type 4000 0027 6000 3184 in "Card number", any future date in "MM / YY", any 3 digits in "Security code", any name in "Name on card" and any ZIP code, then click "Pay".',
 'Leave the test authentication window open. In the shop tab, open work order BT-S16-14, click the Customer card\'s "Bill To" field and pick "BT-S16-14 New Payer".',
 'Go back to the checkout tab and complete the test authentication.',
 "Reload work order BT-S16-14's Finance tab.",
 'Open the shop\'s mailbox and the mailbox of "BT-S16-14 Fleet Contact".',
]
RES = [
 ['The Finance tab shows no deposit.'],
 ['The customer portal opens in a new tab with the "Collect a deposit" window for work order BT-S16-14, "Billed to" "BT-S16-14 Payer".'],
 ['The checkout for $25.00 opens, marked "Sandbox".'],
 ['The test authentication window opens; the payment has not gone through yet.'],
 ['The "Bill To" field reads "BT-S16-14 New Payer". It is not locked, because no deposit is recorded yet.'],
 ['The payment is taken, then refunded automatically, because the Bill To changed before the payment went through.'],
 ['No $25.00 deposit is recorded on work order BT-S16-14.'],
 ['The shop\'s mailbox has the refund email for the $25.00 deposit.',
  '"BT-S16-14 Fleet Contact" gets no refund email and no deposit email, because a deposit collected in the portal is not linked to a customer contact.',
  'Neither mailbox has a "payment received" email. Source: Bill To PRD v35 (Confluence page 1003585538, 15 Dec 2026), S16-E1: "If the Bill To changes between that check and the payment going through (seconds for a card; a bank payment can take days to clear), the payment is taken, ShopView refuses to record the deposit with G3, and the portal refunds it automatically. This window is accepted for this release. The refund emails only the shop, for online and card-reader deposits alike. A deposit collected in the portal is not linked to a customer contact, so the customer gets no deposit emails, as today. No "payment received" email is sent. The platform fee is kept, as on every refund."'],
]
pre = '<ul>' + ''.join(f'<li>{e(x)}</li>' for x in PRE) + '</ul>'
steps = '<ol>' + ''.join(f'<li>{e(x)}</li>' for x in STEPS) + '</ol>'
exp = ''.join(f'<p><strong>Step {i}:</strong></p><ul>' + ''.join(f'<li>{e(b)}</li>' for b in r) + '</ul>' for i, r in enumerate(RES, 1))
exp += '<p></p><p>Not yet checked against a build.</p><p>AUTOMATION: HOLD - step 8 needs real mailboxes</p>'
F = dict(title=TITLE, template=1, preconditions=pre, steps=steps, steps_separated=None, expected=exp, priority=2, is_deferred=False, type=7,
         automation_status=1, automation_type=1, test_layer=1, refs='SV-12318 (S16-E1 G3)')
P = json.load(open('authoring/proposals.json')); P['NEW-S16-E1-online'] = {'fields': {k: F[k] for k in ('title', 'preconditions', 'steps', 'expected')}}
json.dump(P, open('authoring/proposals.json', 'w'), indent=1)
if os.environ.get('APPLY') == '1':
    t = TMS(log_path='ops-v35-2026-12-15.jsonl'); res = {}
    code, d = t.create_case(10000040, case_payload(**F)); cid = (d.get('data', d) or {}).get('id'); res['create'] = (code, cid)
    res['verify_bad'] = t.verify_case(cid, {k: F[k] for k in ('title', 'preconditions', 'steps', 'expected', 'refs')})
    items = {i['case_id'] for i in t.get_all('/runs/62/items')}
    if cid not in items:
        code, _ = t.call('POST', '/runs/62/items', {'selection': {'mode': 'ids', 'case_ids': [cid]}}); t.log('add_run_items', 62, code, json.dumps([cid])); res['run_add'] = code
    res['in_run'] = cid in {i['case_id'] for i in t.get_all('/runs/62/items')}
    json.dump(res, open('create-v35-result-2026-12-15.json', 'w'), indent=1); print(res)
else:
    print('dry run: proposals.json now holds', list(P))
