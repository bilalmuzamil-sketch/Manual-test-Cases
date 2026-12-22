# QuickBooks in Canada AND the United States (QA lead, 22 Dec 2026: "make sure that the tests work well with both US and Canada").
# Why two sets: today's app sends tax to QuickBooks one way for a US company and another way for every other country
# (shopview 9bacf397, InvoiceEntityMap.php:89-92 and CreditMemoEntityMap.php:172-199), so a Canadian pass proves nothing about the US.
# Expected results: PRD v35 Story 13. The US addresses below come from qb1-us-location-2026-12-22/SETUP.md (states where QA 1 US does and does not collect).
import json as _j
US = _j.load(open(os.path.join(HERE, "us-addresses.json")))
QBS = "Ship To / QuickBooks sync"
QSIGN = SIGN + "'Customers → View', '%s → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'."
CA_LOC = "Work at a location in Canada that is connected to a Canadian QuickBooks Online company you can open in a second tab."
US_LOC = "Work at a location in the United States that is connected to a US QuickBooks Online company you can open in a second tab."
AST = "That QuickBooks company has Automated Sales Tax on: its Sales Tax page shows no set-up steps left to do."
S13 = PRD + ' S13-%s'
def ustax(n): return f'Have a tax created for this test, "{n} Tax" at 12%, with Tax Labor, Tax Parts and Tax Shop Supplies all on, matched to a tax on Administration → QuickBooks → Taxes.'
def usshop(n, a, tax=None): return f'Have a customer created for this test, "{n} Shop", with a saved Ship To address "{n} Yard" at {a["street"]}, {a["city"]}, {a["state"]} {a["zip"]}, United States' + (f', with Taxes "{tax}".' if tax else '.')
def usaddr(a): return f'Its shipping address reads "{a["street"]}", "{a["city"]}", "{a["state"]}" (the full name), "{a["zip"]}" and the United States.'
ONE = "with one line carrying one part sold at $100.00, and no labor, fees or shop supplies"
def wo(n, st, ship=None): return f'Have a work order for "{n} Shop" created for this test {ONE}, whose Ship To is "{ship or n + " Yard"}", {st} (work order {n}).'
C1, C2 = US["collect"], US["no_collect"]

# ---- Canada: the existing cases say which country they are for; the refund case names what QuickBooks really receives
def ca_loc(items): return [CA_LOC if "connected to a QuickBooks Online sandbox company" in i else i for i in items]
WHY_CA = "Names the country, so the tester knows a Canadian company is meant. What is checked does not change. The US has its own case."
WHY_US = "New US version. The app sends tax and addresses to a US company by its own route, so the Canadian case does not cover it."
R1 = S13 % 'R1: "The invoice is sent with its Ship To as the QuickBooks shipping address: street, Address 2, city, State/Province by full name, ZIP/Postal and country."'
R2 = S13 % 'R2: "A credit sent to QuickBooks as a credit memo, including a part sale credit, carries its original invoice\'s Ship To. A credit refunded as a refund receipt is sent as today, with no shipping address."'
R4 = S13 % 'R4: "In a QuickBooks company with Automated Sales Tax on, QuickBooks keeps ShopView\'s tax total. It only splits that total across the tax agencies of the shipping address, or of the customer\'s address when none is sent."'
R5 = S13 % 'R5: "A Ship To in a state where that QuickBooks company does not collect tax keeps ShopView\'s tax total; QuickBooks files it under its "Out of scope" tax agency."'
W, PS = "Work orders", "Part sales"
FIN = 'The Finance tab shows "Create Invoice".'

def canada(cid, title, area, rest, steps_l, results, line, why=WHY_CA, **kw):
    change(cid, title=title, pre_l=[QSIGN % area, CA_LOC] + rest, steps_l=steps_l, results=results, why=why, driving_line=line, **kw)

canada(10005761, "In Canada an invoice reaches QuickBooks with its Ship To address", W,
    ['Have a customer created for this test, "ST-S13-1 Shop", with a saved Ship To address "ST-S13-1 Yard" at 1301 Ellis Street, Address 2 "Gate 3", Kelowna, British Columbia V1Y 8F1, Canada.',
     'Have a work order for "ST-S13-1 Shop" created for this test with Ship To "ST-S13-1 Yard", Complete and ready to invoice (work order ST-S13-1).'],
    ["Open work order ST-S13-1's Finance tab.", 'Click "Create Invoice".', "In QuickBooks, open the invoice with that number."],
    [FIN, "The invoice is created; note its number, tax and total.",
     ['Its shipping address reads "1301 Ellis Street", "Gate 3", "Kelowna", "British Columbia" (the full name), "V1Y 8F1" and Canada.', "Its tax and total equal the ones noted in step 2."]], R1)
