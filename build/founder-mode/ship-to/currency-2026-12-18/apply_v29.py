"""Ship To, 18 Dec 2026: PRD v29 (Chris Ward's review answers, 17 Dec). QA lead 18 Dec: "Named set: 1 + 12 (Recommended)";
state check "Requirements only (Recommended)". Rewrites C10005742 top to bottom (Rule 134: adds the header-label line from v29 S11-R9)
and creates 12 new cases (N1-N12 in FINDINGS-2026-12-18.md). Labels for the tax settings come from the ShopView code
(TaxDialog.vue and CustomerDialog.vue: "Tax Labor", "Tax Parts", "Tax Shop Supplies"; "Edit Tax" window with "Delete").
The suite carries no quotes block (Rule 117 sixteenth amendment = NO). Dry run by default; APPLY=1 writes."""
import json, os, sys, html, re
sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools')
from tms_client import TMS, case_payload
HERE = os.path.dirname(os.path.abspath(__file__))
APPLY = os.environ.get('APPLY') == '1'
LIVE17 = os.path.join(HERE, '..', 'currency-2026-12-17', 'tms-live-2026-12-17.json')

def e(s): return html.escape(s, quote=False).replace('"', '&#34;').replace("'", '&#039;')
def ul(items): return '<ul>' + ''.join(f'<li>{e(i)}</li>' for i in items) + '</ul>'
def ol(items): return '<ol>' + ''.join(f'<li>{e(i)}</li>' for i in items) + '</ol>'
def exp(results, auto):
    out = ''
    for n, items in enumerate(results, 1): out += f'<p><strong>Step {n}:</strong></p>' + ul(items)
    return out + '<p></p><p>' + e(auto) + '</p>'
AUTO_NA = 'AUTOMATION: Not available on Build to test Yet - Last checked 12/7/2026'
AUTO_NEW = 'AUTOMATION: Not available on Build to test Yet - Not yet checked against a build'

live = {c['id']: c for c in json.load(open(LIVE17))}
def picblock(cid):
    p = live[cid]['preconditions']; k = p.find('<p><strong>Attached pictures')
    return p[k:] if k >= 0 else ''
PIC_TAX, PIC_PRINT, PIC_LOG = picblock(10005704), picblock(10005742), picblock(10005752)

FIN = "Sign in as a user whose role has 'Customers → View', 'Customers → Create & Edit', 'Work orders → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'."
LOC5 = "Work at a location whose own tax rate is 5%; below it is called the location's tax."
LINE_P = 'one line carrying one part sold at $100.00, and no labor, fees or shop supplies'
LINE_PL = 'one line carrying one part sold at $100.00 and $100.00 of labor (for example 1 hour at $100.00 per hour), and no fees or shop supplies'
ALL_ON = 'with Tax Labor, Tax Parts and Tax Shop Supplies all on'
PRINT = "Sign in as a user whose role has 'Customers → View' and 'Work orders → Create & Edit'."
LOGR = "Sign in as a user whose role has 'Customers → View', 'Work orders → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit', 'See Financial Data' and 'View History Logs'."

def pick_steps(wo, st):
    return [f'Open work order {wo}.', 'Expand the Customer card.', f'Pick "{st}" in the "Ship To" field.', 'Open the Finance tab.']

