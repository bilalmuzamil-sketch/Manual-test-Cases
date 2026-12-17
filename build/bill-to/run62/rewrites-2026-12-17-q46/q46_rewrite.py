"""q46_rewrite.py — 17 Dec 2026, Bill To run 62: Rule 153 rewrite of the three tests decided by the Product Owner's answer to question 46
(Chris Ward, sheet row 55: "46. (a) No box, as today. ...") and by PRD v36 (Confluence 1003585538, 17 Dec 2026 13:16 UTC) S8-R5, which now says
"A location set to "To this address" prints no box." Cases 10000926, 10005390, 10005397 (created by user 4, not Automated; Vladimir = user 2 refused).
Title + the attached-picture precondition + Expected (114(c) standing for Rule 153 tests) rewritten; steps unchanged. Before/after copies here;
run 62 items refreshed to the new version (results kept). Every quote below is checked against /tmp/claude-0/prd-billto-v36.md before writing.
Usage: /usr/bin/python3 q46_rewrite.py [--dry]"""
import json, subprocess, sys, os
T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'; D = os.path.dirname(os.path.abspath(__file__)); DRY = '--dry' in sys.argv
def c(a):
    r = subprocess.run(['curl', '-s', '--max-time', '60', '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + a, capture_output=True, text=True)
    try: return json.loads(r.stdout)
    except Exception: return {'raw': r.stdout[:300]}
PRD = open('/tmp/claude-0/prd-billto-v36.md').read()
R5 = 'Modern design: each block is its own white box with rounded corners and a thin gray border, side by side in one row. Remit Payment To prints only when the location’s Remit To is another location or a custom address, or when the Bill To is billed through IBS, as today. A location set to "To this address" prints no box.'
N1 = 'When the customer pays for itself, the address row is unchanged: a single "Bill To" block, and on the modern design the Bill To and Remit Payment To stay joined in one box with a divider, exactly as today.'
assert R5 in PRD and N1 in PRD, 'a quote is not in PRD v36 as written'
q = lambda s: s.replace('"', '&#34;').replace("'", '&#039;')
CHRIS = q('46. (a) No box, as today. "To this address" means payment goes to the shop itself, and its address is already at the top of the invoice. The box shows when the location\'s Remit To is another location or a custom address. Two exceptions, both as today: a customer billed through IBS still gets the box with the IBS address, and older invoices that already show the box keep it. No change to the build.')
SRC = (f'<p>Source: Bill To PRD v36 (Confluence 1003585538, changed 17 Dec 2026), Story 8, S8-R5: &#34;{q(R5)}&#34;</p>'
       f'<p>Changed on 17 Dec 2026 after the Product Owner&#039;s answer to question 46 (Chris Ward, question sheet row 46, 17 Dec 2026): &#34;{CHRIS}&#34;</p>')
LAST = '<p>Last checked against build v26.50.3-d33536d (Staging) on 12/17/2026.</p><p>AUTOMATION: READY</p>'
PICNOTE = lambda pic: f'<li>The attached picture {pic} shows the boxes&#039; look; it also shows a &#34;REMIT PAYMENT TO&#34; box, which does not print for a location set to &#34;To this address&#34; (PRD v36, S8-R5).</li>'
NEW = {
 '10000926': {'title': 'Modern prints no Remit Payment To box when the location\'s Remit To is "To this address"',
   'expected': ('<p><strong>Step 1:</strong></p><ul><li>The Finance tab shows work order BT-S8-2-1&#039;s invoice.</li></ul>'
     '<p><strong>Step 2:</strong></p><ul><li>The address row holds two separate boxes: &#34;CUSTOMER&#34; with &#34;BT-S8-2 Customer&#34; and its address, and &#34;BILL TO&#34; with &#34;BT-S8-2 Payer&#34;.</li><li>No &#34;REMIT PAYMENT TO&#34; box prints; Location B&#039;s own name and address are at the top of the invoice.</li></ul>'
     '<p><strong>Step 3:</strong></p><ul><li>The Finance tab shows work order BT-S8-2-2&#039;s invoice.</li></ul>'
     '<p><strong>Step 4:</strong></p><ul><li>The address row holds a single Bill To box naming &#34;BT-S8-2 Solo&#34; with its address.</li><li>No Customer box and no Remit Payment To box print.</li></ul><p></p>'
     + SRC + f'<p>S8-N1: &#34;{q(N1)}&#34;</p>' + LAST),
   'pre_from': '<p><strong>Attached pictures</strong></p>', 'pre_to': '<p><strong>Attached pictures</strong> (they show the boxes&#039; look; they also show a &#34;REMIT PAYMENT TO&#34; box, which does not print for a location set to &#34;To this address&#34;, PRD v36 S8-R5)</p>'},
 '10005390': {'title': 'Design: Modern invoice billed to someone else, Remit To "To this address", prints two boxes',
   'expected': ('<p><strong>Step 1:</strong></p><ul><li>The Finance tab shows the invoice.</li></ul>'
     '<p><strong>Step 2:</strong></p><ul><li>The row holds two separate boxes side by side, looking as in the picture: &#34;CUSTOMER&#34; with &#34;BT-D-36 Customer&#34; and &#34;BILL TO&#34; with &#34;BT-D-36 Payer&#34;.</li><li>No &#34;REMIT PAYMENT TO&#34; box prints; the location&#039;s own name and address are at the top of the invoice.</li></ul><p></p>'
     + SRC + LAST),
   'pre_from': '<li>Open the attached picture v5-modern-invoice-4-paid-by-other-remit.png at 100% zoom beside the screen.</li>', 'pre_to': '<li>Open the attached picture v5-modern-invoice-4-paid-by-other-remit.png at 100% zoom beside the screen.</li>' + PICNOTE('v5-modern-invoice-4-paid-by-other-remit.png')},
 '10005397': {'title': 'Design: Modern invoice paying for itself, Remit To "To this address", prints only the Bill To box',
   'expected': ('<p><strong>Step 1:</strong></p><ul><li>The Finance tab shows the invoice.</li></ul>'
     '<p><strong>Step 2:</strong></p><ul><li>A single &#34;BILL TO&#34; box with &#34;BT-D-42 Customer&#34;, its address and phone.</li><li>No &#34;REMIT PAYMENT TO&#34; box and no &#34;CUSTOMER&#34; box print; the location&#039;s own name and address are at the top of the invoice.</li></ul><p></p>'
     + SRC + f'<p>S8-N1: &#34;{q(N1)}&#34;</p>' + LAST),
   'pre_from': '<li>Open the attached picture v5-modern-invoice-2-one-party-remit.png at 100% zoom beside the screen.</li>', 'pre_to': '<li>Open the attached picture v5-modern-invoice-2-one-party-remit.png at 100% zoom beside the screen.</li>' + PICNOTE('v5-modern-invoice-2-one-party-remit.png')},
}
for cid, n in NEW.items():
    cs = c([f'{B}/cases/{cid}']); cs = cs.get('data', cs)
    assert cs.get('created_by') != 2, f"{cid}: Vladimir's case — never changed (Rule 38)"; assert cs.get('automation_status') != 3, f'{cid}: Automated — held (Rule 71)'
    assert n['pre_from'] in cs['preconditions'], f'{cid}: precondition anchor not found'
    body = {'title': n['title'], 'preconditions': cs['preconditions'].replace(n['pre_from'], n['pre_to'], 1), 'expected': n['expected']}
    if DRY: print(cid, json.dumps(body)[:400]); continue
    json.dump(cs, open(f'{D}/{cid}.before.json', 'w'), indent=1)
    p = c(['-X', 'PATCH', '-H', 'Content-Type: application/json', '--data', json.dumps(body), f'{B}/cases/{cid}'])
    uv = c(['-X', 'POST', '-H', 'Content-Type: application/json', '--data', json.dumps({'case_ids': [int(cid)]}), f'{B}/runs/62/items/update-version'])
    cs2 = c([f'{B}/cases/{cid}']); cs2 = cs2.get('data', cs2); json.dump(cs2, open(f'{D}/{cid}.after.json', 'w'), indent=1)
    print(json.dumps({'case': cid, 'version': cs2.get('version_no'), 'title_ok': cs2.get('title') == body['title'], 'pre_ok': cs2.get('preconditions') == body['preconditions'], 'exp_ok': cs2.get('expected') == body['expected'], 'run_update': str(uv)[:120]}))
