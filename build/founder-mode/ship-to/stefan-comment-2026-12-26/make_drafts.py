"""Ship To: new tests for the gaps in Stefan Mitrovic's test list (SV-13430 comment 84906, 26 Dec 2026). Expected results from PRD v42. No existing test is changed."""
import json, os, html as H
HERE = os.path.dirname(os.path.abspath(__file__))
AUTO = "AUTOMATION: Not available on Build to test Yet - Not yet checked against a build"
e = lambda s: H.escape(s, quote=False).replace("'", "&#039;").replace('"', "&#34;")
ul = lambda i: "<ul>" + "".join(f"<li>{e(x)}</li>" for x in i) + "</ul>"
ol = lambda i: "<ol>" + "".join(f"<li>{e(x)}</li>" for x in i) + "</ol>"
exp = lambda rs: "".join(f"<p><strong>Step {n}:</strong></p>" + ul([r] if isinstance(r, str) else r) for n, r in enumerate(rs, 1)) + f"<p></p><p>{e(AUTO)}</p>"
D = {}
def new(k, title, refs, sec, pre, sr, point, source):
    assert len(title) <= 80 and ";" not in title, (k, len(title))
    D[k] = dict(kind="NEW", title=title, refs=refs, section_id=sec, preconditions=ul(pre), steps=ol([s for s, _ in sr]), expected=exp([r for _, r in sr]), point=point, source="PRD v42 " + source)
ADDR, TAXA, CARDS, ASSET, START, DOCTAX, EDITD, QB = 10000173, 10000174, 10000175, 10000177, 10000178, 10000179, 10000180, 10000183
ROLE = lambda *r: "Sign in as a user whose role has " + ", ".join(f"'{x}'" for x in r[:-1]) + f" and '{r[-1]}'."
V, CE, WOE, PSE, IV, IE, FD = 'Customers → View', 'Customers → Create & Edit', 'Work orders → Create & Edit', 'Part sales → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit', 'See Financial Data'
MONEYWO, MONEYPS = ROLE(V, WOE, IV, IE, FD), ROLE(V, PSE, IV, IE, FD)
LOC = "Work at a location whose own tax rate is 5%; below it is called the location's tax."
US = "Work at a location in the United States that is connected to a US QuickBooks Online company you can open in a second tab."
CA = "Work at a location in Canada that is connected to a Canadian QuickBooks Online company you can open in a second tab."
AST = 'That QuickBooks company has Automated Sales Tax on: its Sales Tax page opens on "Overview" with the sales tax due (a "Fix now" message about missing agency information may show there).'
ON = "with Tax Labor, Tax Parts and Tax Shop Supplies all on"
PARTWO = "with one line carrying one part sold at $100.00, and no labor, fees or shop supplies"
QUICK = 'This test needs quick hands: do the step marked "straight away" without pausing, within about a second.'
FINWO = lambda w: f"Open work order {w}'s Finance tab (type its number in the search box at the top of the page and click its row in the results, then click the Finance tab)."
FINPS = lambda w: f"Open part sale {w}'s Finance tab (Parts in the top menu, then Part Sales in the left menu; clear the Status filter if it is not listed; click it, then the Finance tab)."
OPENWO = lambda w: f"Open work order {w} (type its number in the search box at the top of the page and click its row in the results)."
OPENPS = lambda w: f"Open part sale {w} (Parts in the top menu, then Part Sales in the left menu; clear the Status filter if it is not listed)."
CARD = "Look at the Customer card at the left of the page (on a computer it is already open)."
CUST = lambda n: f'Open the customer page of "{n}" (Customers in the top menu, then click the name; type it in Search if it is not listed).'
EDITC = 'Click the edit icon at the top right of the customer card (the "Edit Customer" window opens).'
SHIPF = 'Click the "Ship To" field.'
PAY = 'Click "Create Invoice"; in the "New Customer Payment" window that opens, pick "Cash" in Payment Method and click "Make Payment" (closing that window with its X removes the invoice).'
REV = 'Click the three dots beside "New Payment" on the Finance tab, then "Reverse", then "Reverse" in the Warning window.'
PRINT = 'Click the print icon ("Print") on the Finance tab; the PDF opens in a new tab.'
INQB = 'In QuickBooks, open the credit memo with that number: ShopView shows it on the customer\'s Invoices tab as "CM…-" and some digits. Type only the digits after the dash in QuickBooks\' search box and click the Credit Memo row with your customer\'s name.'
def credit(n, opener, first, total, last):
    return [(opener, first), ('Click the three dots beside "New Payment" on the Finance tab, then "Issue Credit".', 'The "Issue Credit" window opens.'),
            ('Keep the part ticked with its whole quantity and pick "Issue Store Credit" under Outcome.', f"The window shows total {total}."),
            (f'Type "{n} part returned" in Reason.', "The reason shows."), ('Click "Issue Credit".', "The credit is created; note its number."), (INQB, last)]

