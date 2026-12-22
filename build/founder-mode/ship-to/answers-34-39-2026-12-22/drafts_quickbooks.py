# QuickBooks in Canada AND the United States (QA lead, 22 Dec 2026: "make sure that the tests work well with both US and Canada").
# Why two sets: today's app sends tax to QuickBooks one way for a US company and another way for every other country
# (shopview 9bacf397, InvoiceEntityMap.php:89-92 and CreditMemoEntityMap.php:172-199), so a Canadian pass proves nothing about the US.
# Expected results: PRD v36 Story 13. The US addresses below come from qb1-us-location-2026-12-22/SETUP.md (states where QA 1 US does and does not collect).
import json as _j
US = _j.load(open(os.path.join(HERE, "us-addresses.json")))
QBS = "Ship To / QuickBooks sync"
QSIGN = SIGN + "'Customers → View', '%s → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'."
CA_LOC = "Work at a location in Canada that is connected to a Canadian QuickBooks Online company you can open in a second tab."
US_LOC = "Work at a location in the United States that is connected to a US QuickBooks Online company you can open in a second tab."
AST = "That QuickBooks company has Automated Sales Tax on: its Sales Tax page shows no set-up steps left to do."
S13 = PRD + ' S13-%s'
def ustax(n): return f'Have a tax created for this test, "{n} Tax" at 12%, with Tax Labor, Tax Parts and Tax Shop Supplies all on, matched to a tax on Administration → QuickBooks → Taxes.'
def usshop(n, a, tax=None, l2=""): return f'Have a customer created for this test, "{n} Shop", with a saved Ship To address "{n} Yard" at {a["street"]}, {l2 and f'Address 2 "{l2}", '}{a["city"]}, {a["state"]} {a["zip"]}, United States' + (f', with Taxes "{tax}".' if tax else '.')
def usaddr(a, l2=""): return f'Its "Ship to" box reads "{a["street"]}", then {l2 and f'"{l2}", then '}"{a["city"]}, {a["state"]} {a["zip"]} USA", with the state\'s full name.'
# Seen in QuickBooks 22 Dec 2026 (qb1-us-location-2026-12-22/SETUP.md section 9): the invoice shows the address at once ("Shipping to" in Canada, "Ship to" in the US);
# a Canadian address never prints its country (the billing address, sent with its country today, does not either); a credit memo never shows a shipping address,
# although QuickBooks stores it, so that part is V35-16 (Canada) and V35-17 (US) for a developer or automated check.
def caaddr(*lines): return 'Its "Shipping to" box reads ' + ", ".join(f'"{x}"' for x in lines) + ", with the province's full name. QuickBooks does not print the country of a Canadian address."
NOCM = "QuickBooks does not show a shipping address on a credit memo, so this test checks only its amounts."
def credit(doc, kind, tab="Finance tab"):
    ps = kind == "part sale"
    return ([f"Open {kind} {doc}'s {tab}.", "Click \"Issue Credit\" in the " + ("part sale's" if ps else "invoice's") + " ⋮ menu.", 'Choose "Issue Store Credit" with the whole part returned.', f'Type the reason "{doc} part returned".', 'Click "Issue Credit".',
             "In QuickBooks, open the credit memo with that number."])
def credres(first, amounts, last): return [first, 'The "Issue Credit" window opens.', amounts, "The reason shows.", "The credit is created; note its number.", last]
RPT = 'In QuickBooks, type "Sales tax liability" in the search box at the top and open the "Sales Tax Liability Report" for this year to date.'
QUIET = "Nobody else may send invoices to that QuickBooks company during this test: it compares a report before and after one invoice."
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
     [caaddr("1301 Ellis Street", "Gate 3", "Kelowna British Columbia", "V1Y 8F1"), "Its tax and total equal the ones noted in step 2."]], R1)
canada(10005762, "In Canada QuickBooks gets ShopView's own tax whatever the Ship To", W,
    [LOC5, 'Have a tax created for this test, "ST-S13-2 HST" at 12%, with Tax Labor, Tax Parts and Tax Shop Supplies all on, matched to a 12% tax on Administration → QuickBooks → Taxes.',
     'Have a customer created for this test, "ST-S13-2 Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-S13-2 Spokane Yard" at 1302 Division Street, Spokane, Washington 99202, United States, with Taxes "ST-S13-2 HST".',
     f'Have a work order for "ST-S13-2 Shop" created for this test {ONE}, Ship To "ST-S13-2 Spokane Yard", Complete and ready to invoice (work order ST-S13-2).'],
    ["Open work order ST-S13-2's Finance tab.", 'Click "Create Invoice".', "In QuickBooks, open the invoice with that number."],
    ["The estimate shows tax $12.00 and total $112.00.", "The invoice is created with tax $12.00 and total $112.00.",
     ["Its tax amount is $12.00 and its total $112.00, the same as ShopView's.", 'Its tax code is the one "ST-S13-2 HST" is matched to; the US shipping address did not change it.']], S13 % "R3")
