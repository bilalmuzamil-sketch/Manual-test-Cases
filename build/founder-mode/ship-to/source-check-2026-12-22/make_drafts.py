#!/usr/bin/env python3
"""Ship To, 22 Dec 2026 source check: drafts of every CHANGE and NEW case (read only; no TMS write).
Writes authoring/proposals.json (readiness check input), DRAFTS-2026-12-22.json and drafts-as-cases.json."""
import json, os, re, html
HERE = os.path.dirname(os.path.abspath(__file__))
live = {c['id']: c for c in json.load(open(os.path.join(HERE, 'tms-live-2026-12-22.json')))}
E = lambda s: html.escape(s, quote=True).replace('&#x27;', '&#039;').replace('&quot;', '&#34;')
def ul(items): return '<ul>' + ''.join(f'<li>{E(x)}</li>' for x in items) + '</ul>'
def ol(items): return '<ol>' + ''.join(f'<li>{E(x)}</li>' for x in items) + '</ol>'
def exp(res, auto):
    return ''.join(f'<p><strong>Step {i}:</strong></p>' + ul(r) for i, r in enumerate(res, 1)) + f'<p></p><p>{E(auto)}</p>'
def pics(cid):
    p = live[cid]['preconditions']; i = p.find('</ul>')
    return p[i + 5:] if i >= 0 else ''
AUTO = 'AUTOMATION: Not available on Build to test Yet - Not yet checked against a build'
AUTO_STG = 'AUTOMATION: HOLD - runs on staging against records and pictures made there before Ship To reached staging'
SIGN_TAX = ("Sign in as a user whose role has 'Customers → View', 'Customers → Create & Edit', 'Work orders → Create & Edit', "
            "'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.")
LOC5 = "Work at a location whose own tax rate is 5%; below it is called the location's tax."
SAME = ("Use the same user and the same location as the attached \"before\" pictures, with the app's time-zone setting and your "
        "computer's time zone the same as when they were taken (the picture names them). Open the attached picture beside the screen in "
        "the same sitting and take a screenshot of the screen you compare with it, so both sides are screenshotted.")
STG_AFTER = "Use staging, after the Ship To feature has reached it (the customer's Edit Customer window shows a \"Ship To\" field)."
D = {}

def rw(cid, title, pre, steps, res, auto=AUTO, keep_pics=True, why='', drives='', section=None, extra_pics=''):
    assert len(title) <= 80 and ';' not in title, (cid, len(title))
    assert len(steps) == len(res), cid
    D[str(cid)] = dict(kind='CHANGE', id=cid, link=f'https://tms.shopview.com/cases/{cid}', old_title=live[cid]['title'],
                       title=title, refs=live[cid]['refs'], section_now=live[cid]['_path'], move_to=section,
                       preconditions=ul(pre) + (pics(cid) if keep_pics else '') + extra_pics, steps=ol(steps), expected=exp(res, auto),
                       why=why, driving_line=drives)

def new(key, title, refs, section, pre, steps, res, auto=AUTO, why='', drives=''):
    assert len(title) <= 80 and ';' not in title, (key, len(title))
    assert len(steps) == len(res), key
    D[key] = dict(kind='NEW', id=None, title=title, refs=refs, section=section, preconditions=ul(pre), steps=ol(steps),
                  expected=exp(res, auto), why=why, driving_line=drives,
                  pictures='attach st-p05-tax-on-1-new.png and st-p05-tax-on-2-new.png from the design, as on 10006534')

S9N2 = ('PRD v33 S9-N2 (21 Dec 2026, Chris Ward): "A customer whose own tax charges nothing keeps their own tax whatever the Ship To, '
        'so they are taxed exactly as they are without a Ship To. ... A fee or discount is taxed or not as set on that fee or discount, '
        'as today: a taxable fee on a customer with Tax Labor, Tax Parts and Tax Shop Supplies all off is still taxed at the customer’s '
        'own tax (customer tax 5%, Ship To tax 0%, $100 taxable fee: tax $5.00)."')

