# Staging, after release: QuickBooks documents with Ship To on "This customer" stay as they were (records and pictures: staging-before-2026-12-22/quickbooks, 22 Dec 2026).
# Expected results: PRD v35 S13-N1, S13-R2, S13-N3 and the release-day section ("... every report and QuickBooks invoice matches the day before").
STG_SEC = "Ship To / To be Run On Staging (10000258)"
HOLD_STG = "AUTOMATION: HOLD - runs on staging against records and pictures made there before Ship To reached staging"
CA9, GOK = "Staging Heavy Duty - 9919", "Las Goku"
SIDE = ('Use the same user and the same location as the attached "before" pictures, with the app\'s time-zone setting and your computer\'s time zone the same as when they were taken (the picture names them). '
        'Open the attached picture beside the screen in the same sitting and take a screenshot of the screen you compare with it, so both sides are screenshotted.')
MAPS = 'Before the test, a staging administrator at Las Goku opens Administration → QuickBooks and sets Labor to "Services", Shop Supplies to "Maintenance & Repair", Part to "Pump" and Tax GST to "California". All four were empty; empty them again after the test.'
PW = "'Customers → View', 'Work orders → View', 'Work orders → Create & Edit', 'Work order lines → Create & Edit', 'Pick Parts', 'Catalog/Inventory → View', " + P_INV
PP = "'Customers → View', 'Part sales → View', 'Part sales → Create & Edit', 'Pick Parts', 'Catalog/Inventory → View', " + P_INV
def stg_loc(i, loc):
    tz, comp = ("America/Edmonton, Mountain Time", "STAGING Canada") if loc == CA9 else ("America/Detroit, Eastern Time", "QA 2 US")
    return [f'Sign in on staging as "ST-QB-{i} Tester", whose role "ST-QB-{i} Role" has exactly ' + (PP if i == 3 else PW) + ".", f"Work at {loc} (its time zone setting is {tz}).",
            f'Use staging, after the Ship To feature has reached it (the customer\'s Edit Customer window shows a "Ship To" field). {loc} is connected to the QuickBooks sandbox company "{comp}"; you need a QuickBooks login that opens it.', SIDE]
def swo(i): return (f'Have a work order for "ST-QB-{i} Customer" created for this test, left on Ship To "This customer", with one line carrying one "ST-QB-{i} Part" (part number ST-QB-{i}-P) from stock at $100.00 and no labor, '
                    'Complete and ready to invoice (total $105.00).')
def cust(i, more=""): return f'Have the customer "ST-QB-{i} Customer", set up on staging before Ship To reached it{more}.'
def stg(key, title, refs, i, loc, rest, pics, steps_l, results, line, why):
    new(key, title=title, refs=refs, section=STG_SEC, pre_l=stg_loc(i, loc) + ([MAPS] if loc == GOK else []) + rest, steps_l=steps_l, results=results, auto=HOLD_STG, why=why, driving_line=line)
    D[key]["before_pictures"] = [{"name": p, "file": p} for p in pics]
    D[key]["preconditions"] += ('<p><strong>&#34;Before&#34; pictures (staging, taken before Ship To reached it)</strong></p><p>pictures: staging-before-2026-12-22/quickbooks</p>' + "".join(f"<p>{p}</p>" for p in pics))
N1 = PRD + ' S13-N1: "With "This customer", no shipping address is sent, as today; QuickBooks may fill in the QuickBooks customer\'s own shipping address, as it does today."'
R2s = PRD + ' S13-R2: "A credit sent to QuickBooks as a credit memo, including a part sale credit, carries its original invoice\'s Ship To. A credit refunded as a refund receipt is sent as today, with no shipping address."'
N3 = PRD + ' S13-N3: "Invoices created before release are not re-sent."'
SAME = "Apart from the number, dates and unit details, it shows the same fields with the same values as in {p}: {v}."
NEWST = "New. A shop that never uses Ship To must see no change in QuickBooks after the release."

p1, p2 = "st-qb1-02-quickbooks-customer-addresses.png", "st-qb1-04-quickbooks-invoice.png"
stg("V35-ST1", "In Canada a This customer invoice still shows the customer's own shipping", "SV-13639 (S13-N1)", 1, CA9,
    [cust(1, "; in QuickBooks it has its own shipping address, 101 Shipping Lane NW, Edmonton"), swo(1), f"The attached picture {p2} shows invoice S2-48488 for the same customer and the same part, made before Ship To reached staging."], [p1, p2],
    ['In QuickBooks, open the customer "ST-QB-1 Customer" and its Customer Details.', "On staging, open the work order's Finance tab.", 'Click "Create Invoice".', "In QuickBooks, open the invoice with that number."],
    [f"Its billing and shipping addresses are the ones in {p1}.", 'The Finance tab shows "Create Invoice" and total $105.00.', "The invoice is created; note its number.",
     SAME.format(p=p2, v='billing address in Calgary, "Shipping to" 101 Shipping Lane NW, Edmonton, tax $5.00, total $105.00')], N1, NEWST)