# ---- 1 QuickBooks
n = "ST-SM-1"
new("SM-1", "In the US a $0 tax credit with a Ship To gets no tax in QuickBooks", "SV-13639 (S13-R2 S13-R3 S13-R4)", QB,
    [MONEYWO, US, AST, f'Have a tax created for this test, "{n} Zero" at 0%, {ON}, matched to QuickBooks\' automatic tax, "TAX", under "ShopView Taxes" on Settings → QuickBooks.',
     f'Have a customer created for this test, "{n} Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "{n} Yard" at 11 Frank H Ogawa Plaza, Oakland, California 94612, United States (a state where that QuickBooks company collects tax), with Taxes "{n} Zero".',
     f'Have a work order for "{n} Shop" created for this test {PARTWO}, whose Ship To is "{n} Yard", invoiced and sent to QuickBooks, with that part free to be credited (work order {n}).',
     "QuickBooks does not show a shipping address on a credit memo, so this test checks only its amounts."],
    credit(n, FINWO(n), "The invoice shows tax $0.00 and total $100.00.", "$100.00", ["Its sales tax is $0.00: QuickBooks added no tax of its own.", "Its total is $100.00, the same as ShopView's."]), "1b", "S13-R2, S13-R3, S13-R4")
n = "ST-SM-2"
new("SM-2", "In the US a $0 tax part sale credit with a Ship To gets no QuickBooks tax", "SV-13639 (S13-R2 S13-R3 S13-R4)", QB,
    [MONEYPS, US, AST, f'Have a tax created for this test, "{n} Zero" at 0%, {ON}, matched to QuickBooks\' automatic tax, "TAX", under "ShopView Taxes" on Settings → QuickBooks.',
     f'Have a customer created for this test, "{n} Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "{n} Yard" at 12 Frank H Ogawa Plaza, Oakland, California 94612, United States (a state where that QuickBooks company collects tax), with Taxes "{n} Zero".',
     f'Have a part sale for "{n} Shop" created for this test with one part sold at $100.00, no fees or discounts, whose Ship To is "{n} Yard", invoiced and sent to QuickBooks (part sale {n}).',
     "QuickBooks does not show a shipping address on a credit memo, so this test checks only its amounts."],
    credit(n, FINPS(n), "The part sale shows tax $0.00 and total $100.00.", "$100.00", ["Its sales tax is $0.00: QuickBooks added no tax of its own.", "Its total is $100.00, the same as ShopView's."]), "1b", "S13-R2, S13-R3, S13-R4")
n = "ST-SM-3"
new("SM-3", "In Canada a $0 tax credit with a Ship To gets no tax in QuickBooks", "SV-13639 (S13-R2 S13-R3)", QB,
    [MONEYWO, CA, f'Have a tax created for this test, "{n} Zero" at 0%, {ON}, matched to a 0% tax of that QuickBooks company under "ShopView Taxes" on Settings → QuickBooks.',
     f'Have a customer created for this test, "{n} Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "{n} Yard" at 423 Macaw Avenue, Vancouver, British Columbia V5K 8F5, Canada, with Taxes "{n} Zero".',
     f'Have a work order for "{n} Shop" created for this test {PARTWO}, whose Ship To is "{n} Yard", invoiced and sent to QuickBooks, with that part free to be credited (work order {n}).',
     "QuickBooks does not show a shipping address on a credit memo, so this test checks only its amounts."],
    credit(n, FINWO(n), "The invoice shows tax $0.00 and total $100.00.", "$100.00", ["Its tax is $0.00.", "Its total is $100.00, the same as ShopView's."]), "1b (Canada side)", "S13-R2, S13-R3")