NEW = []
# N1 S9-N2: own tax 0% under another name
NEW.append(dict(section=10000179, refs='SV-13635 (S9-N2 S9-R3)',
 title="A customer whose own tax is 0% stays tax-free whatever the Ship To",
 pre=ul([FIN, LOC5,
   f'Have two taxes created for this test: "ST-S9-22 Zero Rated" at 0% and "ST-S9-22 HST" at 12%, each {ALL_ON}.',
   'Have a customer created for this test, "ST-S9-22 Shop", with Taxes "ST-S9-22 Zero Rated", and a saved Ship To address "ST-S9-22 Yard" (9422 Gordon Drive, Kelowna, British Columbia V1Y 9F2) with Taxes "ST-S9-22 HST".',
   f'Have an Estimate work order for "ST-S9-22 Shop" created for this test with {LINE_P}, whose Ship To reads "This customer" (work order ST-S9-22).']) + PIC_TAX,
 steps=ol(pick_steps('ST-S9-22', 'ST-S9-22 Yard')),
 exp=exp([['Work order ST-S9-22 opens.'], ['The "Ship To" field reads "This customer".'],
   ['The field reads "ST-S9-22 Yard".', 'No "Tax changed" toast shows.'],
   ['No tax is charged: the total is $100.00, not $112.00.']], AUTO_NEW)))
# N2 S9-N2: all three settings off on the customer
NEW.append(dict(section=10000179, refs='SV-13635 (S9-N2 S9-R3)',
 title="A customer with all three tax settings off stays tax-free at any Ship To",
 pre=ul([FIN, LOC5,
   f'Have two taxes created for this test: "ST-S9-23 PST" at 7% and "ST-S9-23 HST" at 12%, each {ALL_ON}.',
   'Have a customer created for this test, "ST-S9-23 Shop", with Taxes "ST-S9-23 PST" and, under it in Edit Customer, Tax Labor, Tax Parts and Tax Shop Supplies all turned off.',
   '"ST-S9-23 Shop" has a saved Ship To address "ST-S9-23 Yard" (9423 Gordon Drive, Kelowna, British Columbia V1Y 9F3) with Taxes "ST-S9-23 HST".',
   f'Have an Estimate work order for "ST-S9-23 Shop" created for this test with {LINE_PL}, whose Ship To reads "This customer" (work order ST-S9-23).']) + PIC_TAX,
 steps=ol(pick_steps('ST-S9-23', 'ST-S9-23 Yard')),
 exp=exp([['Work order ST-S9-23 opens.'], ['The "Ship To" field reads "This customer".'],
   ['The field reads "ST-S9-23 Yard".', 'No "Tax changed" toast shows.'],
   ['No tax is charged: the total is $200.00 (part $100.00 + labor $100.00), not $224.00.']], AUTO_NEW)))
# N3 S9-R8: PRD example
NEW.append(dict(section=10000179, refs='SV-13635 (S9-R8 S9-R3)',
 title="Labor turned off for the customer stays untaxed under the Ship To's tax",
 pre=ul([FIN, LOC5,
   f'Have two taxes created for this test: "ST-S9-24 PST" at 7% and "ST-S9-24 HST" at 12%, each {ALL_ON}.',
   'Have a customer created for this test, "ST-S9-24 Shop", with Taxes "ST-S9-24 PST" and, under it in Edit Customer, Tax Labor turned off and Tax Parts and Tax Shop Supplies on.',
   '"ST-S9-24 Shop" has a saved Ship To address "ST-S9-24 Yard" (9424 Gordon Drive, Kelowna, British Columbia V1Y 9F4) with Taxes "ST-S9-24 HST".',
   f'Have an Estimate work order for "ST-S9-24 Shop" created for this test with {LINE_PL}, whose Ship To reads "This customer" (work order ST-S9-24).']) + PIC_TAX,
 steps=ol(pick_steps('ST-S9-24', 'ST-S9-24 Yard')),
 exp=exp([['Work order ST-S9-24 opens.'], ['The "Ship To" field reads "This customer".'],
   ['The field reads "ST-S9-24 Yard".', 'A toast reads "Tax changed to ST-S9-24 HST (12%)."'],
   ['The tax is "ST-S9-24 HST": $12.00, which is 12% of the $100.00 part only. The $100.00 of labor is not taxed.', 'The total is $212.00 ($100.00 + $100.00 + $12.00), not $224.00.']], AUTO_NEW)))
