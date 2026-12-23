"""Ship To: drafts from the PO answers 50, 51, PRD Review answers 18-20 and PRD v38 (23 Dec 2026). Local files only, no TMS write."""
import json, os, re, html as H
HERE = os.path.dirname(os.path.abspath(__file__))
AUTO = "AUTOMATION: Not available on Build to test Yet - Not yet checked against a build"
e = lambda s: H.escape(s, quote=False).replace("'", "&#039;").replace('"', "&#34;")
ul = lambda i: "<ul>" + "".join(f"<li>{e(x)}</li>" for x in i) + "</ul>"
ol = lambda i: "<ol>" + "".join(f"<li>{e(x)}</li>" for x in i) + "</ol>"
def exp(rs, auto=AUTO):
    return "".join(f"<p><strong>Step {n}:</strong></p>" + ul([r] if isinstance(r, str) else r) for n, r in enumerate(rs, 1)) + f"<p></p><p>{e(auto)}</p>"
LIVE = {c["id"]: c for c in json.load(open(HERE + "/tms-live.json"))["cases"]}
PRD = "PRD v38 (Confluence 1044676610, 23 Dec 2026) "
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
HOLD = "AUTOMATION: HOLD - not manually testable (developer/automated check only)"
def small(cid, why, source, subs):
    """Wording only: the check line and marker the build verification session wrote stay as they are."""
    c = LIVE[cid]; x = c["expected"]
    for a, b in subs:
        a, b = (next(q(a) for q in (e, lambda s: s, lambda s: s.replace("'", "&#39;").replace('"', "&quot;"), lambda s: H.escape(s, quote=False)) if x.count(q(a)) == 1), e(b)); x = x.replace(a, b)
    D[str(cid)] = dict(kind="CHANGE", small=True, id=cid, title=c["title"], old_title=c["title"], refs=c["refs"], section_id=c["section_id"], old_section=c["section_id"], why=why, source=PRD + source, needs_new_build=False, preconditions=c["preconditions"], steps=c["steps"], expected=x)
ASSETTAB = "(Customers in the top menu, open its customer page, click the Assets tab, then click the asset's row)"
COMP = "Sign in as a user whose role has 'Customers → View', 'Customers → Create & Edit', 'Work orders → Create & Edit' and 'App Settings' (to reach Settings → Work Orders)."
REVIEW = 'Make sure "Require Review Before Completion" is off in Settings → Work Orders (it applies to the whole organization; turn it back on after the test if it was on).'
def complete(w, unit, vin):
    return [(OPENWO(w)[0], f'Work order {w} opens on "{unit}".'), ('Click "Complete".', 'The "Missing Details" window opens.'), (f'Type "{vin}" in VIN/Serial #.', f'The VIN reads "{vin}".'),
            ("Type any number in Mileage if it is asked.", "Mileage shows the number, or is not asked.")]
def twounits(n, sh, a, b): return f'"{sh}" has two assets: "{n} Unit A" with no VIN and {a}, and "{n} Unit B" with VIN {b}.'
WO = lambda n: f'Have a work order for "{n} Shop" on "{n} Unit A" created for this test, with one line whose tech story is written, not completed yet (work order {n}).'

# ---- question 51: completing a work order never merges the two assets ----
n = "ST-S7-21"; v = "2FMDK3GC4ABA72102"
change(10005890, "Completing a work order with another asset's VIN keeps both Ship Tos", "SV-13633 (S7-R10)", ASSET,
  [COMP, f'Have a customer created for this test, "{n} Shop", with two saved Ship To addresses, "{n} Yard A" (721 Main Street, Vernon, British Columbia V1T 4A8) and "{n} Yard B" (821 Main Street, Vernon, British Columbia V1T 4B8).',
   twounits(n, f"{n} Shop", f'Ship To "{n} Yard A"', f'{v} and Ship To "{n} Yard B"'), REVIEW, WO(n)],
  complete(n, f"{n} Unit A", v) + [('Click "Finish Work Order".', 'The "Warning!" window says the VIN/Serial # already exists for this customer and asks to merge with the already existing asset.'),
   ('Click "Yes" in the "Warning!" window.', f'The work order moves to "{n} Unit B".'),
   (f'Open the customer page of "{n} Shop" (Customers in the top menu, then click the name).', "The customer page opens."),
   ("Click the Assets tab.", f'Both "{n} Unit A" and "{n} Unit B" are listed: the two assets were not merged.'),
   (f'Click the row of "{n} Unit A".', f'The asset details show "Ship To: {n} Yard A".'),
   (f'Open asset "{n} Unit B" {ASSETTAB}.', f'The asset details show "Ship To: {n} Yard B".')],
  "It expected the two assets to become one. Chris answered question 51: completing a work order moves it to the other asset, and the two assets stay. The hold comes off.", "S7-R10; PO answer 51", False)