n = "ST-SM-4"
new("SM-4", "In the US a part sale credit without a Ship To keeps ShopView's tax", "SV-13639 (S13-R3 S13-R4 S13-N1)", QB,
    [MONEYPS, US, AST, f'Have a tax created for this test, "{n} Tax" at 12%, {ON}, matched to QuickBooks\' automatic tax, "TAX", under "ShopView Taxes" on Settings → QuickBooks. 12% is not a real sales tax rate there, so a tax QuickBooks worked out by itself would differ.',
     f'Have a customer created for this test, "{n} Shop", whose own address is 13 Frank H Ogawa Plaza, Oakland, California 94612, United States, with Taxes "{n} Tax" and no saved Ship To addresses.',
     f'Have a part sale for "{n} Shop" created for this test with one part sold at $100.00, no fees or discounts, whose Ship To reads "This customer", invoiced and sent to QuickBooks (part sale {n}).'],
    credit(n, FINPS(n), "The part sale shows tax $12.00 and total $112.00.", "$112.00", ["Its sales tax is $12.00, the same as ShopView's.", "Its total is $112.00, the same as ShopView's."]), "1c", "S13-R3, S13-R4, S13-N1")

# ---- 2 Customer and addresses
n = "ST-SM-5"
new("SM-5", "Change Customer to a default Ship To whose tax was deleted uses the usual tax", "SV-13634 (S8-R4 S8-N3), SV-13635 (S9-R3 S9-N5)", START,
    [MONEYWO, LOC, f'Have two taxes created for this test: "{n} HST" at 12% and "{n} Gone" at 9%.',
     f'Have two customers created for this test, both with Taxes on "Default Tax Settings": "{n} Old", with a saved Ship To address "{n} Old Yard" (5205 Harvey Avenue, Kelowna, British Columbia V1Y 5S5) with Taxes "{n} HST", and "{n} New", with a contact and a saved Ship To address "{n} New Yard" (6205 Harvey Avenue, Kelowna, British Columbia V1Y 6S5) with Taxes "{n} Gone", set as its default Ship To.',
     f'After both addresses are saved, delete the tax "{n} Gone" in Settings → Taxes (this needs the \'App Settings\' permission).',
     f'Have an Estimate work order for "{n} Old" created for this test {PARTWO}, whose Ship To is "{n} Old Yard" (work order {n}).'],
    [(FINWO(n), "The tax is $12.00 and the total is $112.00."), (CARD, f'The "Ship To" field reads "{n} Old Yard".'),
     ('Click "Change Customer" (the two arrows at the top right of the Customer card).', 'The "Change Customer" window opens.'), (f'Pick "{n} New" in the Customer field of the "Change Customer" window.', f'"{n} New" is picked.'),
     ('Click "Update Customer".', [f'The customer reads "{n} New" and the "Ship To" field reads "{n} New Yard".', 'No error message and no "Tax changed" toast shows.']),
     ("Click the Finance tab.", ["The tax is the location's tax at 5%: $5.00 on $100.00, total $105.00.", f'It is neither the deleted tax "{n} Gone" (9%) nor the earlier "{n} HST" (12%).'])], "2a", "S8-R4, S8-N3, S9-R3, S9-N5")
STG = "Use staging: Google address suggestions do not open on the QA sites."
n = "ST-SM-6"
new("SM-6", "Staging - Save clicked right after picking a Google address saves all of it", "SV-13629 (S3-R13 S3-N1)", ADDR,
    [ROLE(V, CE), STG, f'Have a customer created for this test, "{n} Shop", in Canada, with no saved Ship To addresses.', QUICK],
    [(CUST(n + " Shop"), "The customer page opens."), (EDITC, "The Edit Customer window opens."), (SHIPF, "The Ship To list opens."), ('Click "Add Address".', 'The "Add Address" window opens.'),
     (f'Type "{n} Yard" in Name.', f'Name shows "{n} Yard".'), ('Type "100 Queen Street West, Toronto" in Address 1.', "Address suggestions open under Address 1."),
     ("Pick the first suggestion in Toronto.", "The suggestion is picked."),
     ('Straight away, before the fields fill, click "Save" in the Add Address window.', ["The window closes once the address has loaded.", 'If the window stays open instead, nothing was saved yet: check that Address 1, City, State/Province and ZIP/Postal Code are all filled, then click "Save" again.']),
     (f'Click the "Ship To" field, then the edit icon of "{n} Yard".', ["Address 1 reads \"100 Queen Street West\" (Google may shorten the words), City \"Toronto\", State/Province \"Ontario\" and Country \"Canada\".", "ZIP/Postal Code is filled with a Toronto code (it starts with M5).", "No field is empty and Address 1 is not the text you typed with \"Toronto\" in it."])], "2b", "S3-R13, S3-N1")