canada(10005762, "In Canada QuickBooks gets ShopView's own tax whatever the Ship To", W,
    [LOC5, 'Have a tax created for this test, "ST-S13-2 HST" at 12%, with Tax Labor, Tax Parts and Tax Shop Supplies all on, matched to a 12% tax on Administration → QuickBooks → Taxes.',
     'Have a customer created for this test, "ST-S13-2 Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-S13-2 Spokane Yard" at 1302 Division Street, Spokane, Washington 99202, United States, with Taxes "ST-S13-2 HST".',
     f'Have a work order for "ST-S13-2 Shop" created for this test {ONE}, Ship To "ST-S13-2 Spokane Yard", Complete and ready to invoice (work order ST-S13-2).'],
    ["Open work order ST-S13-2's Finance tab.", 'Click "Create Invoice".', "In QuickBooks, open the invoice with that number."],
    ["The estimate shows tax $12.00 and total $112.00.", "The invoice is created with tax $12.00 and total $112.00.",
     ["Its tax amount is $12.00 and its total $112.00, the same as ShopView's.", 'Its tax code is the one "ST-S13-2 HST" is matched to; the US shipping address did not change it.']], S13 % "R3")
canada(10005763, "In Canada a credit memo reaches QuickBooks with its invoice's Ship To", W,
    ['Have a customer created for this test, "ST-S13-3 Shop", with a saved Ship To address "ST-S13-3 Yard" at 1303 Ellis Street, Kelowna, British Columbia V1Y 8F3, Canada.',
     'Have a work order for "ST-S13-3 Shop" created for this test with Ship To "ST-S13-3 Yard", invoiced and sent to QuickBooks, with one part that can be credited (work order ST-S13-3).'],
    ["Open work order ST-S13-3's Finance tab.", "Issue a credit for the part from the invoice's menu, as a credit memo.", "In QuickBooks, open the credit memo with that number."],
    ["The invoice shows.", "The credit memo is created; note its number, tax and total.",
     ['Its shipping address reads "1303 Ellis Street", "Kelowna", "British Columbia", "V1Y 8F3" and Canada.', "Its tax and total equal the ones noted in step 2."]], R2)
canada(10005764, "In Canada a part sale credit reaches QuickBooks with its Ship To", PS,
    ['Have a customer created for this test, "ST-S13-4 Shop", with a saved Ship To address "ST-S13-4 Drop Ship Location" at 422 Macaw Avenue, Vancouver, British Columbia V5K 8F4, Canada.',
     'Have a part sale for "ST-S13-4 Shop" created for this test with Ship To "ST-S13-4 Drop Ship Location", invoiced and sent to QuickBooks, with one part that can be credited (part sale ST-S13-4).'],
    ["Open part sale ST-S13-4's Finance tab.", "Issue a credit for the part, as a credit memo.", "In QuickBooks, open the credit memo with that number."],
    ["The invoice shows.", "The credit is created; note its number.", 'Its shipping address reads "422 Macaw Avenue", "Vancouver", "British Columbia", "V5K 8F4" and Canada.'], R2)

def refund(n, addr, reads, cheque):
    return dict(steps_l=[f"Open work order {n}'s Finance tab.", "Issue a credit for the part from the invoice's menu, with the outcome \"Issue Refund\" and payment method \"Cash\".",
                         "In QuickBooks, open the credit memo with that number.", f"In QuickBooks, open that customer's {cheque} for the refund."],
                results=["The invoice shows as paid.", "The credit is created and refunded; note its number.", reads,
                         [f"The {cheque} is for the credit's total.", "It shows no Ship To address, as a refund does before Ship To."]])