n = "ST-V37-15"; v = "2FMDK3GC4ABA71512"
change(10007903, "Completing a work order with another asset's VIN gives that asset no Ship To", "SV-13633 (S7-R10)", ASSET,
  [COMP, f'Have a customer created for this test, "{n} Shop", with a saved Ship To address "{n} Yard" (3715 Main Street, Vernon, British Columbia V1T 4C5).',
   twounits(n, f"{n} Shop", f'Ship To "{n} Yard"', f"{v} and no Ship To"), REVIEW, WO(n)],
  complete(n, f"{n} Unit A", v) + [('Click "Finish Work Order".', 'The "Warning!" window says the VIN/Serial # already exists for this customer and asks to merge with the already existing asset.'),
   ('Click "Yes" in the "Warning!" window.', f'The work order moves to "{n} Unit B".'),
   (f'Open asset "{n} Unit B" {ASSETTAB}.', "The asset details show no Ship To: the assets were not merged, so it took nothing from the other asset."),
   (f'Open asset "{n} Unit A" {ASSETTAB}.', f'The asset is still there and its details show "Ship To: {n} Yard".')],
  "It expected the other asset to take the Ship To. With no merge (question 51) it takes nothing. The hold comes off.", "S7-R10; PO answer 51", False)

n = "ST-V38-6"; v = "2FMDK3GC4ABA73806"
new("V38-6", "Completing a work order with another customer's VIN does not merge assets", "SV-13633 (S7-R10)", ASSET,
  [COMP, f'Have a customer created for this test, "{n} Shop", with a saved Ship To address "{n} Yard" (3806 Main Street, Vernon, British Columbia V1T 4D6) and an asset "{n} Unit A" with no VIN and Ship To "{n} Yard".',
   f'Have another customer created for this test, "{n} Owner", with an asset "{n} Unit B" with VIN {v} and no Ship To.', REVIEW, WO(n)],
  complete(n, f"{n} Unit A", v) + [('Click "Finish Work Order".', f'The "Warning!" window says the VIN already exists for another customer and names "{n} Owner".'),
   ('Click "Add To Customer".', 'The button now reads "Are You Sure?".'), ('Click "Are You Sure?".', f'The work order moves to "{n} Unit B".'),
   (f'Open the customer page of "{n} Shop" (Customers in the top menu, then click the name).', "The customer page opens."),
   ("Click the Assets tab.", f'Both "{n} Unit A" and "{n} Unit B" are listed: the two assets were not merged.'),
   (f'Click the row of "{n} Unit A".', f'The asset details show "Ship To: {n} Yard".')],
  "Same rule, for a VIN that belongs to another customer's asset. No test covered it.", "S7-R10 (\"does not merge the two assets\"); change log v38", False)

# ---- review question 20: Add To Customer in Edit Asset ----
def addto(k, title, shopaddr, unitA, unitB, res, why):
    n = "ST-" + k; v = "2FMDK3GC4ABA738" + f"{int(k[4:]):02d}"
    new(k, title, "SV-13633 (S7-R10, S7-R4)", ASSET,
      [CC + ", and can open Edit Asset.", f'Have a customer created for this test, "{n} Shop", ' + shopaddr.format(n=n) + f' and an asset "{n} Unit A" with VIN 2FMDK3GC4ABA739{int(k[4:]):02d} and ' + unitA.format(n=n) + ".",
       f'Have another customer created for this test, "{n} Owner", with a saved Ship To address "{n} Owner Yard" (39{int(k[4:]):02d} Main Street, Vernon, British Columbia V1T 4E{int(k[4:])}) and an asset "{n} Unit B" with VIN {v} and Ship To "{n} Owner Yard".'],
      [(f'Open asset "{n} Unit A" {ASSETTAB}.', res[0].format(n=n)), ('Click the edit icon beside the asset\'s name (the "Edit Asset" window opens).', "The Edit Asset window opens."),
       (f'Change the VIN to "{v}".', f'The VIN reads "{v}".'), ('Click "Save".', f'The "Warning!" window says the VIN already exists for another customer and names "{n} Owner".'),
       ('Click "Add To Customer".', 'The button now reads "Are You Sure?".'), ('Click "Are You Sure?".', "The change is saved."),
       (f'Open the customer page of "{n} Shop" (Customers in the top menu, then click the name).', "The customer page opens."),
       ("Click the Assets tab.", f'"{n} Unit B" is listed and "{n} Unit A" is not: the edited asset was merged into the asset that already had the VIN.'),
       (f'Click the row of "{n} Unit B".', res[1].format(n=n)),
       (f'Open asset "{n} Unit B" from the customer page of "{n} Owner" {ASSETTAB}.', res[2].format(n=n))],
      why, "S7-R10, S7-R4, S7-R8; PRD Review answer 20", False)
