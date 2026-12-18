"""Ship To, 18 Dec 2026 (SV-14445 follow-up, Rule 147 checks 6 and 7; QA lead: "Named set, both suites (Recommended)",
state check "Requirements only", no live-build check). Seven new cases ST-T1..ST-T7; ST-T1..ST-T4 are held on Ship To
question page questions 30-32. Dry run writes authoring/proposals.json; APPLY=1 runs the readiness and timing gates, creates the
cases, reads each back, adds them to run 70 (union only) and repoints nothing else. Rule 142 photos are taken outside this script."""
import json, os, sys, html
sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools')
from tms_client import TMS, case_payload
HERE = os.path.dirname(os.path.abspath(__file__))
LIVE17 = os.path.join(HERE, '..', 'currency-2026-12-17', 'tms-live-2026-12-17.json')
APPLY = os.environ.get('APPLY') == '1'


def e(s): return html.escape(s, quote=False).replace('"', '&#34;').replace("'", '&#039;')
def ul(items): return '<ul>' + ''.join(f'<li>{e(i)}</li>' for i in items) + '</ul>'
def ol(items): return '<ol>' + ''.join(f'<li>{e(i)}</li>' for i in items) + '</ol>'


def exp(results, auto, hold=None):
    out = ''.join(f'<p><strong>Step {n}:</strong></p>' + ul(items) for n, items in enumerate(results, 1))
    out += '<p></p>'
    if hold: out += '<p>' + e(hold) + '</p>'
    return out + '<p>' + e(auto) + '</p>'


AUTO_NEW = 'AUTOMATION: Not available on Build to test Yet - Not yet checked against a build'
SIGN = ("Sign in as a user whose role has 'Customers → View', 'Work orders → Create & Edit', 'Invoicing & payments → View', "
        "'Invoicing & payments → Create & Edit' and 'See Financial Data'.")
LOC = "Work at a location whose own tax rate is 5%; below it is called the location's tax."
QUICK = 'This test needs quick hands: do the steps marked "straight away" one after the other without pausing, within about a second.'
NEW = []

# ST-T1 (held, question 30)
NEW.append(dict(key='ST-T1', section=10000175, refs='SV-13631 (S5-R3), SV-13635 (S9-R4), SV-13637 (S11)',
  title='Create Invoice right after a Ship To change invoices the new Ship To and tax',
  pre=[SIGN, LOC,
       'Have a tax created for this test, "ST-T1 HST" at 12%, with Tax Labor, Tax Parts and Tax Shop Supplies all on.',
       'Have a customer created for this test, "ST-T1 Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-T1 Yard" (1801 Water Street, Kelowna, British Columbia V1Y 9P1) with Taxes "ST-T1 HST".',
       'Have a work order for "ST-T1 Shop" created for this test with one line carrying one part sold at $100.00, and no labor, fees, discounts or shop supplies, Complete and ready to invoice, whose Ship To reads "This customer" (work order ST-T1).',
       QUICK],
  steps=["Open work order ST-T1's Finance tab.", 'Expand the Customer card.', 'Pick "ST-T1 Yard" in the "Ship To" field.',
         'Straight away, before the Ship To change finishes saving, click "Create Invoice".', "Open the invoice's PDF.",
         'Reload the page.', 'Expand the Customer card.'],
  res=[['The Finance tab shows "Create Invoice", the location\'s tax of $5.00 and a total of $105.00.'],
       ['The "Ship To" field reads "This customer".'],
       ['The field reads "ST-T1 Yard".'],
       ['The invoice is created with "ST-T1 Yard" and its tax "ST-T1 HST": tax $12.00, total $112.00.',
        'If the invoice cannot be created that way, a message says why. The page never stays as it was with no invoice and no message.'],
       ['The Ship To box prints "ST-T1 Yard" and "1801 Water Street".', 'The tax line is "ST-T1 HST" $12.00 and the total is $112.00.'],
       ['Work order ST-T1 opens as Invoiced.'],
       ['The "Ship To" field reads "ST-T1 Yard" and is read-only.']],
  hold='Waiting on the PO (Ship To question 30): which Ship To and tax the invoice takes when Create Invoice is clicked before the Ship To change finishes saving. The results above follow the suggested answer (a).',
  auto='AUTOMATION: HOLD - waiting on the PO (question 30)'))