# N4 S9-R8: off in both -> Ship To decides
NEW.append(dict(section=10000179, refs='SV-13635 (S9-R8)',
 title="A tax setting off on both the customer and their tax follows the Ship To",
 pre=ul([FIN, LOC5,
   'Have a tax created for this test, "ST-S9-25 PST" at 7%, with Tax Labor off and Tax Parts and Tax Shop Supplies on.',
   f'Have a second tax created for this test, "ST-S9-25 HST" at 12%, {ALL_ON}.',
   'Have a customer created for this test, "ST-S9-25 Shop", with Taxes "ST-S9-25 PST" and, under it in Edit Customer, Tax Labor off and Tax Parts and Tax Shop Supplies on (as picking that tax sets them).',
   '"ST-S9-25 Shop" has a saved Ship To address "ST-S9-25 Yard" (9425 Gordon Drive, Kelowna, British Columbia V1Y 9F5) with Taxes "ST-S9-25 HST".',
   f'Have an Estimate work order for "ST-S9-25 Shop" created for this test with {LINE_PL}, whose Ship To reads "This customer" (work order ST-S9-25).']) + PIC_TAX,
 steps=ol(pick_steps('ST-S9-25', 'ST-S9-25 Yard')),
 exp=exp([['Work order ST-S9-25 opens.'], ['The "Ship To" field reads "This customer".'],
   ['The field reads "ST-S9-25 Yard".', 'A toast reads "Tax changed to ST-S9-25 HST (12%)."'],
   ['The tax is "ST-S9-25 HST": $24.00, which is 12% of the part and the labor together ($200.00). Labor is taxed because Tax Labor is off on both the customer and its own tax, so the Ship To\'s tax decides.', 'The total is $224.00.']], AUTO_NEW)))
# N5 S9-R8: Ship To's tax uses its own settings
NEW.append(dict(section=10000179, refs='SV-13635 (S9-R8)',
 title="The Ship To's tax uses its own Tax Parts setting",
 pre=ul([FIN, LOC5,
   f'Have a tax created for this test, "ST-S9-26 PST" at 7%, {ALL_ON}.',
   'Have a second tax created for this test, "ST-S9-26 Labor Only" at 12%, with Tax Parts off and Tax Labor and Tax Shop Supplies on.',
   f'Have a customer created for this test, "ST-S9-26 Shop", with Taxes "ST-S9-26 PST" and, under it in Edit Customer, Tax Labor, Tax Parts and Tax Shop Supplies all on.',
   '"ST-S9-26 Shop" has a saved Ship To address "ST-S9-26 Yard" (9426 Gordon Drive, Kelowna, British Columbia V1Y 9F6) with Taxes "ST-S9-26 Labor Only".',
   f'Have an Estimate work order for "ST-S9-26 Shop" created for this test with {LINE_PL}, whose Ship To reads "This customer" (work order ST-S9-26).']) + PIC_TAX,
 steps=ol(pick_steps('ST-S9-26', 'ST-S9-26 Yard')),
 exp=exp([['Work order ST-S9-26 opens.'], ['The "Ship To" field reads "This customer".'],
   ['The field reads "ST-S9-26 Yard".', 'A toast reads "Tax changed to ST-S9-26 Labor Only (12%)."'],
   ['The tax is "ST-S9-26 Labor Only": $12.00, which is 12% of the $100.00 of labor only. The $100.00 part is not taxed.', 'The total is $212.00.']], AUTO_NEW)))
