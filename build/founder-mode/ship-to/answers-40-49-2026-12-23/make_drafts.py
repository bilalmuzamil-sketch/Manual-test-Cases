"""Ship To: drafts from the PO's answers 40-49, PRD Review answers 13/15/16 and PRD v37 (23 Dec 2026). Local files only, no TMS write."""
import json, os, re, html as H
HERE = os.path.dirname(os.path.abspath(__file__))
AUTO = "AUTOMATION: Not available on Build to test Yet - Not yet checked against a build"
e = lambda s: H.escape(s, quote=False).replace("'", "&#039;").replace('"', "&#34;")
ul = lambda i: "<ul>" + "".join(f"<li>{e(x)}</li>" for x in i) + "</ul>"
ol = lambda i: "<ol>" + "".join(f"<li>{e(x)}</li>" for x in i) + "</ol>"
def exp(rs, auto=AUTO):
    return "".join(f"<p><strong>Step {n}:</strong></p>" + ul([r] if isinstance(r, str) else r) for n, r in enumerate(rs, 1)) + f"<p></p><p>{e(auto)}</p>"
LIVE = {c["id"]: c for c in json.load(open(HERE + "/tms-live-2026-12-23b.json"))["cases"]}
PRD = "PRD v37 (Confluence 1044676610, 23 Dec 2026) "
D = {}
def rec(k, kind, title, refs, section_id, pre_l, sr, why, source, build, auto=AUTO, **kw):
    assert len(title) <= 80 and ";" not in title, (k, len(title))
    D[k] = dict(kind=kind, title=title, refs=refs, section_id=section_id, why=why, source=PRD + source, needs_new_build=build,
                preconditions=ul(pre_l), steps=ol([s for s, _ in sr]), expected=exp([r for _, r in sr], auto), **kw)
def new(k, *a, **kw): rec(k, "NEW", *a, **kw)
def change(cid, title, refs, section_id, *a, **kw): rec(str(cid), "CHANGE", title, refs, section_id, *a, id=cid, old_title=LIVE[cid]["title"], old_section=LIVE[cid]["section_id"], **kw)
def patch(cid, why, source, pre_sub=(), exp_sub=(), **kw):
    c = LIVE[cid]; p, x = c["preconditions"], c["expected"]
    for a, b in pre_sub: assert p.count(e(a)) == 1, (cid, a); p = p.replace(e(a), e(b))
    for a, b in exp_sub: assert x.count(e(a)) == 1, (cid, a); x = x.replace(e(a), e(b))
    x = re.sub(r"<p>Last checked against build.*$", f"<p>{e(AUTO)}</p>", x, flags=re.S); assert AUTO in x
    D[str(cid)] = dict(kind="CHANGE", id=cid, title=c["title"], old_title=c["title"], refs=c["refs"], section_id=c["section_id"], old_section=c["section_id"], why=why, source=PRD + source, needs_new_build=False, preconditions=p, steps=c["steps"], expected=x)

ADDR, TAXA, CARDS, SUGG, ASSET, START, DOCTAX, EDITD, QB, DEV = 10000173, 10000174, 10000175, 10000176, 10000177, 10000178, 10000179, 10000180, 10000183, 10000189
CU = "Sign in as a user whose role has 'Customers → View', 'Customers → Create & Edit' and 'Work orders → Create & Edit'"
CC = "Sign in as a user whose role has 'Customers → View' and 'Customers → Create & Edit'"
INV = "Sign in as a user whose role has 'Customers → View', 'Work orders → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'."
OPENWO = lambda w: (f"Open work order {w} (type its number in the search box at the top of the page and click its row in the results).", f"Work order {w} opens.")
CARD = "Look at the Customer card at the left of the page (on a computer it is already open)."
SHIP = ('Click the "Ship To" field.', "The Ship To list opens.")
ADD = ('Click "Add Address".', 'The "Add Address" window opens.')
def opencust(n):
    return [(f'Open the customer page of "{n} Shop" (Customers in the top menu, then click the name; type it in Search if it is not listed).', "The customer page opens."),
            ('Click the edit icon at the top right of the customer card (the "Edit Customer" window opens).', "The Edit Customer window opens.")]
def fill(name, a1, zp, a2=None, zr=None):
    s = [(f'Type "{name}" in Name.', f'Name shows "{name}".'), (f'Type "{a1}" in Address 1.', f'Address 1 shows "{a1}".')]
    if a2: s += [("Click the + beside Address 1.", 'An "Address 2" field shows.'), (f'Type "{a2}" in Address 2.', f'Address 2 shows "{a2}".')]
    return s + [('Type "Kelowna" in City.', 'City shows "Kelowna".'), ('Pick "British Columbia" in State/Province.', 'State/Province shows "British Columbia".'),
                (f'Type "{zp}" in ZIP/Postal Code.', zr or f'ZIP/Postal Code shows "{zp}".')]
EDIT = lambda n, was="": (f'Click the edit icon of "{n}".', "The Edit Address window opens." + was)
SAVEA = 'Click "Save" in the Add Address window.'; SAVEE = 'Click "Save" in the Edit Address window.'

