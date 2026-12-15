"""C10006526 (FM - Bill To): one action per step (Rule 135) and the labels the 15 Dec run on sv12289 showed
("Create Deposit" window, "3D Secure 2 Test Page" with "FAIL"/"COMPLETE"). Expected results stay from PRD v35;
G3 message quoted from the PRD's message table. Run 62 entry has no results, so its pinned version is moved."""
import sys, json, html
sys.path.insert(0, '../../../testing-tools')
from tms_client import TMS, case_payload
FIELDS = ('title','template','preconditions','steps','steps_separated','expected','priority','is_deferred','type','automation_status','automation_type','test_layer','refs')
t = TMS(log_path='ops-v35-2026-12-15.jsonl')
cur = t.case(10006526); cur = cur.get('data', cur)
json.dump(cur, open('before-relabel-10006526.json', 'w'), indent=1)
q = lambda s: html.escape(s, quote=True)
steps = [
 "Open work order BT-S16-14's Finance tab (type its number in the search box at the top of the page, click its row in the results, then click the Finance tab).",
 'Click "Add Deposit".',
 'In the "Create Deposit" window, type 25.00 in "Deposit Amount".',
 'Click "Collect In Portal".',
 'In the customer portal tab that opens, in the "Collect a deposit" window, click "Continue online".',
 'Click "Continue to checkout".',
 'Fill in the card form: 4000 0027 6000 3184 in "Card number", any future date in "MM / YY", any 3 digits in "Security code", any name in "Name on card" and any ZIP code.',
 'Click "Pay". Leave the checkout tab as it is.',
 'In the shop tab, open work order BT-S16-14.',
 'Click the Customer card\'s "Bill To" field and pick "BT-S16-14 New Payer".',
 'Go back to the checkout tab and, in the "3D Secure 2 Test Page" window, click "COMPLETE".',
 "In the shop tab, reload work order BT-S16-14's Finance tab.",
 'Open the shop\'s mailbox and the mailbox of "BT-S16-14 Fleet Contact".',
]
res = [
 ['The Finance tab shows no deposit.'],
 ['The "Create Deposit" window opens.'],
 ['"Deposit Amount" shows $25.00.'],
 ['The customer portal opens in a new tab with the "Collect a deposit" window for work order BT-S16-14, "Billed to" "BT-S16-14 Payer".'],
 ['The "Continue to checkout" button shows.'],
 ['The checkout for $25.00 opens, marked "Sandbox".'],
 ['The card form is filled in.'],
 ['The "3D Secure 2 Test Page" window opens with the buttons "FAIL" and "COMPLETE"; the payment has not gone through yet.'],
 ['The work order shows "Bill To" "BT-S16-14 Payer".'],
 ['The "Bill To" field reads "BT-S16-14 New Payer". It is not locked, because no deposit is recorded yet.'],
 ['The payment is taken, then refunded automatically, because the Bill To changed before the payment went through.',
  'The portal shows the message "This work order is now billed to another customer. Contact the shop."'],
 ['No $25.00 deposit is recorded on work order BT-S16-14.'],
 ['The shop\'s mailbox has the refund email for the $25.00 deposit.',
  '"BT-S16-14 Fleet Contact" gets no refund email and no deposit email, because a deposit collected in the portal is not linked to a customer contact.',
  'Neither mailbox has a "payment received" email.'],
]
S16E1 = 'If the Bill To changes between that check and the payment going through (seconds for a card; a bank payment can take days to clear), the payment is taken, ShopView refuses to record the deposit with G3, and the portal refunds it automatically. This window is accepted for this release. The refund emails only the shop, for online and card-reader deposits alike. A deposit collected in the portal is not linked to a customer contact, so the customer gets no deposit emails, as today. No "payment received" email is sent. The platform fee is kept, as on every refund.'
G3 = 'This work order is now billed to another customer. Contact the shop.'
new = {k: cur[k] for k in FIELDS if k in cur}
new['steps'] = '<ol>' + ''.join('<li>%s</li>' % q(s) for s in steps) + '</ol>'
exp = ''.join('<p><strong>Step %d:</strong></p><ul>%s</ul>' % (i+1, ''.join('<li>%s</li>' % q(b) for b in bs)) for i, bs in enumerate(res))
exp += '<p></p><p>Source: Bill To PRD v35 (Confluence page 1003585538, 15 Dec 2026), S16-E1: %s</p>' % q('"' + S16E1 + '"')
exp += '<p>Bill To PRD v35, messages table, G3: %s</p>' % q('"' + G3 + '"')
exp += '<p>Steps 1 to 12 last checked against build v26.50.2-ab9ad31 (sv12289) on 12/15/2026.</p><p>AUTOMATION: HOLD - step 13 needs real mailboxes</p>'
new['expected'] = exp
assert len(steps) == len(res) == 13
P = json.load(open('../authoring/proposals.json'))
P['NEW-S16-E1-online-refund'] = {'fields': {k: new[k] for k in ('title','preconditions','steps','expected')}}
json.dump(P, open('../authoring/proposals.json', 'w'), indent=1)
if '--apply' in sys.argv:
    code, _ = t.update_case(10006526, case_payload(**new))
    bad = t.verify_case(10006526, {k: new[k] for k in ('title','preconditions','steps','expected','refs')})
    back = t.case(10006526); back = back.get('data', back)
    item = [i for i in t.get_all('/runs/62/items') if i['case_id'] == 10006526][0]
    up = None
    if not item.get('latest_result'):
        up = t.call('POST', '/runs/62/items/update-version', {'item_ids': [item['id']]})
    item2 = [i for i in t.get_all('/runs/62/items') if i['case_id'] == 10006526][0]
    out = {'http': code, 'verify_bad': bad, 'version_no': back.get('version_no'), 'run_item_before': item['version_no'], 'run_item_after': item2['version_no'], 'update_version': str(up)[:200]}
    json.dump(out, open('relabel-10006526-result-2026-12-15.json', 'w'), indent=1); print(out)