n = "ST-SM-7"
new("SM-7", "Staging - Save right after a Google pick in Edit Address never mixes addresses", "SV-13629 (S3-R13)", ADDR,
    [ROLE(V, CE), STG, f'Have a customer created for this test, "{n} Shop", in Canada, with a saved Ship To address "{n} Yard" at 5307 Bernard Avenue, Kelowna, British Columbia V1Y 6S7, used by no work order or part sale.', QUICK],
    [(CUST(n + " Shop"), "The customer page opens."), (EDITC, "The Edit Customer window opens."), (SHIPF, "The Ship To list opens."),
     (f'Click the edit icon of "{n} Yard".', 'The "Edit Address" window opens with City "Kelowna", State/Province "British Columbia" and ZIP/Postal Code "V1Y 6S7".'),
     ('Replace Address 1 with "100 Queen Street West, Toronto".', "Address suggestions open under Address 1."), ("Pick the first suggestion in Toronto.", "The suggestion is picked."),
     ('Straight away, before the other fields change, click "Save" in the Edit Address window.', ["The window closes once the address has loaded.", 'If the window stays open instead, nothing was saved yet: check that City, State/Province and ZIP/Postal Code are Toronto\'s, then click "Save" again.']),
     ('Click "Save" in the Edit Customer window.', "The Edit Customer window closes."), (EDITC, "The Edit Customer window opens."),
     (f'Click the "Ship To" field, then the edit icon of "{n} Yard".', ['City reads "Toronto", State/Province "Ontario" and ZIP/Postal Code a Toronto code (it starts with M5).', 'The new street is never saved with "Kelowna", "British Columbia" or "V1Y 6S7".'])], "2b", "S3-R13")
n = "ST-SM-8"
new("SM-8", "Staging - A Quebec address picked from Google is saved with its province", "SV-13629 (S3-R7 S3-R13), SV-13631 (S5-R9)", ADDR,
    [ROLE(V, CE, WOE), STG, f'Have a customer created for this test, "{n} Shop", in Canada, with no saved Ship To addresses, whose own address is not in Quebec.', f'Have an Estimate work order for "{n} Shop" created for this test (work order {n}).'],
    [(OPENWO(n), f"Work order {n} opens."), (CARD, 'The "Ship To" field reads "This customer".'), (SHIPF, "The Ship To list opens."), ('Click "Add Address".', 'The "Add Address" window opens.'),
     (f'Type "{n} Yard" in Name.', f'Name shows "{n} Yard".'), ('Type "1 Place Ville Marie, Montreal" in Address 1.', "Address suggestions open under Address 1."),
     ("Pick the first suggestion in Montreal.", ['State/Province reads "Québec"; it is not empty and not another province.', "Address 1, City and ZIP/Postal Code are filled and Country reads \"Canada\"."]),
     ('Make sure "Save to this customer\'s Ship To addresses" is ticked.', "The box is ticked."), ('Click "Save".', [f'The window closes with no error and the "Ship To" field reads "{n} Yard".']),
     ("Reload the page.", f'The "Ship To" field still reads "{n} Yard".'), (f'Click the "Ship To" field, then the edit icon of "{n} Yard".', 'State/Province still reads "Québec".')], "2c", "S3-R7, S3-R13")
n = "ST-SM-9"
new("SM-9", "A Quebec address typed by hand is saved with its province", "SV-13629 (S3-R7 S3-R10), SV-13631 (S5-R9)", ADDR,
    [ROLE(V, CE, WOE), f'Have a customer created for this test, "{n} Shop", in Canada, with no saved Ship To addresses, whose own address is not in Quebec.', f'Have an Estimate work order for "{n} Shop" created for this test (work order {n}).'],
    [(OPENWO(n), f"Work order {n} opens."), (CARD, 'The "Ship To" field reads "This customer".'), (SHIPF, "The Ship To list opens."), ('Click "Add Address".', 'The "Add Address" window opens.'),
     (f'Type "{n} Yard" in Name.', f'Name shows "{n} Yard".'), ('Type "5309 Rue Saint-Denis" in Address 1.', 'Address 1 shows "5309 Rue Saint-Denis".'), ('Type "Laval" in City.', 'City shows "Laval".'),
     ('Type "Qu" in State/Province.', 'The list shows "Québec".'), ('Pick "Québec".', 'State/Province reads "Québec".'), ('Type "h7n5s9" in ZIP/Postal Code.', 'ZIP/Postal Code shows "h7n5s9".'),
     ('Make sure "Save to this customer\'s Ship To addresses" is ticked.', "The box is ticked."), ('Click "Save".', f'The window closes with no error and the "Ship To" field reads "{n} Yard".'), ("Reload the page.", f'The "Ship To" field still reads "{n} Yard".'),
     (f'Click the "Ship To" field, then the edit icon of "{n} Yard".', 'State/Province reads "Québec" and ZIP/Postal Code reads "H7N 5S9".')], "2c", "S3-R7, S3-R10")