# ---------------- changed cases ----------------
n = "ST-V35-11"
change(10007827, "With no internet, Create Invoice after a Ship To change says why", "SV-13631 (S5-E3)", CARDS,
  [INV, f'Have a tax created for this test, "{n} HST" at 12%, with Tax Labor, Tax Parts and Tax Shop Supplies all on.',
   f'Have a customer created for this test, "{n} Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "{n} Yard" (3511 Water Street, Kelowna, British Columbia V1Y 9S7) with Taxes "{n} HST".',
   f'Have a work order for "{n} Shop" created for this test with one line carrying one part sold at $100.00, and no labor, fees, discounts or shop supplies, Complete and ready to invoice, whose Ship To reads "This customer" (work order {n}).'],
  [(f"Open work order {n}'s Finance tab (type its number in the search box at the top of the page and click its row in the results, then click the Finance tab).", 'The Finance tab shows "Create Invoice".'),
   (CARD, 'The "Ship To" field reads "This customer".'), ("Turn off your computer's internet connection (for example, turn Wi-Fi off).", "The computer is offline."),
   (f'Pick "{n} Yard" in the "Ship To" field.', "The Ship To change cannot save yet: it waits for the connection."),
   ('Click "Create Invoice".', ["No invoice is created.", 'The message reads "Invoice not created. The Ship To change is waiting for a connection."']),
   ("Turn the internet connection back on.", "The computer is online again."), ("Reload the page.", f'Work order {n} is not invoiced: "Create Invoice" still shows.')],
  "It was waiting for question 40. Chris answered: the message shows from Create Invoice too. The hold comes off and the first steps now match the page.", "S5-E3; PO answer 40", True)

n = "ST-S7-14"
change(10005674, "The asset page offers no Merge", "SV-13633 (S7-R10)", ASSET,
  [CC + ", and can open Edit Asset.", f'Have a customer created for this test, "{n} Shop", with two saved Ship To addresses, "{n} Yard A" (714 Main Street, Vernon, British Columbia V1T 4A4) and "{n} Yard B" (814 Main Street, Vernon, British Columbia V1T 4B4).',
   f'"{n} Shop" has two assets: "{n} Unit A" with VIN 2FMDK3GC4ABA71401 and Ship To "{n} Yard A", and "{n} Unit B" with VIN 2FMDK3GC4ABA71402 and Ship To "{n} Yard B".'],
  [(f'Open asset "{n} Unit A" (Customers in the top menu, open its owner\'s customer page, click the Assets tab, then click the asset\'s row).', [f'The asset details show "Ship To: {n} Yard A".', 'No "Merge" button shows anywhere on the page.']),
   ('Click the edit icon beside the asset\'s name (the "Edit Asset" window opens).', ["The Edit Asset window opens.", 'It has no "Merge" button either: two assets become one only when a VIN is changed to one another asset of the customer already has.']),
   ("Click the close X of the Edit Asset window.", "The window closes and both assets are still there.")],
  "The test pressed a Merge button on the asset page. Chris confirmed there is none (question 45), so the test now checks exactly that.", "S7-R10; PO answer 45", False)

n = "ST-S7-15"
change(10005675, "A VIN merge gives the kept asset the edited asset's Ship To when it has none", "SV-13633 (S7-R10)", ASSET,
  [CC + ", and can open Edit Asset.", f'Have a customer created for this test, "{n} Shop", with a saved Ship To address "{n} Yard" (715 Main Street, Vernon, British Columbia V1T 4A5).',
   f'"{n} Shop" has two assets: "{n} Unit A" with VIN 2FMDK3GC4ABA71501 and Ship To "{n} Yard", and "{n} Unit B" with VIN 2FMDK3GC4ABA71502 and no Ship To.'],
  [(f'Open asset "{n} Unit A" (Customers in the top menu, open its owner\'s customer page, click the Assets tab, then click the asset\'s row).', f'The asset details show "Ship To: {n} Yard".'),
   ('Click the edit icon beside the asset\'s name (the "Edit Asset" window opens).', "The Edit Asset window opens."), ('Change the VIN to "2FMDK3GC4ABA71502".', 'The VIN reads "2FMDK3GC4ABA71502".'),
   ('Click "Save".', 'The "Warning!" window asks to merge with the already existing asset.'), ('Click "Yes" in the "Warning!" window.', "The two assets become one asset."),
   (f'Open asset "{n} Unit B" (Customers in the top menu, open its owner\'s customer page, click the Assets tab, then click the asset\'s row).', f'The asset details show "Ship To: {n} Yard": the kept asset had no Ship To, so it took the edited asset\'s.')],
  "The rule stays, but the only way to merge is a VIN change (question 45). No other test covers the kept asset having no Ship To, so I rewrote it instead of deleting it.", "S7-R10; PO answer 45", False)