# ST-T2 (held, question 30)
NEW.append(dict(key='ST-T2', section=10000175, refs='SV-13631 (S5-R3), SV-13635 (S9-R4), SV-13637 (S11)',
  title='Changing the Ship To as the discount warning opens still creates the invoice',
  pre=[SIGN, LOC,
       'Have a tax created for this test, "ST-T2 HST" at 12%, with Tax Labor, Tax Parts and Tax Shop Supplies all on.',
       'Have a customer created for this test, "ST-T2 Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-T2 Yard" (1802 Water Street, Kelowna, British Columbia V1Y 9P2) with Taxes "ST-T2 HST".',
       'Have a work order for "ST-T2 Shop" created for this test with one line carrying one part sold at $100.00, Complete and ready to invoice, whose Ship To reads "This customer" (work order ST-T2).',
       'Work order ST-T2 has a work order discount of $150.00, larger than its $100.00 subtotal: from the work order\'s menu, "Add Work Order Fee / Discount", Type "Discount", Calculation type "Flat Amount", Amount 150.00, then "Add Discount".',
       QUICK],
  steps=["Open work order ST-T2's Finance tab.", 'Expand the Customer card.', 'Click "Create Invoice".',
         'Straight away, while the "Discount exceeds subtotal" window is still opening, pick "ST-T2 Yard" in the "Ship To" field.',
         'Straight away, before the Ship To change finishes saving, click "Continue" in the "Discount exceeds subtotal" window.',
         "Open the invoice's PDF."],
  res=[['The Finance tab shows "Create Invoice".'],
       ['The "Ship To" field reads "This customer".'],
       ['The "Discount exceeds subtotal" window starts to open.'],
       ['The "Ship To" field reads "ST-T2 Yard".'],
       ['The window closes and the invoice is created with "ST-T2 Yard" and its tax "ST-T2 HST".',
        'If the invoice cannot be created that way, a message says why. The window never closes with no invoice and no message.'],
       ['The Ship To box prints "ST-T2 Yard" and "1802 Water Street".', 'The tax line names "ST-T2 HST".']],
  hold='Waiting on the PO (Ship To question 30): which Ship To and tax the invoice takes when the discount warning is confirmed before the Ship To change finishes saving. The results above follow the suggested answer (a).',
  auto='AUTOMATION: HOLD - waiting on the PO (question 30)'))

# ST-T3 (held, question 31)
NEW.append(dict(key='ST-T3', section=10000175, refs='SV-13631 (S5-R3), SV-13635 (S9-R4)',
  title='Picking two Ship To addresses quickly keeps the last one and its tax',
  pre=[SIGN, LOC,
       'Have two taxes created for this test: "ST-T3 PST" at 7% and "ST-T3 HST" at 12%, each with Tax Labor, Tax Parts and Tax Shop Supplies all on.',
       'Have a customer created for this test, "ST-T3 Shop", with Taxes on "Default Tax Settings" and two saved Ship To addresses: "ST-T3 Yard" (1803 Water Street, Kelowna, British Columbia V1Y 9P3) with Taxes "ST-T3 PST", and "ST-T3 Depot" (2803 Water Street, Kelowna, British Columbia V1Y 9P4) with Taxes "ST-T3 HST".',
       'Have an Estimate work order for "ST-T3 Shop" created for this test with one line carrying one part sold at $100.00, and no labor, fees, discounts or shop supplies, whose Ship To reads "This customer" (work order ST-T3).',
       QUICK],
  steps=['Open work order ST-T3.', 'Expand the Customer card.', 'Pick "ST-T3 Yard" in the "Ship To" field.',
         'Straight away, before that change finishes saving, pick "ST-T3 Depot" in the "Ship To" field.',
         'Open the Finance tab.', 'Reload the page.', 'Expand the Customer card.'],
  res=[['Work order ST-T3 opens.'],
       ['The "Ship To" field reads "This customer".'],
       ['The field reads "ST-T3 Yard".'],
       ['The field reads "ST-T3 Depot".', 'The last toast to show reads "Tax changed to ST-T3 HST (12%)."'],
       ['The tax is "ST-T3 HST": $12.00 on $100.00, total $112.00.'],
       ['Work order ST-T3 opens again.'],
       ['The "Ship To" field still reads "ST-T3 Depot": the last pick is the one saved.']],
  hold='Waiting on the PO (Ship To question 31): which pick is kept when two Ship To addresses are picked before the first finishes saving. The results above follow the suggested answer (a).',
  auto='AUTOMATION: HOLD - waiting on the PO (question 31)'))