def postal(n, street, zp, zs, tax, taxstep, why):
    a = [(CUST(n + " Shop"), "The customer page opens."), (EDITC, "The Edit Customer window opens."), (SHIPF, "The Ship To list opens."), ('Click "Add Address".', 'The "Add Address" window opens.')]
    if taxstep: a += [(f'Pick "{tax}" in Taxes.', f'Taxes reads "{tax}".')]
    return a + [(f'Type "{n} Yard" in Name.', f'Name shows "{n} Yard".'), (f'Type "{street}" in Address 1.', f'Address 1 shows "{street}".'), ('Type "Penticton" in City.', 'City shows "Penticton".'),
        ('Pick "British Columbia" in State/Province.', 'State/Province shows "British Columbia".'), (f'Type "{zp}" in ZIP/Postal Code, in small letters with no space, and stay in the field.', f'ZIP/Postal Code shows "{zp}" and Taxes reads "{tax}".'),
        ('Straight away, without clicking anywhere else first, click "Save" in the Add Address window.', "The window closes."),
        (f'Click the "Ship To" field, then the edit icon of "{n} Yard".', [f'ZIP/Postal Code reads "{zs}".', f'Taxes still reads "{tax}", not "Default Tax Settings"{why}.'])]
n = "ST-SM-10"
new("SM-10", "A pre-selected tax stays when Save follows a postal code in small letters", "SV-13629 (S3-R10), SV-13630 (S4-R2)", TAXA,
    [ROLE(V, CE, WOE), f'Have a tax created for this test, "{n} HST" at 12%.', f'Have a customer created for this test, "{n} Owner", with an Estimate work order whose one-off Ship To is 5310 Main Street, Penticton, British Columbia V2A 3C3 with Taxes "{n} HST"; no other document ships to that street.',
     f'Have another customer created for this test, "{n} Shop", in Canada, with no saved Ship To addresses.', QUICK], postal(n, "5310 Main Street", "v2a3c3", "V2A 3C3", f"{n} HST (12%)", False, ""), "2d", "S3-R10, S4-R2")
n = "ST-SM-11"
new("SM-11", "A tax picked by hand stays when Save follows a postal code in small letters", "SV-13629 (S3-R10), SV-13630 (S4-R1 S4-R2)", TAXA,
    [ROLE(V, CE, WOE), f'Have two taxes created for this test: "{n} HST" at 12% and "{n} Other" at 7%.', f'Have a customer created for this test, "{n} Owner", with an Estimate work order whose one-off Ship To is 5311 Main Street, Penticton, British Columbia V2A 3C4 with Taxes "{n} HST"; no other document ships to that street.',
     f'Have another customer created for this test, "{n} Shop", in Canada, with no saved Ship To addresses.', QUICK], postal(n, "5311 Main Street", "v2a3c4", "V2A 3C4", f"{n} Other (7%)", True, f' and not "{n} HST (12%)"'), "2d", "S3-R10, S4-R1, S4-R2")
