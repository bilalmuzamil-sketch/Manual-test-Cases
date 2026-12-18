"""Bill To, 18 Dec 2026 (SV-14445 follow-up, Rule 147 checks 6 and 7; QA lead: "Named set, both suites (Recommended)",
state check "Requirements only", no live-build check). Five new cases BT-T1..BT-T5 (BT-T1 is SV-14445 itself, made from the
ticket, Rule 128). Dry run writes authoring/proposals.json and drafts-as-cases.json; APPLY=1 runs the readiness and timing gates,
creates the cases, reads each back and adds them to run 62 (union only). Rule 142 photos are taken outside this script."""
import json, os, sys, html, subprocess
sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools')
from tms_client import TMS, case_payload
HERE = os.path.dirname(os.path.abspath(__file__))
LIVE = os.path.join(HERE, '..', 'currency-2026-12-15', 'tms-live-2026-12-15.json')
APPLY = os.environ.get('APPLY') == '1'
e = lambda s: html.escape(s, quote=True).replace('&#x27;', '&#039;').replace('&quot;', '&#34;')


def ul(items): return '<ul>' + ''.join(f'<li>{e(i)}</li>' for i in items) + '</ul>'
def ol(items): return '<ol>' + ''.join(f'<li>{e(i)}</li>' for i in items) + '</ol>'


def exp(results, tail):
    out = ''.join(f'<p><strong>Step {n}:</strong></p>' + ul(items) for n, items in enumerate(results, 1))
    return out + '<p></p>' + ''.join(f'<p>{e(x)}</p>' for x in tail)


SIGN = ("Sign in as a user whose role has 'Customers → View', 'View and Manage AP/AR Data', 'Work orders → Create & Edit', "
        "'Invoicing & payments → View' and 'See Financial Data' and can create invoices.")
QUICK = 'This test needs quick hands: do the steps marked "straight away" one after the other without pausing, within about a second.'
NOTCHK = 'Not yet checked against a build.'
NEW = []

NEW.append(dict(key='BT-T1', section=10000032, refs='SV-14445, SV-12309 (S3-R5 S7-R1)',
  title='Changing the Bill To as the discount warning opens still creates the invoice',
  pre=[SIGN,
       'Have three customers created for this test, "BT-T1 Fleet", "BT-T1 Payer" and "BT-T1 New Payer", all on the COD credit term.',
       'Have a work order for "BT-T1 Fleet" created for this test with one line carrying one part sold at $100.00, Complete and ready to invoice, whose "Bill To" was picked as "BT-T1 Payer" (work order BT-T1).',
       'Work order BT-T1 has a work order discount of $150.00, larger than its $100.00 subtotal: from the work order\'s menu, "Add Work Order Fee / Discount", Type "Discount", Calculation type "Flat Amount", Amount 150.00, then "Add Discount".',
       QUICK],
  steps=["Open work order BT-T1's Finance tab.", 'Expand the Customer card.', 'Click "Create Invoice".',
         'Straight away, while the "Discount exceeds subtotal" window is still opening, pick "BT-T1 New Payer" in the "Bill To" field.',
         'Straight away, before the Bill To change finishes saving, click "Continue" in the "Discount exceeds subtotal" window.',
         'Click the print icon ("Print") on the Finance tab.'],
  res=[['The Finance tab shows "Create Invoice".'],
       ['"Bill To" reads "BT-T1 Payer".'],
       ['The "Discount exceeds subtotal" window starts to open.'],
       ['"Bill To" reads "BT-T1 New Payer".'],
       ['The window closes and the invoice is created, billed to "BT-T1 New Payer".',
        'If the Bill To cannot be saved or the invoice cannot be created, a message says why. The window never closes with no invoice and no message.'],
       ['The invoice\'s PDF opens; its "Bill To" block names "BT-T1 New Payer", not "BT-T1 Payer".']],
  tail=['What you should see today (SV-14445, In Progress): at step 5 the window closes, no invoice is created and no message appears. '
        '(1) Exactly that: mark this test FAILED and raise nothing new. (2) It fails in a different way: that is a new problem, report it. '
        '(3) It passes: the fix has shipped, say so in the run.', NOTCHK, 'AUTOMATION: READY - EXPECT FAIL (SV-14445)']))