WHY_CM = "Names the country. The shipping address moves to its own check for a developer or automation, because QuickBooks never shows it on a credit memo: a tester would have marked this test Failed for something that did arrive."
canada(10005763, "In Canada a credit for an invoice with a Ship To reaches QuickBooks", W,
    [LOC5, 'Have a customer created for this test, "ST-S13-3 Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-S13-3 Yard" at 1303 Ellis Street, Kelowna, British Columbia V1Y 8F3, Canada.',
     f'Have a work order for "ST-S13-3 Shop" created for this test {ONE}, whose Ship To is "ST-S13-3 Yard", invoiced and sent to QuickBooks (work order ST-S13-3).', NOCM],
    credit("ST-S13-3", "work order"), credres("The invoice shows tax $5.00 and total $105.00.", "The window shows total $105.00.", "Its tax is $5.00 and its total $105.00, the same as ShopView's."), R2, why=WHY_CM)
canada(10005764, "In Canada a part sale credit with a Ship To reaches QuickBooks", PS,
    [LOC5, 'Have a customer created for this test, "ST-S13-4 Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-S13-4 Drop Ship Location" at 422 Macaw Avenue, Vancouver, British Columbia V5K 8F4, Canada.',
     'Have a part sale for "ST-S13-4 Shop" created for this test with one part sold at $100.00, whose Ship To is "ST-S13-4 Drop Ship Location", invoiced and sent to QuickBooks (part sale ST-S13-4).', NOCM],
    credit("ST-S13-4", "part sale"), credres("The part sale shows tax $5.00 and total $105.00.", "The window shows total $105.00.", "Its tax is $5.00 and its total $105.00, the same as ShopView's."), R2, why=WHY_CM)

def refund(n, cheque):
    return dict(steps_l=[f"Open work order {n}'s Finance tab.", 'Click "Issue Credit" in the invoice\'s ⋮ menu.', 'Choose "Issue Refund" with the whole part returned.', 'Choose the payment method "Cash".', f'Type the reason "{n} part returned".', 'Click "Issue Credit".',
                         "In QuickBooks, open the credit memo with that number.", f"In QuickBooks, open that customer's {cheque} for the refund."],
                results=["The invoice shows as paid.", 'The "Issue Credit" window opens.', "The window shows the credit's total; note it.", '"Cash" is selected.', "The reason shows.", "The credit is created and refunded; note its number.",
                         "Its total equals the one noted in step 3.",
                         [f"The {cheque} is for the total noted in step 3.", "It shows no Ship To address, as a refund does before Ship To."]])
rf = refund("ST-S13-5", "cheque")
change(10005765, title="In Canada the refund of a credit sends no Ship To address of its own",
    pre_l=[QSIGN % W, CA_LOC, 'Have a customer created for this test, "ST-S13-5 Shop", with a saved Ship To address "ST-S13-5 Yard" at 1305 Ellis Street, Kelowna, British Columbia V1Y 8F5, Canada.',
           'Have a work order for "ST-S13-5 Shop" created for this test with Ship To "ST-S13-5 Yard", invoiced, paid and sent to QuickBooks, with one part that can be credited (work order ST-S13-5).', NOCM],
    why='The old case asked for a "refund receipt" with the credit\'s number. For a new credit the app no longer sends one: QuickBooks gets the credit memo and a cheque for the refund (seen on staging today, credit CM-4926). A tester would have found nothing to open.',
    driving_line=R2, **rf)
canada(10005766, "In Canada an invoice with This customer sends no shipping address", W,
    ['Have a customer created for this test, "ST-S13-6 Shop", linked to a QuickBooks customer that has no shipping address of its own.',
     'Have a work order for "ST-S13-6 Shop" created for this test with Ship To "This customer", Complete and ready to invoice (work order ST-S13-6).'],
    ["Open work order ST-S13-6's Finance tab.", 'Click "Create Invoice".', "In QuickBooks, open the invoice with that number."],
    [FIN, "The invoice is created; note its number and total.", ['Its "Shipping to" box is empty.', "Its total equals the ShopView total noted in step 2, so the invoice did sync."]], S13 % "N1")
canada(10005770, "In Canada a part sale invoice reaches QuickBooks with its Ship To", PS,
    ['Have a customer created for this test, "ST-S13-10 Shop", with a saved Ship To address "ST-S13-10 Drop Ship Location" at 422 Macaw Avenue, Vancouver, British Columbia V5K 9F1, Canada.',
     'Have a part sale for "ST-S13-10 Shop" created for this test with Ship To "ST-S13-10 Drop Ship Location", ready to invoice (part sale ST-S13-10).'],
    ["Open part sale ST-S13-10's Finance tab.", "Invoice part sale ST-S13-10.", "In QuickBooks, open the invoice with that number."],
    ["The part sale is ready to invoice.", "The invoice is created; note its number.", caaddr("422 Macaw Avenue", "Vancouver British Columbia", "V5K 9F1")], R1)