n = "ST-SM-12"
new("SM-12", "Deleting an address another user already deleted shows a message", "SV-13631 (S5-R9), SV-13629 (S3-R15)", CARDS,
    [ROLE(V, CE, WOE), f'Have a customer created for this test, "{n} Shop", with two saved Ship To addresses: "{n} Yard" (5312 Ellis Street, Kelowna, British Columbia V1Y 5S2) and "{n} Depot" (6312 Ellis Street, Kelowna, British Columbia V1Y 6S2), which no document uses.',
     f'Have an Estimate work order for "{n} Shop" created for this test whose Ship To is "{n} Yard" (work order {n}).', "The second browser tab plays the other user."],
    [(OPENWO(n), f"Work order {n} opens."), (SHIPF, f'The list shows "{n} Yard" and "{n} Depot".'), (f'Click the edit icon of "{n} Depot".', 'The "Edit Address" window opens with a red "Delete".'),
     ("In a second browser tab, open work order " + n + " (type its number in the search box at the top of the page and click its row in the results).", f"Work order {n} opens in the second tab."),
     (f'In the second tab, click the "Ship To" field, then the edit icon of "{n} Depot".', 'The "Edit Address" window opens.'), ('In the second tab, click "Delete", then "Delete" in the Delete Address window.', f'"{n} Depot" is deleted and the window closes.'),
     ('Back in the first tab, without reloading, click "Delete" in the Edit Address window.', "The Delete Address window opens."),
     ('Click "Delete" in the Delete Address window.', ["A red error message shows, saying the address was not found or is already gone; the click is never answered with nothing.", "The Delete Address window does not stay stuck loading."]),
     ("Close the Edit Address window if it is still open, then click the \"Ship To\" field.", [f'The list shows "{n} Yard" and no longer shows "{n} Depot".', f'The work order\'s Ship To is still "{n} Yard".'])], "2e", "section 8 (\"Server refusals show as the app's standard error toast unless the table says otherwise\"), S5-R9")
n = "ST-SM-13"
new("SM-13", "Edit Customer shows a message when a deleted address was already gone", "SV-13627 (S1-R8), SV-13629 (S3-R15)", ADDR,
    [ROLE(V, CE), f'Have a customer created for this test, "{n} Shop", with two saved Ship To addresses used by no work order or part sale: "{n} Yard" (5313 Orchard Road, Kelowna, British Columbia V1Y 5S3) and "{n} Depot" (6313 Orchard Road, Kelowna, British Columbia V1Y 6S3).', "The second browser tab plays the other user."],
    [(CUST(n + " Shop"), "The customer page opens."), (EDITC, "The Edit Customer window opens."), (f'Click the "Ship To" field, then the edit icon of "{n} Depot".', 'The "Edit Address" window opens.'),
     ('Click "Delete", then "Delete" in the Delete Address window.', f'"{n} Depot" is no longer in the list; nothing is saved yet.'), (f'In a second browser tab, open the customer page of "{n} Shop" and click the edit icon at the top right of the customer card.', "The Edit Customer window opens in the second tab."),
     (f'In the second tab, click the "Ship To" field, then the edit icon of "{n} Depot".', 'The "Edit Address" window opens.'), ('In the second tab, click "Delete", then "Delete" in the Delete Address window.', f'"{n} Depot" is no longer in the list.'),
     ('In the second tab, click "Save" in the Edit Customer window.', "The window closes: the address is deleted."), ('Back in the first tab, without reloading, click "Save" in the Edit Customer window.', "A red error message shows, saying the address was not found or is already gone; the click is never answered with nothing."),
     ("Reload the customer page, open Edit Customer again and click the \"Ship To\" field.", f'The list shows "{n} Yard" only.')], "2e", "section 8 (\"Server refusals show as the app's standard error toast unless the table says otherwise\")")