n = "ST-S8-20"
change(10005699, "An invoiced work order has no Change Customer until its invoice is reversed", "SV-13634 (S8-N2 S8-R4)", START,
  ["Sign in as a user whose role has 'Customers → View', 'Work orders → Create & Edit', 'Work orders → Delete', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'.",
   f'Have two customers created for this test: "{n} Old", with a saved Ship To address "{n} Old Yard" (820 Harvey Avenue, Kelowna, British Columbia V1Y 8C2), and "{n} New", with a saved Ship To address "{n} New Yard" (920 Harvey Avenue, Kelowna, British Columbia V1Y 8D2), its default Ship To.',
   f'Have a work order for "{n} Old" created for this test whose Ship To is "{n} Old Yard", invoiced, with no payment, deposit or credit applied (so Reverse is allowed) (work order {n}).'],
  [OPENWO(n), (CARD, ['No "Change Customer" button (the two arrows at the top right of the card) shows.', f'The "Ship To" field reads "{n} Old Yard" and cannot be changed.']),
   ("Click the Finance tab.", "The Finance tab shows the invoice."),
   ('Click the three dots beside "New Payment" on the Finance tab, then "Reverse", then "Reverse" in the Warning window.', "The invoice is reversed and the work order is back to Complete."),
   ('Click "Change Customer" (the two arrows at the top right of the Customer card).', 'The button is back and the "Change Customer" window opens.'),
   (f'Pick "{n} New" in the Customer field of the "Change Customer" window.', f'"{n} New" is picked.'), ('Click "Update Customer".', [f'The customer reads "{n} New".', f'The "Ship To" field reads "{n} New Yard", the new customer\'s default.'])],
  "The test pressed Change Customer on an invoiced work order. Chris confirmed the button is not there and staff reverse the invoice first (question 44).", "S8-N2, S8-R4; PO answer 44", False)

QTAX = 'matched to a tax under "ShopView Taxes" on Settings → QuickBooks.'
AUTOTAX = 'matched to QuickBooks\' automatic tax, "TAX", under "ShopView Taxes" on Settings → QuickBooks (not to a rate such as "California", and not to "Out of scope").'
WQ = "Chris rewrote this rule (questions 43 and PRD review 15): what QuickBooks does depends on which QuickBooks tax the ShopView tax is matched to. "
patch(10005767, WQ + "The test did not say which one to match, and its reason was the old rule.", "S13-R4; PRD review answer 15", [(QTAX, AUTOTAX)],
  [("QuickBooks only splits ShopView's tax across the agencies of the shipping address.", "the Ship To and the QuickBooks company's own address are both in California, so the whole split stays in California.")])
D["10005767"]["preconditions"] = D["10005767"]["preconditions"].replace("<li>" + e("California is a state where"), "<li>" + e("The QuickBooks company's own address is in California (the QA company QA 1 US is in San Pablo, California).") + "</li><li>" + e("California is a state where"))
patch(10005768, WQ + 'With the tax matched to the "California" rate, this test would fail although the app is right.', "S13-R5, S13-R4; PO answer 43, PRD review answer 15", [(QTAX, AUTOTAX)],
  [("the $12.00 is not filed under any state where the company collects tax.", "ShopView's tax total is kept and no state's tax agency gets the $12.00.")])
patch(10007835, WQ + "With no Ship To, QuickBooks picks the address itself; it does not always use the customer's.", "S13-R4, S13-N1; PRD review answer 15",
  [("Work at a location whose own tax rate is 5%; below it is called the location's tax.", 'Work at a location whose own tax rate is 5%, matched to QuickBooks\' automatic tax, "TAX", under "ShopView Taxes" on Settings → QuickBooks; below it is called the location\'s tax.'),
   ('with its own address 6 Frank H Ogawa Plaza', 'with its own address, in the same state as the QuickBooks company\'s own address (California), 6 Frank H Ogawa Plaza')],
  [("QuickBooks splits ShopView's tax across the agencies of the customer's address.", "no shipping address was sent, so QuickBooks picked the address itself, and both the customer and the QuickBooks company are in California.")])

# ---------------- new cases ----------------
n = "ST-V37-1"
new("V37-1", "Two suites in the same building can both be saved", "SV-13629 (S3-N3 S3-N4)", ADDR,
  [CC + ".", f'Have a customer created for this test, "{n} Shop", in Canada, with a saved Ship To address "{n} Suite 100" at 3701 Bernard Avenue, Address 2 "Suite 100", Kelowna, British Columbia V1Y 6N7.'],
  opencust(n) + [SHIP, ADD] + fill(f"{n} Suite 200", "3701 Bernard Avenue", "V1Y 6N7", "Suite 200") +
  [(SAVEA, ['No "Already saved as" message shows.', f'The window closes and the "Ship To" field reads "{n} Suite 200".']),
   ('Click "Save" in the Edit Customer window.', "The Edit Customer window closes."),
   ('Click the edit icon at the top right of the customer card again (the "Edit Customer" window opens).', "The Edit Customer window opens."),
   ('Click the "Ship To" field.', f'The list shows both "{n} Suite 100" and "{n} Suite 200".')],
  "New rule: Address 2 now counts, so two suites in one building are two addresses.", "S3-N3; PRD review answer 13", True)