# ---- United States: the two Automated Sales Tax cases get a real place, and the rest get US versions
STATES = "The report opens; note the total for each state's tax agency."
for cid, n, a, title, last, line, extra in (
    (10005767, "ST-S13-7", C1, "In the US QuickBooks keeps ShopView's tax total and only splits it", f"The total for {C1['state']}'s tax agency is $12.00 more than in step 1, and every other agency's total is unchanged: QuickBooks only splits ShopView's tax across the agencies of the shipping address.", R4, "a state where that QuickBooks company collects tax"),
    (10005768, "ST-S13-8", C2, "In a US state with no tax collected ShopView's tax total stays", "Every state agency's total is the one noted in step 1: the $12.00 is not filed under any state where the company collects tax.", R5, "a state where that QuickBooks company does not collect tax")):
    change(cid, title=title, pre_l=[QSIGN % W, US_LOC, AST, LOC5, ustax(n), usshop(n, a, n + " Tax"),
        f'{a["state"]} is {extra}: its Sales Tax page {"lists" if a is C1 else "does not list"} {a["state"]}.', wo(n, "Complete and ready to invoice"), QUIET],
        steps_l=[RPT, f"In ShopView, open work order {n}'s Finance tab.", 'Click "Create Invoice".', "In QuickBooks, open the invoice with that number.", 'Open the "Sales Tax Liability Report" again for this year to date.'],
        results=[STATES, "The estimate shows tax $12.00 and total $112.00.", "The invoice is created; note its number.", "Its sales tax is $12.00 and its total $112.00, the same as ShopView's.", last],
        why="Names the US, gives a real address, and says which QuickBooks report shows the tax agencies: the invoice itself never shows them.", driving_line=line)

def us(key, title, area, refs, rest, steps_l, results, line):
    new(key, title=title, refs=refs, section=QBS, pre_l=[QSIGN % area, US_LOC] + rest, steps_l=steps_l, results=results, why=WHY_US, driving_line=line)
CR = 'invoiced and sent to QuickBooks, with that part free to be credited'
def psale(n, st): return f'Have a part sale for "{n} Shop" created for this test with Ship To "{n} Yard", {st} (part sale {n}).'
K = lambda i: dict(C1, street=f'{int(C1["street"].split(" ")[0]) + i} {C1["street"].split(" ", 1)[1]}')
a = K(1); us("V35-US1", "In the US an invoice reaches QuickBooks with its Ship To address", W, "SV-13639 (S13-R1)", [usshop("ST-US1", a, l2="Suite 300"), wo("ST-US1", "Complete and ready to invoice")],
    ["Open work order ST-US1's Finance tab.", 'Click "Create Invoice".', "In QuickBooks, open the invoice with that number."],
    [FIN, "The invoice is created; note its number, tax and total.", [usaddr(a, "Suite 300"), "Its tax and total equal the ones noted in step 2."]], R1)
a = K(2); us("V35-US2", "In the US a credit for an invoice with a Ship To reaches QuickBooks", W, "SV-13639 (S13-R2 S13-R3)", [LOC5, ustax("ST-US2"), usshop("ST-US2", a, "ST-US2 Tax"), wo("ST-US2", CR), NOCM],
    credit("ST-US2", "work order"), credres("The invoice shows tax $12.00 and total $112.00.", "The window shows total $112.00.", "Its tax is $12.00 and its total $112.00, the same as ShopView's."), R2)
a = K(3); us("V35-US3", "In the US a part sale credit with a Ship To reaches QuickBooks", PS, "SV-13639 (S13-R2)", [usshop("ST-US3", a), psale("ST-US3", "invoiced and sent to QuickBooks, with one part that can be credited"), NOCM],
    credit("ST-US3", "part sale"), credres("The invoice shows.", "The window shows the credit's total; note it.", "Its total equals the one noted in step 3."), R2)