# ---- 3 Work orders, part sales, assets
n = "ST-SM-14"
new("SM-14", "Update All brings the new tax when the address's old tax was deleted", "SV-13636 (S10-R4 S10-R5), SV-13630 (S4-N2), SV-13634 (S8-R5)", EDITD,
    [ROLE(V, CE, WOE, PSE, IV, IE, FD), LOC, f'Have two taxes created for this test, each {ON}: "{n} Gone" at 12% and "{n} New" at 15%.',
     f'Have a customer created for this test, "{n} Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "{n} Yard" at 5314 Richter Street, Kelowna, British Columbia V1Y 5S4 with Taxes "{n} Gone".',
     f'Have a work order ({n}-1) {PARTWO}, and a part sale ({n}-2) with one part sold at $100.00 and no fees or discounts, both for "{n} Shop", created for this test and shipping to "{n} Yard".',
     f'Set them up in this order: invoice both, with no payment left on them; delete the tax "{n} Gone" in Settings → Taxes; then reverse both invoices (Finance tab, the three dots beside "New Payment", "Reverse"). Both are open again and still ship to "{n} Yard". Deleting the tax needs \'App Settings\'; reversing needs \'Work orders → Delete\' and \'Part sales → Delete\'.'],
    [(FINWO(n + "-1"), "The tax is the location's tax: $5.00 on $100.00, total $105.00."), (CUST(n + " Shop"), "The customer page opens."), (EDITC, "The Edit Customer window opens."), (f'Click the "Ship To" field, then the edit icon of "{n} Yard".', 'The "Edit Address" window opens and Taxes reads "Default Tax Settings", because its tax was deleted.'),
     (f'Pick "{n} New (15%)" in Taxes.', f'Taxes reads "{n} New (15%)".'), ('Click "Save" in the Edit Address window.', f'The question "1 open work order and 1 part sale use {n} Yard. Update them too?" shows.'),
     ('Click "Update All".', "The Edit Address window closes."), ('Click "Save" in the Edit Customer window.', "The window closes with no error."),
     (FINWO(n + "-1"), f'The tax is "{n} New": $15.00 on $100.00, total $115.00.'), (FINPS(n + "-2"), f'The tax is "{n} New": $15.00 on $100.00, total $115.00.')], "3a", "S10-R4, S10-R5, S4-N2, S8-R5")
n = "ST-SM-15"
new("SM-15", "Counter Sale's New Asset and Edit Asset show no Ship To field", "SV-13633 (S7-R1), SV-13627 (S1-N2)", ASSET,
    ["Sign in as a user whose role has 'Customers → View' and 'Customers → Create & Edit', and can open New Asset and Edit Asset.", "Know which customer is the organization's Counter Sale customer (on the QA site sv13430 it is listed as \"Bowline Energy Services\").", f'Have an asset "{n} Unit" created for this test under the Counter Sale customer.'],
    [("Open the customer page of the Counter Sale customer (Customers in the top menu, then click the name).", "The customer page opens."), ('Click the Assets tab, then "New Asset".', 'The "New Asset" window opens.'),
     ("Wait until the window has finished loading, then scroll through all of it.", 'No "Ship To" field shows anywhere in the window, neither greyed out nor reading "This customer".'), ("Close the window with its X.", "The Assets tab shows."),
     (f'Click the row of "{n} Unit".', 'The asset page opens; its details show no "Ship To:" line.'), ('Click the edit icon beside the asset\'s name (the "Edit Asset" window opens).', 'The "Edit Asset" window opens.'),
     ("Wait until the window has finished loading, then scroll through all of it.", 'No "Ship To" field shows anywhere in the window.')], "3b", "S1-N2 (\"Counter Sale keeps no saved addresses\") with Stefan Mitrovic's comment 84906")
n = "ST-SM-16"
new("SM-16", "Giving a shared asset its own VIN keeps each customer's Ship To", "SV-13633 (S7-R10 S7-R8)", ASSET,
    ["Sign in as a user whose role has 'Customers → View' and 'Customers → Create & Edit', and can open Edit Asset.",
     f'Have two customers created for this test: "{n} Shop", with a saved Ship To address "{n} Yard" (5316 Main Street, Vernon, British Columbia V1T 5S6), and "{n} Owner", with a saved Ship To address "{n} Owner Yard" (6316 Main Street, Vernon, British Columbia V1T 6S6).',
     f'Have an asset "{n} Unit" with VIN 2FMDK3GC4ABA75316 that belongs to both customers. To make it: create it for "{n} Owner"; create another asset for "{n} Shop"; in that one\'s Edit Asset change the VIN to 2FMDK3GC4ABA75316, click "Save", then "Add To Customer", then "Are You Sure?".',
     f'Opened from "{n} Shop", its Ship To is "{n} Yard"; opened from "{n} Owner", its Ship To is "{n} Owner Yard".', "Make sure no asset in the organization has the VIN 2FMDK3GC4ABA76316."],
    [(f'Open asset "{n} Unit" from the customer page of "{n} Shop" (Customers in the top menu, open its customer page, click the Assets tab, then click the asset\'s row).', f'The asset details show "Ship To: {n} Yard".'),
     ('Click the edit icon beside the asset\'s name (the "Edit Asset" window opens).', "The Edit Asset window opens."), ('Change the VIN to "2FMDK3GC4ABA76316".', 'The VIN reads "2FMDK3GC4ABA76316".'),
     ('Click "Save".', 'A "Warning!" window says the current VIN/Serial # is assigned to multiple customers, with "Update all customers" and "New asset file".'), ('Click "New asset file".', "The change is saved and the windows close."),
     (f'Open the asset with VIN 2FMDK3GC4ABA76316 from the customer page of "{n} Shop" (Assets tab, then the asset\'s row).', f'The asset details show "Ship To: {n} Yard".'),
     (f'Open asset "{n} Unit" from the customer page of "{n} Owner" (Assets tab, then the asset\'s row).', [f'Its VIN is still 2FMDK3GC4ABA75316.', f'The asset details still show "Ship To: {n} Owner Yard".'])], "3c", "S7-R10 (\"A VIN change with no merge keeps the asset's Ship To\"), S7-R4")