# ---- S9-N2 v33: "stays tax-free" -> "keeps their own tax" -------------------------------------------------------------
rw(10006533, "A customer whose own tax is 0% keeps that tax whatever the Ship To",
   [SIGN_TAX, LOC5,
    'Have two taxes created for this test: "ST-S9-22 Zero Rated" at 0% and "ST-S9-22 HST" at 12%, each with Tax Labor, Tax Parts and Tax Shop Supplies all on.',
    'Have a customer created for this test, "ST-S9-22 Shop", with Taxes "ST-S9-22 Zero Rated", and a saved Ship To address "ST-S9-22 Yard" (9422 Gordon Drive, Kelowna, British Columbia V1Y 9F2) with Taxes "ST-S9-22 HST".',
    'Have an Estimate work order for "ST-S9-22 Shop" created for this test with one line carrying one part sold at $100.00, and no labor, fees or shop supplies, whose Ship To reads "This customer" (work order ST-S9-22).'],
   ['Open work order ST-S9-22.', 'Open the Finance tab.', 'Expand the Customer card.', 'Pick "ST-S9-22 Yard" in the "Ship To" field.', 'Open the Finance tab.'],
   [['Work order ST-S9-22 opens.'],
    ['No tax is charged: the total is $100.00.', 'Where the Finance tab names a tax, it is "ST-S9-22 Zero Rated".'],
    ['The "Ship To" field reads "This customer".'],
    ['The field reads "ST-S9-22 Yard".', 'No "Tax changed" toast shows.'],
    ['Still no tax is charged: the total is $100.00, not $112.00.', 'Where the Finance tab names a tax, it is still "ST-S9-22 Zero Rated", never "ST-S9-22 HST".']],
   why='v33 replaced "stays tax-free" with "keeps their own tax ... taxed exactly as they are without a Ship To". The title used the old words, '
       'and the case did not check that the customer\'s own tax is the one kept or that the figures match those without a Ship To. Whole case rewritten (Rule 134): title, steps (Finance tab before the pick added), results.',
   drives=S9N2)

rw(10006534, "A customer with all three tax settings off keeps their own tax at any Ship To",
   [SIGN_TAX, LOC5,
    'Have two taxes created for this test: "ST-S9-23 PST" at 7% and "ST-S9-23 HST" at 12%, each with Tax Labor, Tax Parts and Tax Shop Supplies all on.',
    'Have a customer created for this test, "ST-S9-23 Shop", with Taxes "ST-S9-23 PST" and, under it in Edit Customer, Tax Labor, Tax Parts and Tax Shop Supplies all turned off.',
    '"ST-S9-23 Shop" has a saved Ship To address "ST-S9-23 Yard" (9423 Gordon Drive, Kelowna, British Columbia V1Y 9F3) with Taxes "ST-S9-23 HST".',
    'Have an Estimate work order for "ST-S9-23 Shop" created for this test with one line carrying one part sold at $100.00 and $100.00 of labor (for example 1 hour at $100.00 per hour), and no fees or shop supplies, whose Ship To reads "This customer" (work order ST-S9-23).'],
   ['Open work order ST-S9-23.', 'Open the Finance tab.', 'Expand the Customer card.', 'Pick "ST-S9-23 Yard" in the "Ship To" field.', 'Open the Finance tab.'],
   [['Work order ST-S9-23 opens.'],
    ['No tax is charged: the total is $200.00 (part $100.00 + labor $100.00).', 'Where the Finance tab names a tax, it is "ST-S9-23 PST".'],
    ['The "Ship To" field reads "This customer".'],
    ['The field reads "ST-S9-23 Yard".', 'No "Tax changed" toast shows.'],
    ['Still no tax is charged: the total is $200.00, not $224.00.', 'Where the Finance tab names a tax, it is still "ST-S9-23 PST", never "ST-S9-23 HST".']],
   why='Same v33 rewording as 10006533; the title said "stays tax-free", which v33 no longer says (a taxable fee is still taxed for this customer). Whole case rewritten.',
   drives=S9N2)