# N6 S9-E1: invoiced document no longer blocks
NEW.append(dict(section=10000179, refs='SV-13635 (S9-E1)',
 title="Once invoiced, a document's Ship To no longer blocks deleting the tax",
 pre=ul(["Sign in as a user whose role has 'Customers → View', 'Work orders → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit', 'See Financial Data' and 'App Settings' (to reach Settings → Taxes).",
   f'Have a tax created for this test, "ST-S9-27 Used" at 12%, {ALL_ON}.',
   'Have a customer created for this test, "ST-S9-27 Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-S9-27 Yard" (9427 Gordon Drive, Kelowna, British Columbia V1Y 9F7) with Taxes "ST-S9-27 Used".',
   f'Have a work order for "ST-S9-27 Shop" created for this test with {LINE_P}, whose Ship To is "ST-S9-27 Yard", invoiced, so its invoice shows tax "ST-S9-27 Used" $12.00 and total $112.00 (work order ST-S9-27).',
   'No other work order or part sale uses "ST-S9-27 Used".']),
 steps=ol(['Open Settings → Taxes.', 'Click "ST-S9-27 Used".', 'Click "Delete".', 'Open work order ST-S9-27.', 'Open the Finance tab.']),
 exp=exp([['"ST-S9-27 Used" is listed.'], ['The "Edit Tax" window opens and its "Delete" button can be clicked (it is not greyed out).'],
   ['The tax is deleted and is no longer listed.'],
   ['Work order ST-S9-27 opens as Invoiced.'],
   ['The invoice still shows the tax "ST-S9-27 Used": $12.00, and the total is still $112.00.']], AUTO_NEW)))
# N7 S8-R5: reopen with a deleted Ship To tax falls back quietly
NEW.append(dict(section=10000178, refs='SV-13634 (S8-R5), SV-13635 (S9-R3)',
 title="Reopening a paid work order whose Ship To tax was deleted falls back quietly",
 pre=ul(["Sign in as a user whose role has 'Customers → View', 'Work orders → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit', 'See Financial Data', 'View History Logs' and 'App Settings' (to reach Settings → Taxes).",
   LOC5,
   f'Have a tax created for this test, "ST-S8-27 Gone" at 12%, {ALL_ON}.',
   'Have a customer created for this test, "ST-S8-27 Shop", with Taxes on "Default Tax Settings", no default Ship To, and a saved Ship To address "ST-S8-27 Job Site" (927 Harvey Avenue, Kelowna, British Columbia V1Y 7E8) with Taxes "ST-S8-27 Gone".',
   f'Have a work order for "ST-S8-27 Shop" created for this test with {LINE_P}, whose Ship To is "ST-S8-27 Job Site", invoiced and paid in full (work order ST-S8-27).',
   'No other work order or part sale uses "ST-S8-27 Gone".']),
 steps=ol(['Open Settings → Taxes.', 'Delete "ST-S8-27 Gone".', 'Open work order ST-S8-27.',
   'Reopen work order ST-S8-27 onto a new work order with the work order\'s reopen action.',
   'Expand the Customer card.', 'Open the Finance tab.', 'Open the Work Order Log from the work order\'s menu.']),
 exp=exp([['"ST-S8-27 Gone" is listed.'],
   ['The tax is deleted: the only document using it is paid, so it does not block the delete.'],
   ['Work order ST-S8-27 opens as Paid.'],
   ['A new work order opens (work order ST-S8-27-2).', 'No message about the tax shows: no "Tax changed" toast and no other message.'],
   ['The "Ship To" field reads "ST-S8-27 Job Site", copied from the paid work order.'],
   ['The tax is the location\'s tax at 5%, not "ST-S8-27 Gone" at 12%: the tax amount is 5% of the subtotal shown.'],
   ['The log has only the usual entries of a reopened work order: no tax change entry and no other entry about the deleted tax.']], AUTO_NEW)))