a = K(4); rf = refund("ST-US4", "check")
us("V35-US4", "In the US the refund of a credit sends no Ship To address of its own", W, "SV-13639 (S13-R2)", [usshop("ST-US4", a), wo("ST-US4", "invoiced, paid and sent to QuickBooks, with that part free to be credited"), NOCM + ' If QuickBooks also lists a $0.00 credit memo whose number ends in "TX1", leave it: it is a tax adjustment.'], rf["steps_l"], rf["results"], R2)
a = K(5); us("V35-US5", "In the US an invoice with This customer keeps ShopView's tax total", W, "SV-13639 (S13-N1 S13-R4)",
    [AST, LOC5, f'Have a customer created for this test, "ST-US5 Shop", with its own address {a["street"]}, {a["city"]}, {a["state"]} {a["zip"]}, United States, Taxes on "Default Tax Settings", linked to a QuickBooks customer that has no shipping address of its own.',
     wo("ST-US5", "Complete and ready to invoice", "This customer"), QUIET],
    [RPT, "In ShopView, open work order ST-US5's Finance tab.", 'Click "Create Invoice".', "In QuickBooks, open the invoice with that number.", 'Open the "Sales Tax Liability Report" again for this year to date.'],
    [STATES, "The estimate shows tax $5.00 and total $105.00.", "The invoice is created; note its number.",
     ['It shows no "Ship to" address.', "Its sales tax is $5.00 and its total $105.00, the same as ShopView's."],
     f"The total for {a['state']}'s tax agency is $5.00 more than in step 1, and every other agency's total is unchanged: QuickBooks splits ShopView's tax across the agencies of the customer's address."], R4)
a = K(6); us("V35-US6", "In the US a part sale invoice reaches QuickBooks with its Ship To", PS, "SV-13639 (S13-R1)", [usshop("ST-US6", a), psale("ST-US6", "ready to invoice")],
    ["Open part sale ST-US6's Finance tab.", "Invoice part sale ST-US6.", "In QuickBooks, open the invoice with that number."],
    ["The part sale is ready to invoice.", "The invoice is created; note its number, tax and total.", [usaddr(a), "Its tax and total equal the ones noted in step 2."]], R1)
us("V35-US7", "In the US a Ship To in Canada keeps its address and ShopView's tax total", W, "SV-13639 (S13-R1 S13-R3 S13-R4)",
    [AST, LOC5, ustax("ST-US7"), 'Have a customer created for this test, "ST-US7 Shop", with a saved Ship To address "ST-US7 Yard" at 1307 Ellis Street, Kelowna, British Columbia V1Y 8G7, Canada, with Taxes "ST-US7 Tax".', wo("ST-US7", "Complete and ready to invoice")],
    ["Open work order ST-US7's Finance tab.", 'Click "Create Invoice".', "In QuickBooks, open the invoice with that number."],
    ["The estimate shows tax $12.00 and total $112.00.", "The invoice is created; note its number.",
     ['Its "Ship to" box reads "1307 Ellis Street", "Kelowna", "British Columbia" (the full name), "V1Y 8G7" and Canada.', "Its sales tax is $12.00 and its total $112.00, the same as ShopView's."]], R1)

# ---- The credit memo's stored address: not on any QuickBooks screen (print, form gear, Shipping setting and report columns tried 22 Dec 2026)
def cmaddr(key, country, loc, i, town, st, zipc, cc):
    sh, w, q = f"ST-{key} Shop", f"ST-{key}-1", f"ST-{key}-2"
    new(key, title=f"In {country} QuickBooks stores the invoice's Ship To on its credit memos", refs="SV-13639 (S13-R2)", section=NR,
        pre_l=[SIGN + "'Customers → View', 'Work orders → Create & Edit', 'Part sales → Create & Edit', " + P_INV + ".", loc,
               f'Have a customer created for this test, "{sh}", with a saved Ship To address "ST-{key} Yard" at {i}, Address 2 "Unit 5", {town}, {st} {zipc}, {cc}.',
               f'Have a work order {ONE}, and a part sale with one part sold at $100.00, both for "{sh}", created for this test with Ship To "ST-{key} Yard", invoiced and sent to QuickBooks (work order {w}, part sale {q}).',
               "QuickBooks keeps a credit memo's shipping address but shows it on no screen, so a manual tester cannot see it. A developer or an automated check reads the credit memo's own data."],
        steps_l=[f"Issue a store credit for the whole part of work order {w}.", f"Issue a store credit for the whole part of part sale {q}.", "Read the shipping address QuickBooks stores on each of the two credit memos."],
        results=["The credit reaches QuickBooks as a credit memo.", "The credit reaches QuickBooks as a credit memo.",
                 f'Both hold their invoice\'s Ship To: street "{i}", Address 2 "Unit 5", city "{town}", "{st}" by full name, "{zipc}" and the country {cc}.'],
        auto="AUTOMATION: HOLD - QuickBooks shows this address on no screen; developer or automated check",
        why="Keeps the PRD rule that a credit memo carries its invoice's Ship To, now that the manual tests check only what a tester can see.", driving_line=R2)
cmaddr("V35-16", "Canada", CA_LOC, "1316 Ellis Street", "Kelowna", "British Columbia", "V1Y 8F6", "Canada")
a = K(8); cmaddr("V35-17", "the US", US_LOC, a["street"], a["city"], a["state"], a["zip"], "United States")