addto("V38-4", "Add To Customer in Edit Asset keeps the edited asset's Ship To", 'with a saved Ship To address "{n} Yard" (3804 Main Street, Vernon, British Columbia V1T 4D4)', 'Ship To "{n} Yard"', None,
  ['The asset details show "Ship To: {n} Yard".', 'The asset details show "Ship To: {n} Yard": the asset had no Ship To for this customer, so it took the edited asset\'s.', 'The asset details still show "Ship To: {n} Owner Yard": the other customer\'s own choice did not change.'],
  "Chris wrote \"Add To Customer\" into the merge rule. No test covered it.")
addto("V38-5", "Add To Customer never brings the other customer's Ship To", 'with no saved Ship To address,', 'no Ship To', None,
  ["The asset details show no Ship To.", "The asset details show no Ship To: another customer's address is never used for this customer.", 'The asset details still show "Ship To: {n} Owner Yard".'],
  "The other half of the same rule: nothing to take, so nothing shows, and the other customer's address must not leak in.")

# ---- question 50: the message shows once ----
def off(k, title, ref, sec, sale, a1, z):
    n = "ST-" + k; thing = "part sale" if sale else "work order"
    role = INV.replace("Work orders → Create & Edit", "Part sales → Create & Edit") if sale else INV
    openit = (f"Open part sale {n} (Parts in the top menu, then Part Sales in the left menu; clear the Status filter if it is not listed).", 'The part sale shows "Create Invoice".') if sale else \
             (f"Open work order {n}'s Finance tab (type its number in the search box at the top of the page and click its row in the results, then click the Finance tab).", 'The Finance tab shows "Create Invoice".')
    new(k, title, ref, sec,
      [role, "Work at a location whose own tax rate is 5%; below it is called the location's tax.", f'Have a tax created for this test, "{n} HST" at 12%, with Tax Labor, Tax Parts and Tax Shop Supplies all on.',
       f'Have a customer created for this test, "{n} Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "{n} Yard" ({a1}, Kelowna, British Columbia {z}) with Taxes "{n} HST".',
       (f'Have a part sale for "{n} Shop" created for this test with one part sold at $100.00, no fees or discounts, ready to invoice, whose Ship To reads "This customer" (part sale {n}).' if sale else
        f'Have a work order for "{n} Shop" created for this test with one line carrying one part sold at $100.00, and no labor, fees, discounts or shop supplies, Complete and ready to invoice, whose Ship To reads "This customer" (work order {n}).')],
      [openit, (CARD, 'The "Ship To" field reads "This customer".'), ('Click the "Ship To" field.', f'The list shows "{n} Yard" (the saved addresses load only while the internet is on).'),
       ("Turn off your computer's internet connection (for example, turn Wi-Fi off).", "The computer is offline."),
       (f'Pick "{n} Yard" in the "Ship To" field.', f'The "Ship To" field reads "{n} Yard". The change waits for the connection.'),
       ('Click "Create Invoice".', ["No invoice is created.", 'The message reads "Invoice not created. The Ship To change is waiting for a connection."']),
       ("Turn the internet connection back on. Do not reload the page.", f'The "Ship To" field still reads "{n} Yard".'),
       ('Click "Create Invoice" again.', ["The message does not show a second time.", 'The invoice is created and the "New Customer Payment" window opens.']),
       ('Pick "Cash" in Payment Method.', '"Cash" is selected.'), ('Click "Make Payment" (closing the window with its X would remove the invoice).', f"The {thing} is invoiced and paid."),
       (CARD, [f'The "Ship To" field reads "{n} Yard" and is read-only.', f'The invoice has the tax "{n} HST" $12.00 and a total of $112.00.'])],
      f"Chris answered question 50: the message shows once and the next click creates the invoice. No {thing} test covered the next click.", "S5-E3; PO answer 50", True)