n = "ST-SM-17"
new("SM-17", "A reversed part sale keeps its Ship To and prints it when invoiced again", "SV-13631 (S5-R3), SV-13637 (S11-R7 S11-R10), SV-13635 (S9-R1)", CARDS,
    [ROLE(V, PSE, 'Part sales → Delete', IV, IE, FD), 'Make sure the switch "Legacy invoice layout" is off in Settings → Invoice tab (it applies to the whole organization).', f'Have a tax created for this test, "{n} HST" at 12%, {ON}.',
     f'Have a customer created for this test, "{n} Shop", whose own address is 5300 Ellis Street, Kelowna, British Columbia V1Y 5S7, with Taxes on "Default Tax Settings" and two saved Ship To addresses: "{n} Default Yard" (5317 Water Street, Kelowna, British Columbia V1Y 5S8), its default Ship To, and "{n} Drop Site" (6317 Water Street, Kelowna, British Columbia V1Y 6S8) with Taxes "{n} HST".',
     f'Have a part sale for "{n} Shop" created for this test with one part sold at $100.00, no fees or discounts, whose Ship To is "{n} Drop Site", invoiced, with no payment, deposit or credit applied (so Reverse is allowed) (part sale {n}).'],
    [(FINPS(n), "The invoice shows tax $12.00 and total $112.00."), (REV, "The invoice is reversed and the part sale is open again."), (CARD, f'The "Ship To" field still reads "{n} Drop Site" and can be opened; it did not go back to "{n} Default Yard".'),
     ("Click the Finance tab.", f'The tax is still "{n} HST": $12.00, total $112.00.'), (PAY, "A new invoice is created with tax $12.00 and total $112.00."), (PRINT, f'The Ship To box prints "{n} Drop Site" and "6317 Water Street".')], "3e", "\"State by action\" (Reverse the invoice), S11-R7, S11-R10")
n = "ST-SM-18"
new("SM-18", "Splitting a part sale gives the new one the Ship To's tax too", "SV-13634 (S8-R5)", START,
    [MONEYPS, LOC, f'Have a tax created for this test, "{n} HST" at 12%, {ON}.',
     f'Have a customer created for this test, "{n} Shop", with Taxes on "Default Tax Settings" and two saved Ship To addresses: "{n} Default Yard" (5318 Harvey Avenue, Kelowna, British Columbia V1Y 5S9), its default Ship To, and "{n} Drop Site" (6318 Harvey Avenue, Kelowna, British Columbia V1Y 6S9) with Taxes "{n} HST".',
     f'Have an open part sale for "{n} Shop" created for this test with two parts, "{n} Part One" and "{n} Part Two", each sold at $100.00, no fees or discounts, whose Ship To is "{n} Drop Site" (part sale {n}).'],
    [(OPENPS(n), f"Part sale {n} opens."), (f'Split part sale {n}, moving only "{n} Part Two" to the new part sale: on the Parts tab tick that part, click the three dots above the list, then "Split Part Sale".', f"A new part sale is created (part sale {n}-2)."),
     (FINPS(n + "-2"), f'The tax is "{n} HST": $12.00 on $100.00, total $112.00.'), (CARD, f'The "Ship To" field reads "{n} Drop Site".'), (FINPS(n), f'The first part sale also has tax $12.00 on $100.00, total $112.00.')], "3e", "S8-R5")
json.dump(D, open(HERE + "/DRAFTS.json", "w"), indent=1, ensure_ascii=False)
json.dump({k: {"fields": v} for k, v in D.items()}, open(HERE + "/authoring/proposals.json", "w"), indent=1, ensure_ascii=False)
print(len(D), "drafts")