# ST-T4 (held, question 32)
NEW.append(dict(key='ST-T4', section=10000181, refs='SV-13637 (S11-R9), SV-13631 (S5-R3)',
  title='Print Work Order right after a Ship To change prints the new Ship To',
  pre=[SIGN,
       'Have a customer created for this test, "ST-T4 Shop", whose own address is 104 Bernard Avenue, Kelowna, British Columbia V1Y 6N1, with a saved Ship To address "ST-T4 Yard" at 1804 Water Street, Kelowna, British Columbia V1Y 9P5.',
       'Have an Estimate work order for "ST-T4 Shop" created for this test whose Ship To reads "This customer" (work order ST-T4).',
       QUICK],
  steps=['Open work order ST-T4.', 'Expand the Customer card.', 'Pick "ST-T4 Yard" in the "Ship To" field.',
         'Straight away, before the Ship To change finishes saving, print the work order with Print Work Order.'],
  res=[['Work order ST-T4 opens.'],
       ['The "Ship To" field reads "This customer".'],
       ['The field reads "ST-T4 Yard".'],
       ['The printout shows a "Ship To" row after Company with the address of "ST-T4 Yard" on one line: 1804 Water Street, Kelowna, British Columbia V1Y 9P5.']],
  hold='Waiting on the PO (Ship To question 32): what Print Work Order prints when it is clicked before the Ship To change finishes saving. The results above follow the suggested answer (a).',
  auto='AUTOMATION: HOLD - waiting on the PO (question 32)'))

# ST-T5
NEW.append(dict(key='ST-T5', section=10000178, refs='SV-13634 (S8-R4), SV-13638 (S12-R1 S12-R3), SV-13635 (S9-N5)',
  title='Change Customer right after a Ship To change resets the Ship To',
  pre=[SIGN.replace(" and 'See Financial Data'", ", 'See Financial Data' and 'View History Logs'"), LOC,
       'Have two taxes created for this test: "ST-T5 HST" at 12% and "ST-T5 PST" at 7%, each with Tax Labor, Tax Parts and Tax Shop Supplies all on.',
       'Have a customer created for this test, "ST-T5 Old", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-T5 Old Yard" (1805 Water Street, Kelowna, British Columbia V1Y 9P6) with Taxes "ST-T5 HST".',
       'Have a second customer created for this test, "ST-T5 New", with Taxes "ST-T5 PST", no default Ship To and no saved Ship To addresses.',
       'Have an Estimate work order for "ST-T5 Old" created for this test with one line carrying one part sold at $100.00, and no labor, fees, discounts or shop supplies, whose Ship To reads "This customer" (work order ST-T5).',
       QUICK],
  steps=['Open work order ST-T5.', 'Expand the Customer card.', 'Pick "ST-T5 Old Yard" in the "Ship To" field.',
         'Straight away, before the Ship To change finishes saving, click "Change Customer" (the two arrows at the top right of the Customer card).',
         'Pick "ST-T5 New".', 'Click "Update Customer".', 'Open the Finance tab.', "Open the Work Order Log from the work order's menu."],
  res=[['Work order ST-T5 opens.'],
       ['The "Ship To" field reads "This customer".'],
       ['The field reads "ST-T5 Old Yard".'],
       ['The Change Customer window opens.'],
       ['"ST-T5 New" is picked.'],
       ['The customer reads "ST-T5 New" and the "Ship To" field reads "This customer": the Ship To reset to the new customer, who has no default.'],
       ['The tax is "ST-T5 PST": $7.00 on $100.00, total $107.00. It is not "ST-T5 HST".'],
       ['A "Ship To changed" entry reads "This customer → ST-T5 Old Yard · 1805 Water Street · Kelowna, British Columbia V1Y 9P6".',
        'A later "Ship To changed" entry reads "ST-T5 Old Yard · 1805 Water Street · Kelowna, British Columbia V1Y 9P6 → This customer", with the customer change entry.']],
  auto=AUTO_NEW))