n = "ST-V37-2"
new("V37-2", "The same suite in the same building is refused, however it is typed", "SV-13629 (S3-N3 S3-N4)", ADDR,
  [CC + ".", f'Have a customer created for this test, "{n} Shop", in Canada, with a saved Ship To address "{n} Suite 100" at 3702 Bernard Avenue, Address 2 "Suite 100", Kelowna, British Columbia V1Z 3B2.'],
  opencust(n) + [SHIP, ADD] + fill(f"{n} Copy", "3702 bernard avenue", "V1Z3B2", "SUITE  100") +
  [(SAVEA, [f'"Already saved as {n} Suite 100" shows under Address 1 and the window stays open.', "Capitals and extra spaces in Address 2 make no difference."]),
   ("Click the x beside Address 2.", "Address 2 is cleared and hidden."),
   (SAVEA, f'The window closes: with no Address 2 it is another address, and the "Ship To" field reads "{n} Copy".')],
  "The other half of the new rule: the same suite is still refused, and an empty Address 2 counts as different.", "S3-N3, S3-N4; PRD review answer 13", True)

n = "ST-V37-3"
new("V37-3", "A one-off address in another suite is accepted on a work order", "SV-13631 (S5-R10)", CARDS,
  [CU + ".", f'Have a customer created for this test, "{n} Shop", in Canada, with a saved Ship To address "{n} Suite 100" at 3703 Ellis Street, Address 2 "Suite 100", Kelowna, British Columbia V1Z 3B3.', f'Have an Estimate work order for "{n} Shop" created for this test (work order {n}).'],
  [OPENWO(n), SHIP, ADD, ('Untick "Save to this customer\'s Ship To addresses".', "The box is unticked.")] + fill(f"{n} One-off", "3703 Ellis Street", "V1Z 3B3", "Suite 100") +
  [(SAVEA, f'"Already saved as {n} Suite 100" shows and the window stays open.'), ('Change Address 2 to "Suite 200".', 'Address 2 shows "Suite 200".'),
   (SAVEA, f'The window closes and the "Ship To" field reads "{n} One-off" with "3703 Ellis Street, Kelowna" under it.'),
   ('Click the "Ship To" field.', f'The list shows both "{n} One-off", with a check mark, and "{n} Suite 100".')],
  "Same new rule for an address used on one work order only.", "S5-R10; PRD review answer 13", True)

n = "ST-V37-4"
new("V37-4", "Another customer's address in a different suite is still suggested", "SV-13632 (S6-N1)", SUGG,
  [CC + ".", f'Have a customer created for this test, "{n} Shop", in Canada, with a saved Ship To address "{n} Suite 100" at 3704 Pandosy Street, Address 2 "Suite 100", Kelowna, British Columbia V1Y 2L4.',
   f'Have another customer created for this test, "{n} Quillon Freight", with two saved Ship To addresses at the same building, 3704 Pandosy Street, Kelowna, British Columbia V1Y 2L4: "Same Suite" with Address 2 "Suite 100", and "Other Suite" with Address 2 "Suite 200".'],
  opencust(n) + [SHIP, ADD, ('Type "quill" in Name and wait a moment.', [f'"{n} Quillon Freight · Other Suite" is suggested.', f'"{n} Quillon Freight · Same Suite" is not suggested: this customer already has that suite.'])],
  "Suggestions use the same rule, so a different suite must not disappear from the list.", "S6-N1; PRD review answer 13", True)

n = "ST-V37-5"
new("V37-5", "An address can't be edited onto another saved one, but another suite is fine", "SV-13629 (S3-N3)", ADDR,
  [CC + ".", f'Have a customer created for this test, "{n} Shop", in Canada, with two saved Ship To addresses, used by no work order or part sale: "{n} Suite 100" at 3705 Bernard Avenue, Address 2 "Suite 100", Kelowna, British Columbia V1Z 3B5, and "{n} Suite 200" at the same address with Address 2 "Suite 200X".'],
  opencust(n) + [SHIP, EDIT(f"{n} Suite 200"), ('Change Address 2 to "Suite 100".', 'Address 2 shows "Suite 100".'),
   (SAVEE, f'"Already saved as {n} Suite 100" shows under Address 1 and the window stays open.'), ('Change Address 2 to "Suite 200".', 'Address 2 shows "Suite 200".'),
   (SAVEE, 'The window closes with no "Already saved as" message.')],
  "No test checked this rule in Edit Address at all, so I closed that gap together with the new suite rule.", "S3-N3; PRD review answer 13", True)