rf = refund("ST-S13-5", None, 'Its shipping address reads "1305 Ellis Street", "Kelowna", "British Columbia", "V1Y 8F5" and Canada, its invoice\'s Ship To.', "cheque")
change(10005765, title="In Canada the refund of a credit sends no Ship To address of its own",
    pre_l=[QSIGN % W, CA_LOC, 'Have a customer created for this test, "ST-S13-5 Shop", with a saved Ship To address "ST-S13-5 Yard" at 1305 Ellis Street, Kelowna, British Columbia V1Y 8F5, Canada.',
           'Have a work order for "ST-S13-5 Shop" created for this test with Ship To "ST-S13-5 Yard", invoiced, paid and sent to QuickBooks, with one part that can be credited (work order ST-S13-5).'],
    why='The old case asked for a "refund receipt" with the credit\'s number. For a new credit the app no longer sends one: QuickBooks gets the credit memo and a cheque for the refund (seen on staging today, credit CM-4926). A tester would have found nothing to open.',
    driving_line=R2, **rf)
canada(10005766, "In Canada an invoice with This customer sends no shipping address", W,
    ['Have a customer created for this test, "ST-S13-6 Shop", linked to a QuickBooks customer that has no shipping address of its own.',
     'Have a work order for "ST-S13-6 Shop" created for this test with Ship To "This customer", Complete and ready to invoice (work order ST-S13-6).'],
    ["Open work order ST-S13-6's Finance tab.", 'Click "Create Invoice".', "In QuickBooks, open the invoice with that number."],
    [FIN, "The invoice is created; note its number and total.", ["Its shipping address is empty.", "Its total equals the ShopView total noted in step 2, so the invoice did sync."]], S13 % "N1")
canada(10005770, "In Canada a part sale invoice reaches QuickBooks with its Ship To", PS,
    ['Have a customer created for this test, "ST-S13-10 Shop", with a saved Ship To address "ST-S13-10 Drop Ship Location" at 422 Macaw Avenue, Vancouver, British Columbia V5K 9F1, Canada.',
     'Have a part sale for "ST-S13-10 Shop" created for this test with Ship To "ST-S13-10 Drop Ship Location", ready to invoice (part sale ST-S13-10).'],
    ["Open part sale ST-S13-10's Finance tab.", "Invoice part sale ST-S13-10.", "In QuickBooks, open the invoice with that number."],
    ["The part sale is ready to invoice.", "The invoice is created; note its number.", 'Its shipping address reads "422 Macaw Avenue", "Vancouver", "British Columbia", "V5K 9F1" and Canada.'], R1)

# ---- United States: the two Automated Sales Tax cases get a real place, and the rest get US versions
for cid, n, a, title, last, line, extra in (
    (10005767, "ST-S13-7", C1, "In the US QuickBooks keeps ShopView's tax total and only splits it", "Its tax total is $12.00, ShopView's tax; QuickBooks only splits it across the tax agencies of the shipping address.", R4, "a state where that QuickBooks company collects tax"),
    (10005768, "ST-S13-8", C2, "In a US state with no tax collected the total stays, as Out of scope", 'Its tax total is still $12.00, filed under QuickBooks\' "Out of scope" tax agency.', R5, "a state where that QuickBooks company does not collect tax")):
    change(cid, title=title, pre_l=[QSIGN % W, US_LOC, AST, LOC5, ustax(n), usshop(n, a, n + " Tax"),
        f'{a["state"]} is {extra}: its Sales Tax page {"lists" if a is C1 else "does not list"} {a["state"]}.', wo(n, "Complete and ready to invoice")],
        steps_l=[f"Open work order {n}'s Finance tab.", 'Click "Create Invoice".', "In QuickBooks, open the invoice with that number."],
        results=["The estimate shows tax $12.00 and total $112.00.", "The invoice is created; note its number.", [last, "Its total is $112.00, the same as ShopView's."]],
        why="Names the US and gives a real address, so a tester does not have to find a state alone.", driving_line=line)

def us(key, title, area, refs, rest, steps_l, results, line):
    new(key, title=title, refs=refs, section=QBS, pre_l=[QSIGN % area, US_LOC] + rest, steps_l=steps_l, results=results, why=WHY_US, driving_line=line)
CR = 'invoiced and sent to QuickBooks, with that part free to be credited'
def psale(n, st): return f'Have a part sale for "{n} Shop" created for this test with Ship To "{n} Yard", {st} (part sale {n}).'
K = lambda i: dict(C1, street=f'{int(C1["street"].split(" ")[0]) + i} {C1["street"].split(" ", 1)[1]}')
a = K(1); us("V35-US1", "In the US an invoice reaches QuickBooks with its Ship To address", W, "SV-13639 (S13-R1)", [usshop("ST-US1", a), wo("ST-US1", "Complete and ready to invoice")],
    ["Open work order ST-US1's Finance tab.", 'Click "Create Invoice".', "In QuickBooks, open the invoice with that number."],
    [FIN, "The invoice is created; note its number, tax and total.", [usaddr(a), "Its tax and total equal the ones noted in step 2."]], R1)