FEE = lambda wo, name, amt, taxable: (f'Work order {wo} has a work order fee "{name}" of ${amt}, Taxable "{taxable}": from the work order\'s menu, '
                                      f'"Add Work Order Fee / Discount", Name "{name}", Type "Fee", Calculation type "Flat Amount", Amount {amt}, '
                                      f'Taxable "{taxable}", then "Add Fee".')
new('N1', "A taxable fee is still taxed at the customer's own tax when all settings are off",
    'SV-13635 (S9-N2 S9-R3)', "Ship To / Ship To and the document's tax (10000179)",
    [SIGN_TAX, LOC5,
     'Have two taxes created for this test: "ST-S9-25 GST" at 5% and "ST-S9-25 Zero" at 0%, each with Tax Labor, Tax Parts and Tax Shop Supplies all on.',
     'Have a customer created for this test, "ST-S9-25 Shop", with Taxes "ST-S9-25 GST" and, under it in Edit Customer, Tax Labor, Tax Parts and Tax Shop Supplies all turned off.',
     '"ST-S9-25 Shop" has a saved Ship To address "ST-S9-25 Yard" (9425 Gordon Drive, Kelowna, British Columbia V1Y 9F6) with Taxes "ST-S9-25 Zero".',
     'Have an Estimate work order for "ST-S9-25 Shop" created for this test with one line carrying one part sold at $100.00, and no labor or shop supplies, whose Ship To reads "This customer" (work order ST-S9-25).',
     FEE('ST-S9-25', 'ST-S9-25 Fee', '100.00', 'Yes')],
    ['Open work order ST-S9-25.', 'Open the Finance tab.', 'Expand the Customer card.', 'Pick "ST-S9-25 Yard" in the "Ship To" field.', 'Open the Finance tab.'],
    [['Work order ST-S9-25 opens.'],
     ['The tax is "ST-S9-25 GST": $5.00, which is 5% of the $100.00 fee only. The $100.00 part is not taxed.', 'The total is $205.00 ($100.00 + $100.00 + $5.00).'],
     ['The "Ship To" field reads "This customer".'],
     ['The field reads "ST-S9-25 Yard".', 'No "Tax changed" toast shows.'],
     ['The tax is still "ST-S9-25 GST": $5.00 on the $100.00 fee, and the total is still $205.00.', 'It is not $0.00: the Ship To\'s 0% tax "ST-S9-25 Zero" is not used.']],
    why='v33 adds the fee rule with its own worked example (customer tax 5%, Ship To tax 0%, $100 taxable fee: tax $5.00). No case had a fee on a customer whose own tax charges nothing. The review sheet\'s "What stays the same" row 13 (Production, 22 Dec, S1-2087) records the same figure today.',
    drives=S9N2)

new('N2', "At a taxed Ship To, fees keep their Taxable setting for an all-off customer",
    'SV-13635 (S9-N2 S9-R3)', "Ship To / Ship To and the document's tax (10000179)",
    [SIGN_TAX, LOC5,
     'Have two taxes created for this test: "ST-S9-26 GST" at 5% and "ST-S9-26 HST" at 12%, each with Tax Labor, Tax Parts and Tax Shop Supplies all on.',
     'Have a customer created for this test, "ST-S9-26 Shop", with Taxes "ST-S9-26 GST" and, under it in Edit Customer, Tax Labor, Tax Parts and Tax Shop Supplies all turned off.',
     '"ST-S9-26 Shop" has a saved Ship To address "ST-S9-26 Yard" (9426 Gordon Drive, Kelowna, British Columbia V1Y 9F7) with Taxes "ST-S9-26 HST".',
     'Have an Estimate work order for "ST-S9-26 Shop" created for this test with one line carrying one part sold at $100.00, and no labor or shop supplies, whose Ship To reads "This customer" (work order ST-S9-26).',
     FEE('ST-S9-26', 'ST-S9-26 Fee', '100.00', 'Yes'),
     FEE('ST-S9-26', 'ST-S9-26 Untaxed Fee', '50.00', 'No')],
    ['Open work order ST-S9-26.', 'Open the Finance tab.', 'Expand the Customer card.', 'Pick "ST-S9-26 Yard" in the "Ship To" field.', 'Open the Finance tab.'],
    [['Work order ST-S9-26 opens.'],
     ['The tax is "ST-S9-26 GST": $5.00, which is 5% of the $100.00 taxable fee only. The part and the $50.00 untaxed fee are not taxed.', 'The total is $255.00 ($100.00 + $100.00 + $50.00 + $5.00).'],
     ['The "Ship To" field reads "This customer".'],
     ['The field reads "ST-S9-26 Yard".', 'No "Tax changed" toast shows.'],
     ['The tax is still "ST-S9-26 GST": $5.00, and the total is still $255.00.', 'It is not $12.00 or more: the Ship To\'s 12% tax "ST-S9-26 HST" is not used, and the untaxed fee stays untaxed.']],
    why='v33: "A fee or discount is taxed or not as set on that fee or discount". Checks both settings of Taxable at a Ship To whose own tax would charge more, so using the Ship To\'s tax shows.',
    drives=S9N2)