def hint(n, street, zp): return [f'Have a tax created for this test, "{n} HST" at 12%.', f'Have a customer created for this test, "{n} Owner", with an Estimate work order whose one-off Ship To is {street}, Kelowna, British Columbia {zp} with Taxes "{n} HST"; it is the only document with a Ship To in {zp}.']
n = "ST-V37-6"
new("V37-6", "Edit Address shows the Used before hint for the same street too", "SV-13630 (S4-R3 S4-R2)", TAXA,
  [CU + "."] + hint(n, "3706 Water Street", "V1Z 3B6") + [f'Have another customer created for this test, "{n} Shop", with a saved Ship To address "{n} Yard" at 4706 Water Street, Kelowna, British Columbia V1Y 9R9, with Taxes on "Default Tax Settings".'],
  opencust(n) + [SHIP, EDIT(f"{n} Yard", ' Taxes reads "Default Tax Settings".'), ('Change Address 1 to "3706 Water Street".', 'Address 1 reads "3706 Water Street".'), ('Change ZIP/Postal Code to "V1Z 3B6".', 'ZIP/Postal Code reads "V1Z 3B6".'),
   ("Click in Contact Phone.", ['Taxes still reads "Default Tax Settings": the saved choice is kept.', f'A gray line under Taxes reads "Used before in V1Z 3B6: {n} HST (12%)".'])],
  "Question 46: the gray line also shows when the earlier work order was at the same street.", "S4-R3, S4-R2; PO answer 46", True)

n = "ST-V37-7"
new("V37-7", "The Used before hint appears once the user picks another tax", "SV-13630 (S4-R3 S4-R2)", TAXA,
  [CU + "."] + hint(n, "3707 Quarry Lane", "V1Z 3B7") + [f'Have a second tax created for this test, "{n} Other" at 7%.', f'Have another customer created for this test, "{n} Shop", in Canada.'],
  opencust(n) + [SHIP, ADD] + fill(f"{n} Yard", "3707 Quarry Lane", "V1Z 3B7", zr=[f'Taxes reads "{n} HST (12%)", pre-selected.', 'No "Used before in V1Z 3B7" line shows.']) +
  [(f'Pick "{n} Other (7%)" in Taxes.', [f'Taxes reads "{n} Other (7%)".', f'A gray line under Taxes now reads "Used before in V1Z 3B7: {n} HST (12%)".']),
   (f'Pick "{n} HST (12%)" in Taxes again.', [f'Taxes reads "{n} HST (12%)".', "The gray line is hidden again: it is hidden while the pre-selected tax is selected."])],
  "Question 49: the line is hidden only while the tax the app chose is still selected.", "S4-R3; PO answer 49", True)

n = "ST-V37-8"
new("V37-8", "A tax picked before typing the address stays, and the hint shows", "SV-13630 (S4-R2 S4-R3)", TAXA,
  [CU + "."] + hint(n, "3708 Quarry Lane", "V1Z 3B8") + [f'Have a second tax created for this test, "{n} Other" at 7%.', f'Have another customer created for this test, "{n} Shop", in Canada.'],
  opencust(n) + [SHIP, ADD, (f'Pick "{n} Other (7%)" in Taxes.', f'Taxes reads "{n} Other (7%)".')] + fill(f"{n} Yard", "3708 Quarry Lane", "V1Z 3B8",
   zr=[f'Taxes still reads "{n} Other (7%)": the app does not replace a tax the user picked.', f'A gray line under Taxes reads "Used before in V1Z 3B8: {n} HST (12%)", although the earlier work order was at the same street.']),
  "Same rule from the other side: the user picks first, so nothing is pre-selected and the line must show.", "S4-R2, S4-R3; PO answers 46 and 49", True)

n = "ST-V37-9"
new("V37-9", "Create Invoice shows why no invoice was made when the Ship To did not save", "SV-13631 (S5-E3)", DEV,
  [INV, f'Have a customer created for this test, "{n} Shop", with a saved Ship To address "{n} Yard" (3709 Water Street, Kelowna, British Columbia V1Z 3B9).',
   f'Have a work order and a part sale for "{n} Shop" created for this test, each with one part sold at $100.00 and no fees or discounts, ready to invoice, whose Ship To reads "This customer" (work order {n}-1, part sale {n}-2).',
   "This check needs a Ship To change that fails to save, which a tester cannot cause by hand."],
  [(f'On work order {n}-1, change the Ship To to "{n} Yard" while the save is made to fail.', "The app's standard error toast shows and the \"Ship To\" field goes back to \"This customer\"."),
   ('Click "Create Invoice".', ["No invoice is created.", 'The message reads "Invoice not created. The Ship To change could not be saved."']),
   (f'Do the same on part sale {n}-2: change the Ship To while the save is made to fail.', "The app's standard error toast shows and the \"Ship To\" field goes back to \"This customer\"."),
   ('Click "Create Invoice" on the part sale.', ["No invoice is created.", 'The message reads "Invoice not created. The Ship To change could not be saved."'])],
  "Question 40: this message now also shows from Create Invoice, not only from Continue.", "S5-E3; PO answer 40", True, auto="AUTOMATION: HOLD - not manually testable (developer/automated check only)")