a = K(2); us("V35-US2", "In the US a credit memo reaches QuickBooks with its Ship To and tax", W, "SV-13639 (S13-R2 S13-R3)", [LOC5, ustax("ST-US2"), usshop("ST-US2", a, "ST-US2 Tax"), wo("ST-US2", CR)],
    ["Open work order ST-US2's Finance tab.", "Issue a credit for the part from the invoice's menu, as a credit memo.", "In QuickBooks, open the credit memo with that number."],
    ["The invoice shows tax $12.00 and total $112.00.", "The credit memo is created for $112.00; note its number.", [usaddr(a), "Its tax is $12.00 and its total $112.00, the same as ShopView's."]], R2)
a = K(3); us("V35-US3", "In the US a part sale credit reaches QuickBooks with its Ship To", PS, "SV-13639 (S13-R2)", [usshop("ST-US3", a), psale("ST-US3", "invoiced and sent to QuickBooks, with one part that can be credited")],
    ["Open part sale ST-US3's Finance tab.", "Issue a credit for the part, as a credit memo.", "In QuickBooks, open the credit memo with that number."],
    ["The invoice shows.", "The credit is created; note its number and total.", [usaddr(a), "Its total equals the one noted in step 2."]], R2)
a = K(4); rf = refund("ST-US4", None, usaddr(a), "check")
us("V35-US4", "In the US the refund of a credit sends no Ship To address of its own", W, "SV-13639 (S13-R2)", [usshop("ST-US4", a), wo("ST-US4", "invoiced, paid and sent to QuickBooks, with that part free to be credited")], rf["steps_l"], rf["results"], R2)
a = K(5); us("V35-US5", "In the US an invoice with This customer keeps ShopView's tax total", W, "SV-13639 (S13-N1 S13-R4)",
    [AST, LOC5, f'Have a customer created for this test, "ST-US5 Shop", with its own address {a["street"]}, {a["city"]}, {a["state"]} {a["zip"]}, United States, Taxes on "Default Tax Settings", linked to a QuickBooks customer that has no shipping address of its own.',
     wo("ST-US5", "Complete and ready to invoice", "This customer")],
    ["Open work order ST-US5's Finance tab.", 'Click "Create Invoice".', "In QuickBooks, open the invoice with that number."],
    ["The estimate shows tax $5.00 and total $105.00.", "The invoice is created; note its number.",
     ["Its shipping address is empty.", "Its tax total is $5.00, ShopView's tax; QuickBooks only splits it across the tax agencies of the customer's address.", "Its total is $105.00, the same as ShopView's."]], R4)
a = K(6); us("V35-US6", "In the US a part sale invoice reaches QuickBooks with its Ship To", PS, "SV-13639 (S13-R1)", [usshop("ST-US6", a), psale("ST-US6", "ready to invoice")],
    ["Open part sale ST-US6's Finance tab.", "Invoice part sale ST-US6.", "In QuickBooks, open the invoice with that number."],
    ["The part sale is ready to invoice.", "The invoice is created; note its number, tax and total.", [usaddr(a), "Its tax and total equal the ones noted in step 2."]], R1)
us("V35-US7", "In the US a Ship To in Canada keeps its address and ShopView's tax total", W, "SV-13639 (S13-R1 S13-R3 S13-R4)",
    [AST, LOC5, ustax("ST-US7"), 'Have a customer created for this test, "ST-US7 Shop", with a saved Ship To address "ST-US7 Yard" at 1307 Ellis Street, Kelowna, British Columbia V1Y 8G7, Canada, with Taxes "ST-US7 Tax".', wo("ST-US7", "Complete and ready to invoice")],
    ["Open work order ST-US7's Finance tab.", 'Click "Create Invoice".', "In QuickBooks, open the invoice with that number."],
    ["The estimate shows tax $12.00 and total $112.00.", "The invoice is created; note its number.",
     ['Its shipping address reads "1307 Ellis Street", "Kelowna", "British Columbia" (the full name), "V1Y 8G7" and Canada.', "Its tax total is $12.00 and its total $112.00, the same as ShopView's."]], R1)