# ---- "Cancel" in the customer and asset windows: use the close X ------------------------------------------------------
CANCEL = ('PRD v33 S1-R7: "Cancel or the close X discards every held change; nothing is saved." ShopView repository (develop 9bacf397): '
          'CustomerDialog.vue footer has only "Delete" and "Save"; CloseConfirmationDialog.vue: title "Confirmation", button "Close". '
          'Review sheet D96vmL5PwxUjYoHpeFc8CP rev 14, PRD text fixes row 7: "These windows have no Cancel button, today or in the build."')
def cancel_fix(cid, title, idx_cancel, window='Edit Customer'):
    c = live[cid]
    steps = [html.unescape(re.sub('<[^>]+>', '', s)).strip() for s in re.findall(r'<li>(.*?)</li>', c['steps'], re.S)]
    blocks = re.findall(r'<p><strong>Step \d+:</strong></p><ul>(.*?)</ul>', c['expected'], re.S)
    res = [[html.unescape(re.sub('<[^>]+>', '', x)).strip() for x in re.findall(r'<li>(.*?)</li>', b, re.S)] for b in blocks]
    pre = [html.unescape(re.sub('<[^>]+>', '', x)).strip() for x in re.findall(r'<li>(.*?)</li>', c['preconditions'].split('</ul>')[0], re.S)]
    assert 'Cancel' in steps[idx_cancel], (cid, steps[idx_cancel])
    steps[idx_cancel] = f'Click the close X in the {window} window\'s header.'
    if idx_cancel + 1 < len(steps) and steps[idx_cancel + 1].startswith('Confirm closing'):
        steps[idx_cancel + 1] = 'Click "Close" in the "Confirmation" window.'
        res[idx_cancel + 1] = [f'The {window} window closes.']
    if steps and steps[-2:-1] and 'again' in ' '.join(steps):
        steps = [s.replace('Click "Edit Customer" again.', 'Click "Edit Customer".') for s in steps]
    return pre, steps, res
for cid, title, i in [(10005532, 'An address added in Edit Customer is lost when the window is closed unsaved', 10),
                      (10005535, 'Deleting an address in Edit Customer and closing unsaved keeps the address', 6),
                      (10005539, 'Update All in Edit Customer is dropped when the window is closed unsaved', 6),
                      (10005649, 'A copy in Edit Customer is held and dropped when the window is closed unsaved', 7)]:
    pre, steps, res = cancel_fix(cid, title, i)
    rw(cid, title, pre, steps, res, why='The step "Click Cancel in the Edit Customer window" names a button the window does not have (repository labels; review sheet text fix row 7). S1-R7 gives the close X as the other way to discard, so the case uses it. "Confirm closing" now names the button ("Close"). Title says "closed unsaved" instead of "cancelled".', drives=CANCEL)