NEW.append(dict(key='BT-T2', section=10000032, refs='SV-12309 (S3-R5 S7-R1), SV-12307 (S5-R1)',
  title='Create Invoice right after a Bill To change bills the payer the page shows',
  pre=[SIGN,
       'Have three customers created for this test, "BT-T2 Fleet", "BT-T2 Payer" and "BT-T2 New Payer", all on the COD credit term.',
       'Have a work order for "BT-T2 Fleet" created for this test with one line carrying one part sold at $100.00, and no fees or discounts, Complete and ready to invoice, whose "Bill To" was picked as "BT-T2 Payer" (work order BT-T2).',
       QUICK],
  steps=["Open work order BT-T2's Finance tab.", 'Expand the Customer card.', 'Pick "BT-T2 New Payer" in the "Bill To" field.',
         'Straight away, before the Bill To change finishes saving, click "Create Invoice".', 'Click the print icon ("Print") on the Finance tab.',
         'Reload the page.', 'Expand the Customer card.'],
  res=[['The Finance tab shows "Create Invoice".'],
       ['"Bill To" reads "BT-T2 Payer".'],
       ['"Bill To" reads "BT-T2 New Payer".'],
       ['The invoice is created.',
        'If the Bill To change could not be saved first, a message says why and "Bill To" goes back to "BT-T2 Payer". It never stays on "BT-T2 New Payer" with no message.'],
       ['The invoice\'s PDF opens; its "Bill To" block names the same customer that "Bill To" shows on the page ("BT-T2 New Payer" when no message appeared).'],
       ['Work order BT-T2 opens as Invoiced.'],
       ['"Bill To" names the same customer as the invoice\'s "Bill To" block, and the field is read-only.']],
  tail=[NOTCHK, 'AUTOMATION: READY']))

NEW.append(dict(key='BT-T3', section=10000030, refs='SV-12312 (S10-R2), SV-12307 (S5-R4), SV-12305 (S3-R5)',
  title='Add Deposit right after a Bill To change puts the deposit on the new payer',
  pre=[SIGN.replace("'Invoicing & payments → View'", "'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' (needed for Add Deposit)"),
       'Have three customers created for this test, "BT-T3 Fleet", "BT-T3 Payer" and "BT-T3 New Payer".',
       'Have an Approved work order for "BT-T3 Fleet" created for this test, billed to "BT-T3 Payer", with no deposits (work order BT-T3).',
       QUICK],
  steps=["Open work order BT-T3's Finance tab.", 'Expand the Customer card.', 'Pick "BT-T3 New Payer" in the "Bill To" field.',
         'Straight away, before the Bill To change finishes saving, click "Add Deposit".', 'In the "Create Deposit" window, pick any "Payment Method".',
         'Enter 10.00 in "Deposit Amount".', 'Click "Record Deposit".', 'Open the Deposits tab of "BT-T3 New Payer".', 'Open the Deposits tab of "BT-T3 Payer".'],
  res=[['The Finance tab shows "Add Deposit".'],
       ['"Bill To" reads "BT-T3 Payer".'],
       ['"Bill To" reads "BT-T3 New Payer".'],
       ['The "Create Deposit" window opens.'],
       ['A payment method is picked.'],
       ['"Deposit Amount" reads 10.00.'],
       ['The window closes and the Finance tab lists the $10.00 deposit.', '"Bill To" reads "BT-T3 New Payer" and is now read-only, because a deposit is held.'],
       ['The $10.00 deposit for work order BT-T3 is listed.'],
       ['No deposit for work order BT-T3 is listed.']],
  tail=[NOTCHK, 'AUTOMATION: READY']))

NEW.append(dict(key='BT-T4', section=10000032, refs='SV-12309 (S7-R8 S7-R9 M2), SV-12305 (S3-R5)',
  title='Create Invoice right after picking a payer on Credit Hold is refused',
  pre=[SIGN,
       'Have three customers created for this test: "BT-T4 Fleet" and "BT-T4 Payer" on the COD credit term, and "BT-T4 Held Payer" on the Credit Hold credit term.',
       'Have a work order for "BT-T4 Fleet" created for this test with one line carrying one part sold at $100.00, and no fees or discounts, Complete and ready to invoice, whose "Bill To" was picked as "BT-T4 Payer" (work order BT-T4).',
       QUICK],
  steps=["Open work order BT-T4's Finance tab.", 'Expand the Customer card.', 'Pick "BT-T4 Held Payer" in the "Bill To" field.',
         'Straight away, before the Bill To change finishes saving, click "Create Invoice".', 'Reload the page.'],
  res=[['The Finance tab shows "Create Invoice".'],
       ['"Bill To" reads "BT-T4 Payer".'],
       ['"Bill To" reads "BT-T4 Held Payer".'],
       ['One error toast shows "Cannot invoice. The Bill To customer, BT-T4 Held Payer, is on Credit Hold", with a "Change Bill To" button; no second error toast shows.',
        'No invoice is created.'],
       ['The Finance tab lists no invoice, the banner "Cannot invoice. The Bill To customer, BT-T4 Held Payer, is on Credit Hold" shows, and "Create Invoice" is disabled.']],
  tail=[NOTCHK, 'AUTOMATION: READY']))