# N8 S11-R9 / S5-N6
NEW.append(dict(section=10000181, refs='SV-13637 (S11-R9), SV-13631 (S5-N6)',
 title="Print Work Order has no Ship To row when it is the customer's own address",
 pre=ul([PRINT,
   'Have a customer created for this test, "ST-S11-20 Shop", whose own address is 1120 Ellis Street, Kelowna, British Columbia V1Y 1Z2, Canada, with no Address 2.',
   'Have an Estimate work order for "ST-S11-20 Shop" created for this test whose one-off Ship To is "ST-S11-20 Same" at "1120, ELLIS street", Kelowna, British Columbia "V1Y1Z2" (saved with "Keep This Address") (work order ST-S11-20).']) + PIC_PRINT,
 steps=ol(['Open work order ST-S11-20.', 'Print the work order with Print Work Order.']),
 exp=exp([['Work order ST-S11-20 opens.'],
   ['Customer and Company print; no "Ship To" row prints after Company: capitals, commas and spaces are ignored, so the Ship To matches the customer\'s own address.']], AUTO_NEW)))
# N9 S11-R9: matches only the Bill To -> still prints
NEW.append(dict(section=10000181, refs='SV-13637 (S11-R9)',
 title="Print Work Order still prints a Ship To that matches only the Bill To",
 pre=ul([PRINT,
   'Have a customer created for this test, "ST-S11-21 Shop", whose own address is 1121 Ellis Street, Kelowna, British Columbia V1Y 1Z3, Canada.',
   'Have a second customer created for this test, "ST-S11-21 Payer", whose own address is 2421 Highway 97 North, Kelowna, British Columbia V1X 4J3, Canada.',
   '"ST-S11-21 Shop" has a saved Ship To address "ST-S11-21 Payer Site" at 2421 Highway 97 North, Kelowna, British Columbia V1X 4J3 (the same address as "ST-S11-21 Payer").',
   'Have an Estimate work order for "ST-S11-21 Shop" created for this test with "ST-S11-21 Payer" picked in its Customer card "Bill To" field and "ST-S11-21 Payer Site" picked in its "Ship To" field (work order ST-S11-21).']) + PIC_PRINT,
 steps=ol(['Open work order ST-S11-21.', 'Print the work order with Print Work Order.']),
 exp=exp([['Work order ST-S11-21 opens.'],
   ['A "Ship To" row prints right after Company: "ST-S11-21 Payer Site · 2421 Highway 97 North · Kelowna, British Columbia V1X 4J3".',
    'No Bill To prints on this printout.']], AUTO_NEW)))
# N10 S11-R9: header labels without a Ship To
NEW.append(dict(section=10000181, refs='SV-13637 (S11-R9 S11-N1)',
 title="Print Work Order header labels stay on one line without a Ship To",
 pre=ul([PRINT,
   'Have a customer created for this test, "ST-S11-22 Okanagan Valley Heavy Equipment Rentals and Logistics Incorporated", whose own address is 11220 Okanagan Valley Industrial Park Boulevard Northeast, Kelowna, British Columbia V1Y 6Z2, Canada.',
   'Have an Estimate work order for that customer created for this test whose Ship To reads "This customer" (work order ST-S11-22).']) + PIC_PRINT,
 steps=ol(['Open work order ST-S11-22.', 'Print the work order with Print Work Order.']),
 exp=exp([['Work order ST-S11-22 opens.'],
   ['No "Ship To" row prints.',
    'Every label in the printout\'s header (such as "Customer:" and "Company:") stays on one line.',
    'The long customer name and the long address wrap beside their label, under themselves, with nothing cut off.']], AUTO_NEW)))