# ST-T6
NEW.append(dict(key='ST-T6', section=10000175, refs='SV-13631 (S5-R3), SV-13638 (S12-R1 S12-R2), SV-13635 (S9-R4 S9-N4)',
  title='Double-clicking a Ship To address makes one change and one log entry',
  pre=[SIGN.replace(" and 'See Financial Data'", ", 'See Financial Data' and 'View History Logs'"), LOC,
       'Have a tax created for this test, "ST-T6 HST" at 12%, with Tax Labor, Tax Parts and Tax Shop Supplies all on.',
       'Have a customer created for this test, "ST-T6 Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-T6 Yard" (1806 Water Street, Kelowna, British Columbia V1Y 9P7) with Taxes "ST-T6 HST".',
       'Have an Estimate work order for "ST-T6 Shop" created for this test with one line carrying one part sold at $100.00, and no labor, fees, discounts or shop supplies, whose Ship To reads "This customer" (work order ST-T6).'],
  steps=['Open work order ST-T6.', 'Expand the Customer card.', 'Click the "Ship To" field.',
         'Double-click "ST-T6 Yard" in the list.', 'Open the Finance tab.', "Open the Work Order Log from the work order's menu."],
  res=[['Work order ST-T6 opens.'],
       ['The "Ship To" field reads "This customer".'],
       ['The list opens with "ST-T6 Yard" in it.'],
       ['The field reads "ST-T6 Yard".', 'One toast shows, reading "Tax changed to ST-T6 HST (12%)."; no second toast follows.'],
       ['The tax is "ST-T6 HST": $12.00 on $100.00, total $112.00.'],
       ['Exactly one "Ship To changed" entry is there: "This customer → ST-T6 Yard · 1806 Water Street · Kelowna, British Columbia V1Y 9P7".',
        'Exactly one tax change entry is there, from the location\'s tax to "ST-T6 HST".']],
  auto=AUTO_NEW))

# ST-T7
NEW.append(dict(key='ST-T7', section=10000175, refs='SV-13631 (S5-E2, Error Handling), M1',
  title='A refused Ship To change keeps the old Ship To and tax without a reload',
  pre=[SIGN, LOC,
       'Have a tax created for this test, "ST-T7 HST" at 12%, with Tax Labor, Tax Parts and Tax Shop Supplies all on.',
       'Have a customer created for this test, "ST-T7 Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-T7 Yard" (1807 Water Street, Kelowna, British Columbia V1Y 9P8) with Taxes "ST-T7 HST".',
       'Have a work order for "ST-T7 Shop" created for this test with one line carrying one part sold at $100.00, and no labor, fees, discounts or shop supplies, Complete and ready to invoice, whose Ship To reads "This customer" (work order ST-T7).'],
  steps=["Open work order ST-T7's Finance tab.", 'Expand the Customer card.', "In a second browser tab, open work order ST-T7's Finance tab.",
         'Click "Create Invoice".', 'Back in the first tab, without reloading, pick "ST-T7 Yard" in the "Ship To" field.',
         'Look at the Finance tab in the first tab, still without reloading.'],
  res=[['The Finance tab shows the location\'s tax of $5.00 and a total of $105.00.'],
       ['The "Ship To" field reads "This customer".'],
       ['The second tab shows "Create Invoice".'],
       ['The invoice is created.'],
       ['A red error toast reads "This document is invoiced, so its Ship To can no longer change."',
        'The field goes back to "This customer" straight away, without a reload.', 'No "Tax changed" toast shows.'],
       ['The tax is still the location\'s tax of $5.00 and the total is still $105.00; nothing moved to "ST-T7 HST".']],
  auto=AUTO_NEW))