NEW.append(dict(key='BT-T5', section=10000032, refs='SV-12309 (S7-R1), SV-12305 (S3-R5)',
  title='Double-clicking Create Invoice after a Bill To change makes one invoice',
  pre=[SIGN,
       'Have three customers created for this test, "BT-T5 Fleet", "BT-T5 Payer" and "BT-T5 New Payer", all on the COD credit term.',
       'Have a work order for "BT-T5 Fleet" created for this test with one line carrying one part sold at $100.00, and no fees or discounts, Complete and ready to invoice, whose "Bill To" was picked as "BT-T5 Payer" (work order BT-T5).',
       QUICK],
  steps=["Open work order BT-T5's Finance tab.", 'Expand the Customer card.', 'Pick "BT-T5 New Payer" in the "Bill To" field.',
         'Straight away, before the Bill To change finishes saving, double-click "Create Invoice".', 'Open the Invoices tab of "BT-T5 New Payer".',
         'Open the Invoices tab of "BT-T5 Payer".'],
  res=[['The Finance tab shows "Create Invoice".'],
       ['"Bill To" reads "BT-T5 Payer".'],
       ['"Bill To" reads "BT-T5 New Payer".'],
       ['One invoice is created for work order BT-T5.'],
       ['Work order BT-T5\'s invoice is listed once.'],
       ['No invoice for work order BT-T5 is listed.']],
  tail=[NOTCHK, 'AUTOMATION: READY']))

drafts = {}
for d in NEW:
    d['pre_h'], d['steps_h'], d['exp_h'] = ul(d['pre']), ol(d['steps']), exp(d['res'], d['tail'])
    assert len(d['steps']) == len(d['res']), d['key']
    assert len(d['title']) <= 80, (d['key'], len(d['title']))
    drafts[d['key']] = {'fields': {'title': d['title'], 'custom_preconds': d['pre_h'], 'custom_steps': d['steps_h'], 'custom_expected': d['exp_h']}}
os.makedirs(os.path.join(HERE, 'authoring'), exist_ok=True)
json.dump(drafts, open(os.path.join(HERE, 'authoring', 'proposals.json'), 'w'), indent=1, ensure_ascii=False)
json.dump([dict(id=k, **v['fields']) for k, v in drafts.items()], open(os.path.join(HERE, 'drafts-as-cases.json'), 'w'), indent=1, ensure_ascii=False)
print('drafts written:', list(drafts))
if not APPLY: sys.exit('dry run: nothing written')

import tester_readiness_check as R; R.require(HERE)
g = subprocess.run([sys.executable, '/home/user/Manual-test-Cases/build/testing-tools/timing_coverage_check.py', os.path.join(HERE, '..'),
                    '--prd', os.path.join(HERE, '..', 'sources', 'CONFLUENCE-1003585538-v35-read-2026-12-15.md'),
                    '--tech-plan', os.path.join(HERE, '..', 'sources', 'TECH-PLAN-Bill-To-2026-12-09.md'),
                    '--cases', LIVE, '--cases', os.path.join(HERE, 'drafts-as-cases.json')])
if g.returncode: sys.exit('timing coverage check failed: nothing written')

t = TMS(log_path=os.path.join(HERE, 'ops-2026-12-18.jsonl'))
U = lambda s: html.unescape(s or '')
res = {'new': []}
for d in NEW:
    F = dict(title=d['title'], template=1, preconditions=d['pre_h'], steps=d['steps_h'], steps_separated=None, expected=d['exp_h'], priority=2,
             is_deferred=False, type=7, automation_status=1, automation_type=0, test_layer=1, refs=d['refs'])
    code, r = t.create_case(d['section'], case_payload(**F)); r = (r or {}).get('data', r) or {}; nid = r.get('id')
    diff = ['create failed']
    if nid:
        gg = t.case(nid); gg = gg.get('data', gg)
        diff = [f for f in ('title', 'preconditions', 'steps', 'expected', 'refs') if U(gg.get(f)) != U(F[f])]
    t.log('verify', nid, code, 'OK' if not diff else 'MISMATCH ' + ','.join(diff))
    res['new'].append({'key': d['key'], 'code': code, 'id': nid, 'section': d['section'], 'title': d['title'], 'diff': diff}); print(d['key'], code, nid, diff or 'OK')
ids = [x['id'] for x in res['new'] if x['id']]
before = {i['case_id'] for i in t.get_all('/runs/62/items')}
add = [i for i in ids if i not in before]
if add:
    code, _ = t.call('POST', '/runs/62/items', {'selection': {'mode': 'ids', 'case_ids': add}}); t.log('add_run_items', 62, code, json.dumps(add)); res['run_add'] = code
after = {i['case_id'] for i in t.get_all('/runs/62/items')}
res['run62_before'], res['run62_after'], res['all_in_run'], res['run62_lost'] = len(before), len(after), all(i in after for i in ids), sorted(before - after)
json.dump(res, open(os.path.join(HERE, 'apply-result-2026-12-18.json'), 'w'), indent=1); print(json.dumps({k: v for k, v in res.items() if k != 'new'}))