off("V38-1", "After the no-connection message, the next Create Invoice click works", "SV-13631 (S5-E3)", CARDS, False, "3801 Water Street", "V1Z 4A1")
off("V38-2", "On a part sale, Create Invoice works after the no-connection message", "SV-13631 (S5-E3)", CARDS, True, "3802 Water Street", "V1Z 4A2")

n = "ST-V38-3"
new("V38-3", "Continue shows the not-created message once, then creates the invoice", "SV-13631 (S5-E3)", DEV,
  [INV, f'Have a tax created for this test, "{n} HST" at 12%, with Tax Labor, Tax Parts and Tax Shop Supplies all on.',
   f'Have a customer created for this test, "{n} Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "{n} Yard" (3803 Water Street, Kelowna, British Columbia V1Z 4A3) with Taxes "{n} HST".',
   f'Have two work orders for "{n} Shop" created for this test, each with one line carrying one part sold at $100.00 and a work order discount of $150.00, Complete and ready to invoice, whose Ship To reads "This customer" (work orders {n}-1 and {n}-2).',
   'This check needs a Ship To change that is still saving when "Continue" is clicked and then fails, or loses its connection, which a tester cannot cause by hand.'],
  [(f'In work order {n}-1\'s "Discount exceeds subtotal" window, click "Continue" while a change of the Ship To to "{n} Yard" is saving and then fails.', ["No invoice is created.", 'The message reads "Invoice not created. The Ship To change could not be saved."', 'The "Ship To" field goes back to "This customer".']),
   ('Click "Continue" again (click "Create Invoice" first if the window closed).', ["The message does not show a second time.", 'The invoice is created with "This customer", the Ship To the field shows.']),
   (f'In work order {n}-2\'s "Discount exceeds subtotal" window, click "Continue" while a change of the Ship To to "{n} Yard" waits for a connection.', ["No invoice is created.", 'The message reads "Invoice not created. The Ship To change is waiting for a connection."']),
   ("Bring the connection back.", f'The "Ship To" field still reads "{n} Yard".'),
   ('Click "Continue" again (click "Create Invoice" first if the window closed).', ["The message does not show a second time.", f'The invoice is created with "{n} Yard", the Ship To the field shows.'])],
  "The same answer, for Continue in the \"Discount exceeds subtotal\" window. Today's Continue test stops at the message.", "S5-E3; PO answer 50", True, auto=HOLD)

n = "ST-V37-9"
change(10007897, "Create Invoice shows once why the Ship To did not save, then creates it", "SV-13631 (S5-E3)", DEV,
  [INV, f'Have a customer created for this test, "{n} Shop", with a saved Ship To address "{n} Yard" (3709 Water Street, Kelowna, British Columbia V1Z 3B9).',
   f'Have a work order and a part sale for "{n} Shop" created for this test, each with one part sold at $100.00 and no fees or discounts, ready to invoice, whose Ship To reads "This customer" (work order {n}-1, part sale {n}-2).',
   "This check needs a Ship To change that fails to save, which a tester cannot cause by hand."],
  [s for w, on in ((f"work order {n}-1", ""), (f"part sale {n}-2", " on the part sale")) for s in (
   (f'On {w}, change the Ship To to "{n} Yard" while the save is made to fail.', 'The app\'s standard error toast shows and the "Ship To" field goes back to "This customer".'),
   (f'Click "Create Invoice"{on}.', ["No invoice is created.", 'The message reads "Invoice not created. The Ship To change could not be saved."']),
   (f'Click "Create Invoice"{on} again.', ["The message does not show a second time.", 'The invoice is created with "This customer", the Ship To the field shows.']))],
  "It stopped at the message. Chris answered question 50: the next click creates the invoice, so that click is now part of it.", "S5-E3; PO answer 50", True, auto=HOLD)

# ---- review question 18: the "Used before" line hides only while it names the tax picked now ----
def taxes(n): return f'Have two taxes created for this test: "{n} HST" at 12% and "{n} Other" at 7%.'
def addwin(n, a1, z, last): return opencust(n) + [SHIP, ADD] + fill(f"{n} Yard", a1, z, zr=last)
n = "ST-V38-7"; z = "V1Z 4A7"
new("V38-7", "The Used before line shows when it names another tax than the one filled in", "SV-13630 (S4-R3, S4-R2)", TAXA,
  [CU + ".", taxes(n), f'Have a customer created for this test, "{n} Owner", with two Estimate work orders created for this test, the only documents with a Ship To in {z}: first one whose one-off Ship To is 3807 Quarry Lane, Kelowna, British Columbia {z} with Taxes "{n} HST", then, after it, one whose one-off Ship To is 4807 Quarry Lane, Kelowna, British Columbia {z} with Taxes "{n} Other" (so it is the most recently updated).',
   f'Have another customer created for this test, "{n} Shop", in Canada.'],
  addwin(n, "3807 Quarry Lane", z, [f'Taxes reads "{n} HST (12%)", pre-selected: this street was last used with it.', f'A gray line under Taxes reads "Used before in {z}: {n} Other (7%)".']),
  "Chris answered review question 18: the line hides only while it names the tax picked now. Here it names another tax, so it must show.", "S4-R3, S4-R2; PRD Review answer 18", False)