# N11 S12-R3: one tax entry including the new customer's own tax
NEW.append(dict(section=10000182, refs='SV-13638 (S12-R3), SV-13634 (S8-R4)',
 title="Change Customer to a customer with own tax writes one tax change entry",
 pre=ul([LOGR, LOC5,
   f'Have two taxes created for this test: "ST-S12-11 HST" at 12% and "ST-S12-11 PST" at 7%, each {ALL_ON}.',
   'Have a customer created for this test, "ST-S12-11 Old", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-S12-11 Old Yard" (1211 Harvey Avenue, Kelowna, British Columbia V1Y 7F1) with Taxes "ST-S12-11 HST".',
   'Have a second customer created for this test, "ST-S12-11 New", with Taxes "ST-S12-11 PST" and no saved Ship To addresses.',
   f'Have an Estimate work order for "ST-S12-11 Old" created for this test with {LINE_P}, whose Ship To is "ST-S12-11 Old Yard" (tax $12.00) (work order ST-S12-11).']) + PIC_LOG,
 steps=ol(['Open work order ST-S12-11.', 'Click "Change Customer" (the two arrows at the top right of the Customer card).',
   'Pick "ST-S12-11 New".', 'Click "Update Customer".', 'Open the Finance tab.', 'Open the Work Order Log from the work order\'s menu.']),
 exp=exp([['Work order ST-S12-11 opens.'], ['The Change Customer window opens.'], ['"ST-S12-11 New" is picked.'],
   ['The customer reads "ST-S12-11 New" and the "Ship To" field reads "This customer".'],
   ['The tax is "ST-S12-11 PST": $7.00 on $100.00, total $107.00.'],
   ['A "Ship To changed" entry reads "ST-S12-11 Old Yard · 1211 Harvey Avenue · Kelowna, British Columbia V1Y 7F1 → This customer".',
    'Exactly one tax change entry is there, from "ST-S12-11 HST" (12%) to "ST-S12-11 PST" (7%). There is no second entry through the location\'s tax.',
    'The usual customer change entry is there as well.']], AUTO_NEW)))
# N12 S12-R3: Ship To unchanged -> no tax change entry
NEW.append(dict(section=10000182, refs='SV-13638 (S12-R3)',
 title="Change Customer that leaves the Ship To unchanged writes no tax entry",
 pre=ul([LOGR,
   f'Have two taxes created for this test: "ST-S12-12 PST" at 7% and "ST-S12-12 HST" at 12%, each {ALL_ON}.',
   'Have a customer created for this test, "ST-S12-12 Old", with Taxes "ST-S12-12 PST" and no saved Ship To addresses.',
   'Have a second customer created for this test, "ST-S12-12 New", with Taxes "ST-S12-12 HST" and no saved Ship To addresses.',
   f'Have an Estimate work order for "ST-S12-12 Old" created for this test with {LINE_P}, whose Ship To reads "This customer" (work order ST-S12-12).']) + PIC_LOG,
 steps=ol(['Open work order ST-S12-12.', 'Click "Change Customer" (the two arrows at the top right of the Customer card).',
   'Pick "ST-S12-12 New".', 'Click "Update Customer".', 'Open the Work Order Log from the work order\'s menu.']),
 exp=exp([['Work order ST-S12-12 opens.'], ['The Change Customer window opens.'], ['"ST-S12-12 New" is picked.'],
   ['The customer reads "ST-S12-12 New" and the "Ship To" field still reads "This customer".'],
   ['The usual customer change entry is there.', 'There is no "Ship To changed" entry and no tax change entry.']], AUTO_NEW)))

# C10005742 rewritten top to bottom (v29 S11-R9 adds: every header label stays on one line)
REW = {10005742: dict(
 title="Print Work Order shows a Ship To row after Company",
 pre=ul([PRINT,
   'Have a customer created for this test, "ST-S11-16 Shop", whose own address is 1100 Ellis Street, Kelowna, British Columbia V1Y 1Z1, Canada.',
   '"ST-S11-16 Shop" has a saved Ship To address "ST-S11-16 Okanagan Lakeshore Heavy Equipment Marshalling Yard" at 11160 Okanagan Valley Industrial Park Boulevard Northeast, Kelowna, British Columbia V1Y 6Z1.',
   'Have an Estimate work order for "ST-S11-16 Shop" created for this test whose Ship To is that address (work order ST-S11-16).']) + PIC_PRINT,
 steps=ol(['Open work order ST-S11-16.', 'Print the work order with Print Work Order.']),
 exp=exp([['Work order ST-S11-16 opens.'],
   ['A "Ship To" row prints right after Company.',
    'It shows the address as one line that wraps beside the "Ship To" label, with the whole name, street and city line readable and nothing cut off.',
    'Every label in the printout\'s header, "Ship To:" included, stays on one line.']], AUTO_NA))}