pre, steps, res = cancel_fix(10005666, None, 10, window='Edit Asset')
res[10] = ['The Edit Asset window closes, or a "Confirmation" window first asks "Are you sure you want to close this dialog?".']
steps.insert(11, 'If the "Confirmation" window shows, click "Close" in it.'); res.insert(11, ['The Edit Asset window closes.'])
rw(10005666, 'Add Address in Edit Asset is dropped when the asset is not saved', pre, steps, res,
   why='"Click Cancel in the Edit Asset window" names a button the window does not have (VehicleDialog.vue: the footer\'s left button reads "Delete", shown only when editing with delete permission). The PRD gives no Cancel for the asset window (S7-R5: "both are saved only with the asset\'s Save"). The close X is used, with the confirmation as its own step.',
   drives='PRD v33 S7-R5: "\\"Add Address\\" holds a new address for the customer ... and points the asset at it; both are saved only with the asset\'s Save." Repository VehicleDialog.vue (develop 9bacf397) cancel-button-text="Delete".')

# ---- Release day / "as before": staging both sides (Rules 141, 149, 151) ----------------------------------------------
STG_FOLDER = 'Ship To / To be Run On Staging (new folder, Rule 151)'
R149 = ('Rule 149 (14 Dec 2026): before-and-after pictures are taken on staging, both sides, never on production after the release. '
        'Rule 151: a record the app can no longer create once the feature ships (made before the release) is set up on staging and the case moves to "To be Run On Staging".')
def stg(cid, title, pre, steps, res, why, drives, before_pics=True):
    rw(cid, title, pre, steps, res, auto=AUTO_STG, keep_pics=True, why=why + ' ' + R149, drives=drives, section=STG_FOLDER,
       extra_pics='' if not before_pics else '<p><strong>"Before" pictures (staging, taken before Ship To reached it)</strong></p><p>[attached by the staging job; file names below]</p>')

SIGN_INV = ("Sign in as a user whose role has 'Customers → View', 'Work orders → Create & Edit', 'Invoicing & payments → View', "
            "'Invoicing & payments → Create & Edit' and 'See Financial Data'.")
DOC = ("the organization's document design setting (the setting that switches invoices and estimates between the modern and legacy layouts)")
stg(10005785, 'Without a Ship To an invoice prints as it did before Ship To, on staging',
    [SIGN_INV, STG_AFTER, SAME,
     'Have the customer "ST-REL-1 Shop" that was set up on staging before Ship To reached it, with a full Canadian address on file.',
     'Have a work order for "ST-REL-1 Shop" created for this test with a single line at $100.00, left on Ship To "This customer", then invoiced.',
     'The attached pictures st-rel-1-before-modern.png and st-rel-1-before-legacy.png show the invoice PDF of a work order for "ST-REL-1 Shop" with the same single $100.00 line, made on staging before Ship To reached it, in the modern and the legacy design.',
     f'Make sure {DOC} is modern.'],
    ['Open the work order\'s invoice PDF.', f'Set {DOC} to legacy.', 'Open the work order\'s invoice PDF again.', f'Set {DOC} back to modern.'],
    [['Apart from the invoice number and dates, the PDF shows the same blocks in the same places, with the same headings and text, as st-rel-1-before-modern.png.', 'No Ship To block or banner prints.'],
     ['The setting reads legacy.'],
     ['Apart from the invoice number and dates, the PDF matches st-rel-1-before-legacy.png.', 'No "Ship To" heading prints.'],
     ['The setting reads modern.']],
    why='The case compared the build with production side by side; Rule 149 puts both sides on staging.',
    drives='PRD v33 Release day: "every document, total, tax, report and QuickBooks invoice matches the day before." S11-N1.')

stg(10005786, "Without a Ship To a work order's tax and total stay as before Ship To",
    [SIGN_INV, STG_AFTER, SAME,
     'Have the customer "ST-REL-2 Shop" (Taxes on "Default Tax Settings") and its Estimate work order ST-REL-2, with one part sold at $100.00 and no labor, fees or shop supplies, both set up on staging before Ship To reached it.',
     "Make sure the location's own tax has the same name and rate as in the attached picture st-rel-2-before-finance.png, which shows work order ST-REL-2's Finance tab before Ship To reached staging."],
    ['Open work order ST-REL-2.', 'Open the Finance tab.'],
    [['Work order ST-REL-2 opens.'],
     ['The tax name, the tax amount and the total are the same as in st-rel-2-before-finance.png.']],
    why='The case compared the build with production; Rule 149 puts both sides on staging. The same work order is now seen before and after, so nothing but the release differs.',
    drives='PRD v33 Release day: "every document, total, tax, report and QuickBooks invoice matches the day before." S9-R3: "The manual, customer, location and organization steps work as today".')