n = "ST-V38-8"; z = "V1Z 4A8"
new("V38-8", "The Used before line goes away when you pick the tax it names", "SV-13630 (S4-R3)", TAXA,
  [CU + ".", taxes(n), f'Have a customer created for this test, "{n} Owner", with an Estimate work order whose one-off Ship To is 3808 Quarry Lane, Kelowna, British Columbia {z} with Taxes "{n} HST"; it is the only document with a Ship To in {z}.',
   f'Have another customer created for this test, "{n} Shop", in Canada.'],
  addwin(n, "4808 Water Street", z, ['Taxes reads "Default Tax Settings".', f'A gray line under Taxes reads "Used before in {z}: {n} HST (12%)".']) +
  [(f'Pick "{n} HST (12%)" in Taxes.', [f'Taxes reads "{n} HST (12%)".', "The gray line is gone: it names the tax that is picked now."]),
   (f'Pick "{n} Other (7%)" in Taxes.', [f'Taxes reads "{n} Other (7%)".', f'The gray line shows again: "Used before in {z}: {n} HST (12%)".'])],
  "The same answer: picking the tax by hand hides the line too, not only when the app filled it in.", "S4-R3; PRD Review answer 18", True)
n = "ST-V38-9"; z = "V1Z 4A9"
new("V38-9", "Edit Address hides the Used before line while its own tax is the one named", "SV-13630 (S4-R3)", TAXA,
  [CU + ".", taxes(n), f'Have a customer created for this test, "{n} Owner", with an Estimate work order whose one-off Ship To is 3809 Quarry Lane, Kelowna, British Columbia {z} with Taxes "{n} HST"; it is the only document with a Ship To in {z}.',
   f'Have another customer created for this test, "{n} Shop", with a saved Ship To address "{n} Yard" at 4809 Water Street, Kelowna, British Columbia {z}, with Taxes "{n} HST".'],
  opencust(n) + [SHIP, EDIT(f"{n} Yard"), ("Look under Taxes for about 3 seconds.", [f'Taxes reads "{n} HST (12%)".', f'No "Used before in {z}" line shows: it would name the tax that is picked now.']),
   (f'Pick "{n} Other (7%)" in Taxes.', [f'Taxes reads "{n} Other (7%)".', f'A gray line under Taxes now reads "Used before in {z}: {n} HST (12%)".'])],
  "The same answer names Edit Address too. No test opened an address that already has the tax the line names.", "S4-R3; PRD Review answer 18", True)

small(10007895, "Only the reason in the last result: the line hides because it names the tax picked now, not because the app filled it in. What the tester does and sees stays the same.", "S4-R3; PRD Review answer 18",
  [("The gray line is hidden again: it is hidden while the pre-selected tax is selected.", "The gray line is hidden again: it is hidden while it names the tax that is selected now.")])
small(10005674, "Only the reason in step 2: it now says assets merge from Edit Asset, as v38 does. What the tester does and sees stays the same.", "S7-R10; PO answer 51",
  [("two assets become one only when a VIN is changed to one another asset of the customer already has.", "two assets become one only when the VIN is changed here to one another asset already has.")])

if __name__ == "__main__":
    json.dump(D, open(HERE + "/DRAFTS-V38.json", "w"), indent=1, ensure_ascii=False)
    json.dump({k: {"fields": {"title": v["title"], "custom_preconds": v["preconditions"], "custom_steps": v["steps"], "custom_expected": v["expected"]}} for k, v in D.items() if "not manually testable" not in v["expected"]}, open(HERE + "/authoring/proposals.json", "w"), indent=1, ensure_ascii=False)
    json.dump([{"id": k, **{f: v[f] for f in ("title", "preconditions", "steps", "expected")}} for k, v in D.items()], open(HERE + "/drafts-as-cases.json", "w"), indent=1, ensure_ascii=False)
    for k, v in D.items(): print(k, v["kind"], v["section_id"], "BUILD" if v["needs_new_build"] else "-", len(v["title"]), v["title"])