n = "ST-V37-10"
new("V37-10", "With no internet, Create Invoice on a part sale says why", "SV-13631 (S5-E3)", CARDS,
  [INV.replace("Work orders → Create & Edit", "Part sales → Create & Edit"), f'Have a customer created for this test, "{n} Shop", with a saved Ship To address "{n} Yard" (3710 Water Street, Kelowna, British Columbia V1Z 3C1).',
   f'Have a part sale for "{n} Shop" created for this test with one part sold at $100.00, no fees or discounts, ready to invoice, whose Ship To reads "This customer" (part sale {n}).'],
  [(f"Open part sale {n} (Parts in the top menu, then Part Sales in the left menu; clear the Status filter if it is not listed).", 'The part sale shows "Create Invoice".'), (CARD, 'The "Ship To" field reads "This customer".'),
   ("Turn off your computer's internet connection (for example, turn Wi-Fi off).", "The computer is offline."), (f'Pick "{n} Yard" in the "Ship To" field.', "The Ship To change cannot save yet: it waits for the connection."),
   ('Click "Create Invoice".', ["No invoice is created.", 'The message reads "Invoice not created. The Ship To change is waiting for a connection."']),
   ("Turn the internet connection back on.", "The computer is online again."), ("Reload the page.", 'The part sale is not invoiced: "Create Invoice" still shows.')],
  "Question 40 on a part sale; the existing test covers a work order only.", "S5-E3; PO answer 40", True)

BULK = "The work orders are made in bulk with the script named in this feature's setup notes, not by hand."
yard = lambda n, a, st, zp: f'"{a}" at {st}, Kelowna, British Columbia {zp}, Canada'
M500 = '"Update All can change up to 500 documents at once. Choose Just The Saved Address."'
n = "ST-V37-11"
new("V37-11", "The 500 limit shows at once from Edit Customer too", "SV-13636 (S10-N5 S10-R3)", EDITD,
  [CU + ".", f'Have a customer created for this test, "{n} Shop", with a saved Ship To address "{n} Yard" at 3711 Richter Street, Kelowna, British Columbia V1Y 3V4, Canada.', f'Have 501 Estimate work orders for "{n} Shop" created for this test, each with Ship To "{n} Yard"; the first is work order {n}-1. ' + BULK],
  opencust(n) + [SHIP, EDIT(f"{n} Yard"), ('Change Address 1 to "4711 Richter Street".', 'Address 1 reads "4711 Richter Street".'), (SAVEE, f'The question reads "501 open estimates use {n} Yard. Update them too?"'),
   ('Click "Update All".', [f"The Edit Address window stays open and shows {M500} straight away, before anything is saved in the Edit Customer window."]),
   ('Click "Just The Saved Address".', "The Edit Address window closes."), ('Click "Save" in the Edit Customer window.', "The Edit Customer window closes with no error."),
   OPENWO(f"{n}-1"), (CARD, 'The Ship To hint line still reads "3711 Richter Street, Kelowna": the document keeps its copy.')],
  "Question 42: the message must not wait for the Edit Customer window's Save. Today's test opens the address from a work order.", "S10-N5; PO answer 42", True)

n = "ST-V37-12"
new("V37-12", "Documents you can't edit do not count toward the 500 limit", "SV-13636 (S10-N5 S10-N1)", EDITD,
  [CU + ", with access to the test location only.", "Have a second location in the organization that this user cannot access; below it is called the other location.",
   f'Have a customer created for this test, "{n} Shop", with a saved Ship To address "{n} Yard" at 3712 Richter Street, Kelowna, British Columbia V1Y 3V5, Canada.',
   f'Have 505 Estimate work orders for "{n} Shop" created for this test, each with Ship To "{n} Yard": 500 at the test location (the first is work order {n}-1, the last is work order {n}-500) and 5 at the other location (created by a user who can reach it; the first is work order {n}-501). ' + BULK],
  [OPENWO(f"{n}-1"), SHIP, EDIT(f"{n} Yard"), ('Change Address 1 to "4712 Richter Street".', 'Address 1 reads "4712 Richter Street".'), (SAVEE, f'The question reads "505 open estimates use {n} Yard. Update them too?"'),
   ('Click "Update All".', "No limit message shows, and the window closes once everything is saved: only 500 of them would change."),
   OPENWO(f"{n}-500"), (CARD, 'The Ship To hint line reads "4712 Richter Street, Kelowna".'),
   ("Sign in as a user who can reach the other location.", "The app opens for that user."), OPENWO(f"{n}-501"), (CARD, 'The Ship To hint line still reads "3712 Richter Street, Kelowna": it was not touched.')],
  "Question 47: only documents Update All would change count.", "S10-N5, S10-N1; PO answer 47", False)

n = "ST-V37-13"
new("V37-13", "Two addresses saved together each have their own limit of 500", "SV-13636 (S10-N5 S10-R4)", EDITD,
  [CU + ".", f'Have a customer created for this test, "{n} Shop", with two saved Ship To addresses: ' + yard(n, f"{n} North", "3713 Richter Street", "V1Y 3V6") + ", and " + yard(n, f"{n} South", "5713 Richter Street", "V1Y 3V7") + ".",
   f'Have 600 Estimate work orders for "{n} Shop" created for this test: 300 with Ship To "{n} North" (the last is work order {n}-300) and 300 with Ship To "{n} South" (the last is work order {n}-600). ' + BULK],
  opencust(n) + [SHIP, EDIT(f"{n} North"), ('Change Address 1 to "4713 Richter Street".', 'Address 1 reads "4713 Richter Street".'), (SAVEE, f'The question reads "300 open estimates use {n} North. Update them too?"'), ('Click "Update All".', "The Edit Address window closes with no limit message."),
   ('Click the "Ship To" field again.', "The Ship To list opens."), EDIT(f"{n} South"), ('Change Address 1 to "6713 Richter Street".', 'Address 1 reads "6713 Richter Street".'), (SAVEE, f'The question reads "300 open estimates use {n} South. Update them too?"'),
   ('Click "Update All".', "The Edit Address window closes with no limit message, although 600 documents change in all."), ('Click "Save" in the Edit Customer window.', "The window closes once everything is saved, with no error."),
   OPENWO(f"{n}-300"), (CARD, 'The Ship To hint line reads "4713 Richter Street, Kelowna".'), OPENWO(f"{n}-600"), (CARD, 'The Ship To hint line reads "6713 Richter Street, Kelowna".')],
  "Question 48: the limit is for each address, not for the whole save.", "S10-N5; PO answer 48", False)