p = "st-qb2-03-quickbooks-credit-memo.png"
stg("V35-ST2", "In Canada a credit with This customer reaches QuickBooks as before Ship To", "SV-13639 (S13-R2 S13-N1)", 2, CA9,
    [cust(2), swo(2).replace("Complete and ready to invoice (total $105.00)", "invoiced and sent to QuickBooks (total $105.00)"), f"The attached picture {p} shows credit memo CM-4925(S2-48489) for the same customer and the same part, made before Ship To reached staging."], [p],
    ["Open the work order's Finance tab.", 'Click "Issue Credit" in the invoice\'s ⋮ menu.', 'Choose "Issue Store Credit" with the whole part returned.', 'Type the reason "ZZAUTOTEST part returned".', "Confirm the window.", "In QuickBooks, open the credit memo with that number."],
    ["The invoice shows.", 'The "Issue Credit" window opens.', "The window shows subtotal $100.00, tax $5.00 and total $105.00.", "The reason shows.", "The credit is created; note its number.",
     SAME.format(p=p, v="billing address only, no shipping address, tax $5.00, total $105.00")], R2s, NEWST)
p1, p2 = "st-qb3-03-quickbooks-invoice.png", "st-qb3-05-quickbooks-credit-memo.png"
stg("V35-ST3", "In the US a part sale and its credit reach QuickBooks as before Ship To", "SV-13639 (S13-N1 S13-R2)", 3, GOK,
    [cust(3), 'Have a part sale for "ST-QB-3 Customer" created for this test, left on Ship To "This customer", with one "ST-QB-3 Part" (part number ST-QB-3-P) at $100.00, authorized and picked (total $105.00).',
     f"The attached pictures {p1} and {p2} show invoice PGOKU-3112 and its credit memo CM-4927(PGOKU-3112) for the same customer and the same part, made before Ship To reached staging."], [p1, p2],
    ["Open the part sale's Finance tab.", 'Click "Create Invoice".', 'In the "New Customer Payment" window, choose the Payment Method "Charge Account". Do not close the window with its X: that removes the invoice.', 'Click "Charge Account".',
     "In QuickBooks, open the invoice with that number.", 'On staging, click "Issue Credit" in the part sale\'s ⋮ menu.', 'Choose "Parts are being returned" and "Issue Store Credit" for the whole part.', 'Type the reason "ZZAUTOTEST part returned".', 'Click "Issue Credit".', "In QuickBooks, open the credit memo with that number."],
    ['The Finance tab shows "Create Invoice".', 'The "New Customer Payment" window opens.', '"Charge Account" is selected.', "The part sale reads Invoiced; note the invoice number.",
     SAME.format(p=p1, v="bill to address in San Pablo, no shipping address, sales tax $5.00, total $105.00"), 'The "Issue Credit" window opens.', "The window shows subtotal $100.00, tax $5.00 and total $105.00.", "The reason shows.", "The credit is created; note its number.",
     SAME.format(p=p2, v="billing address only, no shipping address, tax $5.00, total $105.00")], R2s, NEWST)
p1, p2, p3 = "st-qb4-02-quickbooks-customer-list.png", "st-qb4-03-quickbooks-credit-memo.png", "st-qb4-04-quickbooks-refund-cheque.png"
stg("V35-ST4", "In Canada a cash refund reaches QuickBooks as before Ship To", "SV-13639 (S13-R2)", 4, CA9,
    [cust(4), swo(4).replace("Complete and ready to invoice (total $105.00)", "invoiced and paid in cash (total $105.00)"), f"The attached pictures {p1}, {p2} and {p3} show what a cash refund of the same part sent for the same customer before Ship To reached staging."], [p1, p2, p3],
    ["Open the work order's Finance tab.", 'Click "Issue Credit" in the invoice\'s ⋮ menu.', 'Choose "Issue Refund" with the whole part returned.', 'Choose the payment method "Cash".', 'Type the reason "ZZAUTOTEST part returned, cash refund".', "Confirm the window.",
     'In QuickBooks, open the "ST-QB-4 Customer" Transaction List.', "Open the credit memo with that number.", "Open the cheque for the same refund."],
    ["The invoice shows as paid.", 'The "Issue Credit" window opens.', "The window shows total $105.00.", '"Cash" is selected.', "The reason shows.", "The credit is created and refunded; note its number.",
     f"The refund added the same kinds of rows, with the same amounts, as in {p1}: a credit memo of -$105.00, a cheque of $105.00 and a payment of $0.00.",
     SAME.format(p=p2, v="billing address only, no shipping address, tax $5.00, total $105.00"), SAME.format(p=p3, v="mailing address in Calgary, no tax, $105.00")], R2s, NEWST)