stg(10005787, 'On release day existing work orders read This customer',
    ["Sign in as a user whose role has 'Customers → View' and 'Work orders → Create & Edit'.", STG_AFTER, SAME,
     'Have work order ST-REL-3, set up on staging before Ship To reached it.',
     "The attached picture st-rel-3-before-card.png shows work order ST-REL-3's expanded Customer card before Ship To reached staging."],
    ['Open work order ST-REL-3.', 'Expand the Customer card.'],
    [['Work order ST-REL-3 opens.'],
     ['A "Ship To" field under Bill To reads "This customer".', 'Every other field matches st-rel-3-before-card.png.']],
    why='The case ran on production after the release; Rule 149/151 move it to staging with the record and picture made there first.',
    drives='PRD v33 Release day: "every existing document is \\"This customer\\"". S5-R1.')

stg(10005788, 'On release day no customer has saved Ship To addresses',
    ["Sign in as a user whose role has 'Customers → View' and 'Customers → Create & Edit'.", STG_AFTER,
     'Have the customer "ST-REL-4 Shop", set up on staging before Ship To reached it.'],
    ['Open the customer page of "ST-REL-4 Shop".', 'Click "Edit Customer".', 'Click the "Ship To" field.'],
    [['The left card shows no "Ship To" line.'], ['The "Ship To" field reads "This customer".'],
     ['The list shows only "ST-REL-4 Shop" ("This customer") and "Add Address".']],
    why='The case ran on production after the release against a customer made before it; Rule 151 moves it to staging with the customer made there first.',
    drives='PRD v33 Release day: "Nothing is migrated. No customer has a saved Ship To address". S1-R1.', before_pics=False)

stg(10005789, "On release day the Sales Tax report's Ship To column is blank",
    ["Sign in as a user whose role has 'Customers → View', 'Reports' page access, 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.",
     STG_AFTER, SAME,
     'Have two invoices for the customer "ST-REL-5 Shop", made on staging before Ship To reached it.',
     'The attached picture st-rel-5-before-sales-tax.png shows the Sales Tax report before Ship To reached staging, for the date range written on it, searched for "ST-REL-5".'],
    ['Open Reports → Sales Tax.', 'Set the report\'s date range to the range written on st-rel-5-before-sales-tax.png.', 'Type "ST-REL-5" in the report\'s search.'],
    [['The Sales Tax report opens.'], ['The report lists invoices for that range.'],
     ['A "Ship To" column sits right after Customer and is blank on both "ST-REL-5 Shop" invoices.', 'Every other column of those two rows matches st-rel-5-before-sales-tax.png.']],
    why='The case ran on production after the release; Rule 149/151 move it to staging. A fixed date range and a search for the test customer keep other people\'s invoices out of the comparison (Rule 141).',
    drives='PRD v33 S12-R4: "gain a \\"Ship To\\" column right after Customer ... blank when it has none"; "The report\'s search still finds invoices by invoice number and customer name only". S12-N2.')

stg(10005790, 'Invoices made before the release never print a Ship To',
    ["Sign in as a user whose role has 'Customers → View', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.",
     STG_AFTER, SAME,
     'Have invoice ST-REL-6, made on staging before Ship To reached it.',
     'The attached picture st-rel-6-before-pdf.png is invoice ST-REL-6\'s PDF opened before Ship To reached staging.'],
    ['Open invoice ST-REL-6\'s PDF.'],
    [['No Ship To block or banner prints.', 'The PDF matches st-rel-6-before-pdf.png.']],
    why='The case ran on production after the release; Rule 149/151 move it to staging with the invoice and its PDF picture made there first.',
    drives='PRD v33 S11-N4: "Statements, purchase orders and invoices created before release never print a Ship To."')