n = "ST-V37-14"
new("V37-14", "In the US a tax matched to a QuickBooks rate stays on that rate", "SV-13639 (S13-R4)", QB,
  [INV, "Work at a location in the United States that is connected to a US QuickBooks Online company you can open in a second tab.",
   'That QuickBooks company has Automated Sales Tax on: its Sales Tax page opens on "Overview" with the sales tax due (a "Fix now" message about missing agency information may show there).',
   f'Have a tax created for this test, "{n} Tax" at 12%, with Tax Labor, Tax Parts and Tax Shop Supplies all on, matched to the QuickBooks company\'s own rate "California" under "ShopView Taxes" on Settings → QuickBooks.',
   f'Have a customer created for this test, "{n} Shop", with a saved Ship To address "{n} Yard" at 1500 Marilla Street, Dallas, Texas 75201, United States, with Taxes "{n} Tax".',
   'Texas is a state where that QuickBooks company does not collect tax: Sales Tax → "Sales tax settings" lists no Texas agency.',
   f'Have a work order for "{n} Shop" created for this test with one line carrying one part sold at $100.00, and no labor, fees or shop supplies, whose Ship To is "{n} Yard", Complete and ready to invoice (work order {n}).',
   "Nobody else may send invoices to that QuickBooks company during this test: it compares a report before and after one invoice."],
  [('In QuickBooks, type "Sales tax liability" in the search box at the top and open the "Sales Tax Liability Report" for this year to date.', "The report opens; note the total for each state's tax agency."),
   (f"In ShopView, open work order {n}'s Finance tab (type its number in the search box at the top of the page and click its row in the results, then click the Finance tab).", "The estimate shows tax $12.00 and total $112.00."),
   ('Click "Create Invoice"; in the "New Customer Payment" window that opens, pick "Cash" in Payment Method and click "Make Payment" (closing that window with its X removes the invoice).', "The invoice is created; note its number."),
   ("In QuickBooks, open the invoice with that number: type it in the search box at the top of the page and click the Invoice row with your customer's name.", ['Its "Ship to" address is 1500 Marilla Street, Dallas, Texas.', 'Its sales tax rate is "California".', "Its sales tax is $12.00 and its total $112.00, the same as ShopView's."]),
   ('Open the "Sales Tax Liability Report" again for this year to date.', "The total for California's tax agency is $12.00 more than in step 1, and every other agency's total is unchanged: the whole tax stays on the matched rate, whatever the Ship To.")],
  "PRD review question 15: with one of the company's own rates there is no split. US only: Canadian QuickBooks has no Automated Sales Tax.", "S13-R4; PRD review answer 15", False)

n = "ST-V37-15"
new("V37-15", "A VIN merge from a work order gives the kept asset a Ship To when it has none", "SV-13633 (S7-R10)", ASSET,
  ["Sign in as a user whose role has 'Customers → View', 'Customers → Create & Edit', 'Work orders → Create & Edit' and 'App Settings' (to reach Settings → Work Orders).",
   f'Have a customer created for this test, "{n} Shop", with a saved Ship To address "{n} Yard" (3715 Main Street, Vernon, British Columbia V1T 4C5).',
   f'"{n} Shop" has two assets: "{n} Unit A" with no VIN and Ship To "{n} Yard", and "{n} Unit B" with VIN 2FMDK3GC4ABA71512 and no Ship To.',
   'Make sure "Require Review Before Completion" is off in Settings → Work Orders (it applies to the whole organization; turn it back on after the test if it was on).',
   f'Have a work order for "{n} Shop" on "{n} Unit A" created for this test, with one line whose tech story is written, not completed yet (work order {n}).'],
  [(OPENWO(n)[0], f'Work order {n} opens on "{n} Unit A".'), ('Click "Complete".', 'The "Missing Details" window opens.'), ('Type "2FMDK3GC4ABA71512" in VIN/Serial # and any number in Mileage if it is asked.', 'The VIN reads "2FMDK3GC4ABA71512".'),
   ('Click "Finish Work Order".', 'The "Warning!" window asks to merge with the already existing asset.'), ('Click "Yes" in the "Warning!" window.', "The two assets become one asset."),
   (f'Open asset "{n} Unit B" (Customers in the top menu, open its owner\'s customer page, click the Assets tab, then click the asset\'s row).', f'The asset details show "Ship To: {n} Yard": it had no Ship To, so it took the other asset\'s.')],
  "The rule names two ways to merge. Today's work order test only covers a kept asset that already has a Ship To.", "S7-R10; PO answer 45", False)