p = "st-qb5-03-quickbooks-invoice.png"
stg("V35-ST5", "In the US a This customer invoice reaches QuickBooks as before Ship To", "SV-13639 (S13-N1 S13-R3)", 5, GOK,
    [cust(5), swo(5), f"The attached picture {p} shows invoice SGOKU-48491 for the same customer and the same part, made before Ship To reached staging."], [p],
    ["Open the work order's Finance tab.", 'Click "Create Invoice".', "In QuickBooks, open the invoice with that number."],
    ['The Finance tab shows "Create Invoice" and total $105.00.', "The invoice is created; note its number.", SAME.format(p=p, v="bill to address in San Pablo, no shipping address, sales tax $5.00 (ShopView's), total $105.00")], N1, NEWST)
p1, p2 = "st-qb3-04-quickbooks-customer-list.png", "st-qb5-02-quickbooks-customer-list.png"
new("V35-ST6", title="In the US invoices made before the release are not sent to QuickBooks again", refs="SV-13639 (S13-N3)", section=STG_SEC,
    pre_l=['Have a QuickBooks login that opens the sandbox company "QA 2 US", which the staging location Las Goku is connected to.', 'Use staging, after the Ship To feature has reached it (a customer\'s Edit Customer window shows a "Ship To" field).',
           SIDE.replace("the same user and the same location as", "the same QuickBooks login and company as"),
           "Run this test before the other Las Goku tests in this folder, or leave out the documents those tests added: compare only the numbers named here.",
           'Have invoice PGOKU-3112 with its credit memo CM-4927(PGOKU-3112) for "ST-QB-3 Customer", and invoice SGOKU-48491 for "ST-QB-5 Customer", all $105.00 and dated 12/22/2026, sent to QuickBooks before Ship To reached staging.'],
    steps_l=['In QuickBooks, open the "ST-QB-3 Customer" Transaction List.', 'Open the "ST-QB-5 Customer" Transaction List.', "Open invoice SGOKU-48491."],
    results=[f"PGOKU-3112 and CM-4927(PGOKU-3112) are listed once each with the amounts in {p1}.", f"SGOKU-48491 is listed once, $105.00, as in {p2}.", "It has no shipping address."],
    auto=HOLD_STG, why="C10005772 checks this for the Canadian company only.", driving_line=N3)
D["V35-ST6"]["before_pictures"] = [{"name": x, "file": x} for x in (p1, p2)]
D["V35-ST6"]["preconditions"] += '<p><strong>&#34;Before&#34; pictures (staging, taken before Ship To reached it)</strong></p><p>pictures: staging-before-2026-12-22/quickbooks</p>' + "".join(f"<p>{x}</p>" for x in (p1, p2))
p1, p2, p3 = "st-qb6-02-quickbooks-customer-list.png", "st-qb6-03-quickbooks-credit-memo.png", "st-qb6-04-quickbooks-refund-check.png"
stg("V35-ST7", "In the US a cash refund reaches QuickBooks as before Ship To", "SV-13639 (S13-R2)", 6, GOK,
    [cust(6), swo(6).replace("Complete and ready to invoice (total $105.00)", "invoiced and paid in cash (total $105.00)"), f"The attached pictures {p1}, {p2} and {p3} show what a cash refund of the same part sent for the same customer before Ship To reached staging."], [p1, p2, p3],
    ["Open the work order's Finance tab.", 'Click "Issue Credit" in the invoice\'s ⋮ menu.', 'Choose "Issue Refund" with the whole part returned.', 'Choose the payment method "Cash".', 'Type the reason "ZZAUTOTEST part returned, cash refund".', "Confirm the window.",
     'In QuickBooks, open the "ST-QB-6 Customer" Transaction List.', "Open the credit memo with that number.", "Open the check for the same refund."],
    ["The invoice shows as paid.", 'The "Issue Credit" window opens.', "The window shows total $105.00.", '"Cash" is selected.', "The reason shows.", "The credit is created and refunded; note its number.",
     f"The refund added the same kinds of rows, with the same amounts, as in {p1}: a credit memo of -$105.00, a check of $105.00 and a payment of $0.00.",
     SAME.format(p=p2, v="billing address in San Pablo, no shipping address, tax $5.00, total $105.00"), SAME.format(p=p3, v="mailing address in San Pablo, no tax, $105.00")], R2s, NEWST)