for d in NEW + list(REW.values()): assert len(d['title']) <= 80, (d['title'], len(d['title']))
t = TMS(log_path=os.path.join(HERE, 'ops-2026-12-18.jsonl'))
stop = []
for cid in REW:
    g = t.case(cid); g = g.get('data', g)
    if (g['version_no'], g['updated_by'], g['updated_at']) != (live[cid]['version_no'], live[cid]['updated_by'], live[cid]['updated_at']) or g['automation_status'] == 3 or g['created_by'] != 4:
        stop.append(cid)
if stop: sys.exit(f'STOP: changed since the 17 Dec read, automated or not ours: {stop}')
drafts = {str(c): {'fields': {'title': b['title'], 'custom_preconds': b['pre'], 'custom_steps': b['steps'], 'custom_expected': b['exp']}} for c, b in REW.items()}
for i, d in enumerate(NEW, 1):
    drafts[f'NEW-N{i}'] = {'fields': {'title': d['title'], 'custom_preconds': d['pre'], 'custom_steps': d['steps'], 'custom_expected': d['exp']}}
os.makedirs(os.path.join(HERE, 'authoring'), exist_ok=True)
json.dump(drafts, open(os.path.join(HERE, 'authoring', 'proposals.json'), 'w'), indent=1, ensure_ascii=False)
print('drafts written:', list(drafts))
if not APPLY: sys.exit('dry run: nothing written')
import tester_readiness_check as R; R.require(HERE)
U = lambda s: html.unescape(s or '')
res = {'cases': {}, 'new': []}
for cid, b in REW.items():
    c = live[cid]
    pay = case_payload(**{k: c[k] for k in ('template','steps_separated','priority','is_deferred','type','automation_status','automation_type','test_layer','refs')},
                       title=b['title'], preconditions=b['pre'], steps=b['steps'], expected=b['exp'])
    code, _ = t.update_case(cid, pay); g = t.case(cid); g = g.get('data', g)
    diff = [f for f, want in (('title', b['title']), ('preconditions', b['pre']), ('steps', b['steps']), ('expected', b['exp'])) if U(g.get(f)) != U(want)]
    t.log('verify', cid, code, 'OK' if not diff else 'MISMATCH ' + ','.join(diff)); res['cases'][cid] = {'code': code, 'diff': diff, 'version': g['version_no']}
    print(cid, code, diff or 'OK', 'v', g['version_no'])
tpl = live[10005704]
for i, d in enumerate(NEW, 1):
    pay = case_payload(**{k: tpl[k] for k in ('template','steps_separated','priority','is_deferred','type','automation_status','automation_type','test_layer')},
                       title=d['title'], preconditions=d['pre'], steps=d['steps'], expected=d['exp'], refs=d['refs'])
    code, r = t.create_case(d['section'], pay); r = (r or {}).get('data', r) or {}; nid = r.get('id')
    diff = None
    if nid:
        g = t.case(nid); g = g.get('data', g)
        diff = [f for f, want in (('title', d['title']), ('preconditions', d['pre']), ('steps', d['steps']), ('expected', d['exp']), ('refs', d['refs'])) if U(g.get(f)) != U(want)]
        t.log('verify', nid, code, 'OK' if not diff else 'MISMATCH ' + ','.join(diff))
    res['new'].append({'n': f'N{i}', 'code': code, 'id': nid, 'section': d['section'], 'title': d['title'], 'diff': diff}); print(f'N{i}', code, nid, diff or 'OK')
json.dump(res, open(os.path.join(HERE, 'apply-result-2026-12-18.json'), 'w'), indent=1)