n = "ST-V37-16"
new("V37-16", "An invoiced part sale has no Change Customer", "SV-13634 (S8-N2)", START,
  [INV.replace("Work orders → Create & Edit", "Part sales → Create & Edit"), f'Have a customer created for this test, "{n} Shop", with a saved Ship To address "{n} Yard" (3716 Harvey Avenue, Kelowna, British Columbia V1Y 8D6).',
   f'Have two part sales for "{n} Shop" created for this test, each with one part sold at $100.00 and Ship To "{n} Yard": part sale {n}-1, not invoiced, and part sale {n}-2, invoiced and not paid.'],
  [(f"Open part sale {n}-1 (Parts in the top menu, then Part Sales in the left menu; clear the Status filter if it is not listed).", f"Part sale {n}-1 opens."), (CARD, 'The "Change Customer" button (the two arrows at the top right of the card) shows.'),
   (f"Open part sale {n}-2 (Parts in the top menu, then Part Sales in the left menu; clear the Status filter if it is not listed).", f"Part sale {n}-2 opens as invoiced."), (CARD, ['No "Change Customer" button shows.', f'The "Ship To" field reads "{n} Yard" and cannot be changed.'])],
  "Question 44 says any invoiced document. No test covered a part sale.", "S8-N2; PO answer 44", False)

for k, cc, st, a, z, ctry, ph, chq in (("V37-17", "Canada", "British Columbia", "3717 Ellis Street", "V1Z 3C7", "Canada", "Kelowna", "cheque"), ("V37-18", "the US", "California", "10 Frank H Ogawa Plaza", "94612", "United States", "Oakland", "check")):
    n = "ST-" + k
    new(k, f"In {cc} a refunded credit's credit memo keeps the invoice's Ship To", "SV-13639 (S13-R2)", DEV,
      [INV, ("Work at a location in Canada that is connected to a Canadian QuickBooks Online company" if ctry == "Canada" else "Work at a location in the United States that is connected to a US QuickBooks Online company") + " you can open in a second tab.",
       f'Have a customer created for this test, "{n} Shop", with a saved Ship To address "{n} Yard" at {a}, Address 2 "Unit 7", {ph}, {st} {z}, {ctry}.',
       f'Have a work order for "{n} Shop" created for this test with one line carrying one part sold at $100.00, and no labor, fees or shop supplies, whose Ship To is "{n} Yard", invoiced, paid and sent to QuickBooks (work order {n}).',
       "QuickBooks keeps a credit memo's shipping address but shows it on no screen, so a manual tester cannot see it. A developer or an automated check reads the record's own data."],
      [(f"On work order {n}'s Finance tab, click the three dots beside \"New Payment\", then \"Issue Credit\".", 'The "Issue Credit" window opens.'),
       ('Keep the part ticked with its whole quantity and pick "Issue Refund" under Outcome.', "The window shows the credit's total."), ('Pick "Cash" in Payment Method.', '"Cash" is selected.'), (f'Type "{n} part returned" in Reason.', "The reason shows."),
       ('Click "Issue Refund".', f"The credit reaches QuickBooks as a credit memo plus a {chq}."),
       ("Read the shipping address QuickBooks stores on the credit memo.", f'It holds the invoice\'s Ship To: street "{a}", Address 2 "Unit 7", city "{ph}", "{st}" by full name, "{z}" and the country {ctry}.'),
       (f"Read the {chq}'s own data.", f"The {chq} holds no Ship To address.")],
      f"Question 41: a refund is a credit memo plus a {chq}, and only the credit memo carries the Ship To. Today's test covers a store credit only. Both countries, because tax and records are sent differently.", "S13-R2; PO answer 41", False,
      auto="AUTOMATION: HOLD - not manually testable (developer/automated check only)")

json.dump(D, open(HERE + "/DRAFTS-V37.json", "w"), indent=1, ensure_ascii=False)
# V37-9, V37-17 and V37-18 can only be run by a developer/automated check (own folder, like C10007826 and C10007838), so they stay out of the manual readiness gate on purpose.
json.dump({k: {"fields": {"title": v["title"], "custom_preconds": v["preconditions"], "custom_steps": v["steps"], "custom_expected": v["expected"]}} for k, v in D.items() if "not manually testable" not in v["expected"]}, open(HERE + "/authoring/proposals.json", "w"), indent=1, ensure_ascii=False)
json.dump([{"id": k, **{f: v[f] for f in ("title", "preconditions", "steps", "expected")}} for k, v in D.items()], open(HERE + "/drafts-as-cases.json", "w"), indent=1, ensure_ascii=False)
for k, v in D.items(): print(k, v["kind"], v["section_id"], "BUILD" if v["needs_new_build"] else "-", len(v["title"]), v["title"])