drafts = {}
for d in NEW:
    d['pre_h'], d['steps_h'], d['exp_h'] = ul(d['pre']), ol(d['steps']), exp(d['res'], d['auto'], d.get('hold'))
    assert len(d['steps']) == len(d['res']), d['key']
    assert len(d['title']) <= 80, (d['key'], len(d['title']))
    drafts[d['key']] = {'fields': {'title': d['title'], 'custom_preconds': d['pre_h'], 'custom_steps': d['steps_h'], 'custom_expected': d['exp_h']}}
os.makedirs(os.path.join(HERE, 'authoring'), exist_ok=True)
json.dump(drafts, open(os.path.join(HERE, 'authoring', 'proposals.json'), 'w'), indent=1, ensure_ascii=False)
print('drafts written:', list(drafts))
json.dump([dict(id=k, **v['fields']) for k, v in drafts.items()], open(os.path.join(HERE, 'drafts-as-cases.json'), 'w'), indent=1, ensure_ascii=False)
if not APPLY: sys.exit('dry run: nothing written')

import tester_readiness_check as R; R.require(HERE)
import subprocess
g = subprocess.run([sys.executable, '/home/user/Manual-test-Cases/build/testing-tools/timing_coverage_check.py', os.path.join(HERE, '..'),
                    '--prd', os.path.join(HERE, '..', 'sources', 'CONFLUENCE-1044676610-v29-read-2026-12-18.md'),
                    '--tech-plan', os.path.join(HERE, '..', 'sources', 'TECH-PLAN-Ship-To-2026-12-09.md'),
                    '--cases', LIVE17, '--cases', os.path.join(HERE, 'drafts-as-cases.json')])
if g.returncode: sys.exit('timing coverage check failed: nothing written')

t = TMS(log_path=os.path.join(HERE, 'ops-2026-12-18.jsonl'))
live = {c['id']: c for c in json.load(open(LIVE17))}
tpl = live[10005704]
U = lambda s: html.unescape(s or '')
res = {'new': []}
for d in NEW:
    pay = case_payload(**{k: tpl[k] for k in ('template', 'steps_separated', 'priority', 'is_deferred', 'type', 'automation_status', 'automation_type', 'test_layer')},
                       title=d['title'], preconditions=d['pre_h'], steps=d['steps_h'], expected=d['exp_h'], refs=d['refs'])
    code, r = t.create_case(d['section'], pay); r = (r or {}).get('data', r) or {}; nid = r.get('id')
    diff = ['create failed']
    if nid:
        gg = t.case(nid); gg = gg.get('data', gg)
        diff = [f for f, want in (('title', d['title']), ('preconditions', d['pre_h']), ('steps', d['steps_h']), ('expected', d['exp_h']), ('refs', d['refs'])) if U(gg.get(f)) != U(want)]
    t.log('verify', nid, code, 'OK' if not diff else 'MISMATCH ' + ','.join(diff))
    res['new'].append({'key': d['key'], 'code': code, 'id': nid, 'section': d['section'], 'title': d['title'], 'diff': diff}); print(d['key'], code, nid, diff or 'OK')
ids = [x['id'] for x in res['new'] if x['id']]
before = {i['case_id'] for i in t.get_all('/runs/70/items')}
add = [i for i in ids if i not in before]
if add:
    code, _ = t.call('POST', '/runs/70/items', {'selection': {'mode': 'ids', 'case_ids': add}}); t.log('add_run_items', 70, code, json.dumps(add)); res['run_add'] = code
after = {i['case_id'] for i in t.get_all('/runs/70/items')}
res['run70_before'], res['run70_after'], res['all_in_run'] = len(before), len(after), all(i in after for i in ids)
res['run70_lost'] = sorted(before - after)
json.dump(res, open(os.path.join(HERE, 'apply-result-2026-12-18.json'), 'w'), indent=1); print(json.dumps({k: v for k, v in res.items() if k != 'new'}))