stg(10005797, "Windows outside Ship To keep today's closing behavior",
    ["Sign in as a user whose role has 'Customers → View' and 'Customers → Create & Edit', and can open Edit Asset.", STG_AFTER, SAME,
     'Have the customer "ST-REL-13 Shop" with an asset "ST-REL-13 Unit", set up on staging before Ship To reached it.',
     'The attached picture st-rel-13-before-close.png shows what happened on staging before Ship To reached it when "ST-REL-13 change" was typed in Notes of Edit Asset and the close X was clicked.'],
    ['Open asset "ST-REL-13 Unit".', 'Open Edit Asset.', 'Type "ST-REL-13 change" in Notes.', 'Click the close X.'],
    [['The asset page opens.'], ['The Edit Asset window opens.'], ['Notes shows the text.'],
     ['The window behaves as in st-rel-13-before-close.png: it asks or closes in the same way.']],
    why='The case compared the build with production; Rule 149 puts both sides on staging.',
    drives='PRD v33 S1-R11 names only New Customer, Edit Customer, New Work Order and Edit Work Order; Release day: "These are the only changes a shop can see".')

stg(10005776, 'A This customer invoice reaches AccountingHub exactly as before Ship To',
    [SIGN_INV, STG_AFTER + ' Staging sends invoices to an AccountingHub company you can open.', SAME,
     'Have the customer "ST-S14-4 Shop", set up on staging before Ship To reached it.',
     'Have a work order for "ST-S14-4 Shop" created for this test, left on Ship To "This customer", with a single line at $100.00, Complete and ready to invoice.',
     'The attached picture st-s14-4-before-ah.png shows, in AccountingHub, the invoice of a work order for "ST-S14-4 Shop" with the same single $100.00 line, made on staging before Ship To reached it.'],
    ['Invoice the work order.', 'Open the invoice in AccountingHub.'],
    [['The invoice is created.'],
     ['Apart from the invoice number and dates, it shows the same fields, in the same places, with the same customer, lines, tax and total as st-s14-4-before-ah.png.']],
    why='The case compared the build with production; Rule 149 puts both sides on staging.',
    drives='PRD v33 S14-N1 / S14-R1; Release day: "every document ... matches the day before."')

stg(10005772, 'Invoices made before the release are not sent to QuickBooks again',
    ["Sign in as a user whose role has 'Customers → View', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.",
     STG_AFTER + ' Use the staging location connected to a QuickBooks company you can open.', SAME,
     'Have invoice ST-S13-12, made and sent to QuickBooks on staging before Ship To reached it.',
     'The attached picture st-s13-12-before-qb.png shows invoice ST-S13-12 in QuickBooks before Ship To reached staging.'],
    ['In QuickBooks, open invoice ST-S13-12.'],
    [['It is the same single invoice as in st-s13-12-before-qb.png, with no shipping address added and no second copy.']],
    why='The case ran on production after the release; Rule 149/151 move it to staging with the synced invoice made there first.',
    drives='PRD v33 S13-N3: "Invoices created before release are not re-sent."')

# ---- outputs --------------------------------------------------------------------------------------------------------
os.makedirs(os.path.join(HERE, 'authoring'), exist_ok=True)
prop = {k: {'fields': {'title': v['title'], 'custom_preconds': v['preconditions'], 'custom_steps': v['steps'], 'custom_expected': v['expected']}} for k, v in D.items()}
json.dump(prop, open(os.path.join(HERE, 'authoring', 'proposals.json'), 'w'), indent=1, ensure_ascii=False)
json.dump(D, open(os.path.join(HERE, 'DRAFTS-2026-12-22.json'), 'w'), indent=1, ensure_ascii=False)
json.dump([dict(id=k, title=v['title'], preconditions=v['preconditions'], steps=v['steps'], expected=v['expected']) for k, v in D.items()],
          open(os.path.join(HERE, 'drafts-as-cases.json'), 'w'), indent=1, ensure_ascii=False)
print('drafts:', len(D), [k for k in D])
