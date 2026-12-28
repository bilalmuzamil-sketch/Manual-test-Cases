"""Ship To: 24 new tests from the PO's answers to PRD Review questions 21, 22, 23 (28 Dec 2026), PRD v43. List A of CHANGE-LIST.md. QA lead's yes: 28 Dec 2026.
All 24 describe behaviour the PO confirmed as already built. No existing test is changed."""
import json, os, html as H
HERE = os.path.dirname(os.path.abspath(__file__))
AUTO = "AUTOMATION: Not available on Build to test Yet - Not yet checked against a build"
e = lambda s: H.escape(s, quote=False).replace("'", "&#039;").replace('"', "&#34;")
ul = lambda i: "<ul>" + "".join(f"<li>{e(x)}</li>" for x in i) + "</ul>"
ol = lambda i: "<ol>" + "".join(f"<li>{e(x)}</li>" for x in i) + "</ol>"
exp = lambda rs: "".join(f"<p><strong>Step {n}:</strong></p>" + ul([r] if isinstance(r, str) else r) for n, r in enumerate(rs, 1)) + f"<p></p><p>{e(AUTO)}</p>"
D = {}
def new(k, title, refs, sec, pre, sr, source):
    assert len(title) <= 80 and ";" not in title, (k, len(title), title)
    D["V43-%d" % k] = dict(kind="NEW", title=title, refs=refs, section_id=sec, preconditions=ul(pre), steps=ol([s for s, _ in sr]), expected=exp([r for _, r in sr]), source="PRD v43 " + source)
ADDR, TAXA, CARDS, PICK, START, DOCTAX, EDITD, DOCS, LOG = 10000173, 10000174, 10000175, 10000176, 10000178, 10000179, 10000180, 10000181, 10000182
ROLE = lambda *r, extra="": "Sign in as a user whose role has " + ", ".join(f"'{x}'" for x in r[:-1]) + f" and '{r[-1]}'{extra}."
V, CE, WOE, WOD, PSE, IV, IE, FD = 'Customers → View', 'Customers → Create & Edit', 'Work orders → Create & Edit', 'Work orders → Delete', 'Part sales → Create & Edit', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit', 'See Financial Data'
TAXSET = " (to reach Settings → Taxes)"
NCON = 'Make sure "Internal Work Orders" is on in Settings → Work Orders (it applies to the whole organization; turn it off again after the test if it was off), and that Settings → Internal Work Orders has at least one No Charge category that does not ask for the original work order.'
INON = 'Make sure "Internal Work Orders" is on in Settings → Work Orders (it applies to the whole organization; turn it off again after the test if it was off).'
NCHOW = 'To make it: create a work order with one line; click its three dots, then "Convert to No Charge", pick a category and click "Convert to No Charge"; pick the Ship To; mark the line Complete; then click "Close Work Order". Its status reads Closed.'
INHOW = 'To make it: create a work order for that customer (it is Internal by itself) with one line; pick the Ship To; mark the line Complete; then click "Close Work Order". Its status reads Closed.'
INCUST = 'whose Edit Customer window has "Internal customer" ticked (the last field)'
TWOTAB = "The second browser tab plays the other user."
OPENWO = lambda w: f"Open work order {w} (type its number in the search box at the top of the page and click its row in the results)."
FINWO = lambda w: f"Open work order {w}'s Finance tab (type its number in the search box at the top of the page and click its row in the results, then click the Finance tab)."
OPENPS = lambda w: f"Open part sale {w} (Parts in the top menu, then Part Sales in the left menu; clear the Status filter if it is not listed)."
CARD = "Look at the Customer card at the left of the page (on a computer it is already open)."
CUST = lambda n: f'Open the customer page of "{n}" (Customers in the top menu, then click the name; type it in Search if it is not listed).'
EDITC = 'Click the edit icon at the top right of the customer card (the "Edit Customer" window opens).'
SHIPF = 'Click the "Ship To" field.'
PRINT = 'Click the print icon ("Print") on the Finance tab; the PDF opens in a new tab.'
REOPEN = 'Click the three dots at the top right of the Finance tab, then "Reopen Work Order", then "Reopen Work Order" in the window that asks.'
LOGW = 'Click the three dots at the top right of the work order (on its Lines tab), then "Audit Log" (the "Work Order Log" window opens).'
TAXDEL = 'Click "Delete", then "Delete" again in the window that asks "Are you sure you want to delete this tax?".'
OWNQ = 'The question "This is the customer\'s own address. Use This customer instead?" shows, with "Keep This Address" and "Use This Customer".'
LEGACY = lambda s: f'Make sure the switch "Legacy invoice layout" is {s} in Settings → Invoice tab (it applies to the whole organization).'
RO = lambda y: f'The "Ship To" field reads "{y}" and cannot be changed: no list opens when you click it. (If a message shows on that click, its wording is not part of this test.)'
def typed(name, street, city, prov, z, zres=None, a2=None):
    r = []
    if name: r += [(f'Type "{name}" in Name.', f'Name shows "{name}".')]
    r += [(f'Type "{street}" in Address 1.', f'Address 1 shows "{street}".')]
    if a2: r += [("Click the + beside Address 1.", 'An "Address 2" field shows.'), (f'Type "{a2}" in Address 2.', f'Address 2 shows "{a2}".')]
    return r + [(f'Type "{city}" in City.', f'City shows "{city}".'), (f'Pick "{prov}" in State/Province.', f'State/Province shows "{prov}".'), (f'Type "{z}" in ZIP/Postal Code.', zres or f'ZIP/Postal Code shows "{z}".')]
BC = "British Columbia"
OPENADD = [(SHIPF, "The Ship To list opens."), ('Click "Add Address".', 'The "Add Address" window opens.')]
CUSTADD = lambda n: [(CUST(n), "The customer page opens."), (EDITC, "The Edit Customer window opens.")] + OPENADD

# ===== Question 21: a closed No Charge or Internal work order follows the invoiced rules
n = "ST-V43-1"
new(1, "A reopened No Charge work order's Ship To can be changed again", "SV-13631 (S5-N3)", CARDS,
    [ROLE(V, WOE, WOD, IV, IE, FD), NCON, f'Have a customer created for this test, "{n} Shop", with two saved Ship To addresses: "{n} Yard" at 4301 Ellis Street, Kelowna, {BC} V1Y 4A1, and "{n} Depot" at 5301 Ellis Street, Kelowna, {BC} V1Y 5A1.',
     f'Have a closed No Charge work order for "{n} Shop" created for this test whose Ship To is "{n} Yard" (work order {n}). {NCHOW}'],
    [(OPENWO(n), f"Work order {n} opens with the status Closed and a No Charge badge."), ('Click the "Ship To" field on the Customer card at the left of the page.', RO(f"{n} Yard")),
     ("Click the Finance tab.", "The Finance tab shows the No Charge document."), (REOPEN, "The work order is back to Complete."),
     (CARD, f'The "Ship To" field still reads "{n} Yard" and can be opened.'), (f'Pick "{n} Depot" in the "Ship To" field.', f'The field reads "{n} Depot".')], "S5-N3, State by action")
n = "ST-V43-2"
new(2, "A reopened Internal work order's Ship To can be changed again", "SV-13631 (S5-N3)", CARDS,
    [ROLE(V, WOE, WOD, IV, IE, FD), INON, f'Have a customer created for this test, "{n} Fleet", {INCUST}, with two saved Ship To addresses: "{n} Yard" at 4302 Ellis Street, Kelowna, {BC} V1Y 4A2, and "{n} Depot" at 5302 Ellis Street, Kelowna, {BC} V1Y 5A2.',
     f'Have a closed Internal work order for "{n} Fleet" created for this test whose Ship To is "{n} Yard" (work order {n}). {INHOW}'],
    [(OPENWO(n), f"Work order {n} opens with the status Closed and an Internal badge."), ('Click the "Ship To" field on the Customer card at the left of the page.', RO(f"{n} Yard")),
     ("Click the Finance tab.", "The Finance tab shows the Internal document."), (REOPEN, "The work order is back to Complete."),
     (CARD, f'The "Ship To" field still reads "{n} Yard" and can be opened.'), (f'Pick "{n} Depot" in the "Ship To" field.', f'The field reads "{n} Depot".')], "S5-N3, State by action")
n = "ST-V43-3"
new(3, "Update All does not list or change a closed work order", "SV-13636 (S10-R2)", EDITD,
    [ROLE(V, CE, WOE, IV, IE, FD), NCON, f'Have a customer created for this test, "{n} Shop", with a saved Ship To address "{n} Yard" at 4303 Richter Street, Kelowna, {BC} V1Y 4A3.',
     f'Have an Estimate work order for "{n} Shop" created for this test whose Ship To is "{n} Yard" (work order {n}-1).',
     f'Have a closed No Charge work order for "{n} Shop" created for this test whose Ship To is "{n} Yard" (work order {n}-2). {NCHOW}'],
    [(CUST(n + " Shop"), "The customer page opens."), (EDITC, "The Edit Customer window opens."), (SHIPF, "The Ship To list opens."), (f'Click the edit icon of "{n} Yard".', 'The "Edit Address" window opens.'),
     ('Change Address 1 to "5303 Richter Street".', 'Address 1 reads "5303 Richter Street".'),
     ('Click "Save" in the Edit Address window.', [f'The question reads "1 open estimate uses {n} Yard. Update it too?".', f"Work order {n}-1 is listed; the closed work order {n}-2 is not listed."]),
     ('Click "Update All".', "The Edit Address window closes."), ('Click "Save" in the Edit Customer window.', "The window closes."),
     (OPENWO(n + "-1"), f'The line under "{n} Yard" on the Customer card reads "5303 Richter Street, Kelowna".'),
     (OPENWO(n + "-2"), f'It is still Closed and the line under "{n} Yard" on the Customer card still reads "4303 Richter Street, Kelowna".')], "S10-R2, S10-R4")
n = "ST-V43-4"
new(4, "A closed work order's Ship To no longer blocks deleting its tax", "SV-13635 (S9-E1)", DOCTAX,
    [ROLE(V, WOE, IV, IE, FD, 'App Settings', extra=TAXSET), NCON, f'Have a tax created for this test, "{n} Used" at 12%.',
     f'Have a customer created for this test, "{n} Shop", with a saved Ship To address "{n} Yard" at 4304 Gordon Drive, Kelowna, {BC} V1Y 4A4, with Taxes "{n} Used".',
     f'Have a closed No Charge work order for "{n} Shop" created for this test whose Ship To is "{n} Yard" (work order {n}). {NCHOW}', f'No other work order or part sale uses "{n} Used".'],
    [("Open Settings → Taxes (click your location name and initials at the top right, then Settings, then Taxes in the left menu).", f'"{n} Used" is listed.'),
     (f'Click "{n} Used".', 'The "Edit Tax" window opens and its "Delete" button can be clicked (it is not greyed out).'), (TAXDEL, "The tax is deleted and is no longer listed."),
     (OPENWO(n), f'Work order {n} opens, still Closed, and its "Ship To" field still reads "{n} Yard".')], "S9-E1")
n = "ST-V43-5"
new(5, "A closed work order allows no Change Customer until it is reopened", "SV-13634 (S8-N2 S8-R4)", START,
    [ROLE(V, WOE, WOD, IV, IE, FD), NCON, f'Have two customers created for this test: "{n} Old", with a saved Ship To address "{n} Old Yard" (4305 Harvey Avenue, Kelowna, {BC} V1Y 4A5), and "{n} New", with a saved Ship To address "{n} New Yard" (5305 Harvey Avenue, Kelowna, {BC} V1Y 5A5), its default Ship To, and with a contact (the "Change Customer" window lists only customers that have a contact).',
     f'Have a closed No Charge work order for "{n} Old" created for this test whose Ship To is "{n} Old Yard" (work order {n}). {NCHOW}'],
    [(OPENWO(n), f"Work order {n} opens as Closed."), (CARD, [f'"Change Customer" (the two arrows at the top right of the card) is missing, or is greyed out and does nothing when clicked.', f'The "Ship To" field reads "{n} Old Yard".']),
     ("Click the Finance tab.", "The Finance tab shows the No Charge document."), (REOPEN, "The work order is back to Complete."),
     ('Click "Change Customer" (the two arrows at the top right of the Customer card).', 'The "Change Customer" window opens.'), (f'Pick "{n} New" in the Customer field of the "Change Customer" window.', f'"{n} New" is picked.'),
     ('Click "Update Customer".', [f'The customer reads "{n} New".', f'The "Ship To" field reads "{n} New Yard", the new customer\'s default.'])], "S8-N2, S8-R4")
def doc(k, title, kind, layout, a, b):
    n = f"ST-V43-{k}"; nc = kind == "No Charge"; c = n + (" Shop" if nc else " Fleet")
    new(k, title, "SV-13637 (S11-R7 S11-R2)", DOCS,
        [ROLE(V, WOE, IV, IE, FD), LEGACY(layout), NCON if nc else INON,
         f'Have a customer created for this test, "{c}"{"" if nc else ", " + INCUST}, whose own address is 1100 Ellis Street, Kelowna, {BC} V1Y 1Z1, Canada, with a saved Ship To address "{n} Yard" at {a} Water Street, Kelowna, {BC} {b}, Contact Phone 250-555-0143.',
         f'Have a closed {kind} work order for "{c}" created for this test whose Ship To is "{n} Yard" (work order {n}). {NCHOW if nc else INHOW}'],
        [(FINWO(n), f"The work order is Closed and its {kind} document shows."),
         (PRINT, [f'The document is headed "{kind} Work Order" and its number.', f'A block headed "Ship To" prints "{n} Yard", "{a} Water Street", a city line with "Kelowna", "{BC}" and "{b}", and the phone "250-555-0143".', "No printed block overlaps another and nothing in the Ship To block is cut off."])], "S11-R7, S11-R2")
doc(6, "A modern No Charge work order document prints the Ship To", "No Charge", "off", "4306", "V1Y 4A6")
doc(7, "A modern Internal work order document prints the Ship To", "Internal", "off", "4307", "V1Y 4A7")
doc(8, "A legacy Internal work order document prints the Ship To", "Internal", "on", "4308", "V1Y 4A8")
n = "ST-V43-9"
new(9, "Reopening a closed work order whose Ship To tax was deleted shows no message", "SV-13634 (S8-R5), SV-13635 (S9-E1 S9-R3)", START,
    [ROLE(V, WOE, WOD, IV, IE, FD, 'App Settings', extra=TAXSET), "That user can also open the Work Order Log (the Roles screen shows no separate switch for it).", NCON, f'Have a tax created for this test, "{n} HST" at 12%.',
     f'Have a customer created for this test, "{n} Shop", with a saved Ship To address "{n} Yard" at 4309 Gordon Drive, Kelowna, {BC} V1Y 4A9, with Taxes "{n} HST".',
     f'Have a closed No Charge work order for "{n} Shop" created for this test whose Ship To is "{n} Yard" (work order {n}). {NCHOW}', f'No other work order or part sale uses "{n} HST".'],
    [("Open Settings → Taxes (click your location name and initials at the top right, then Settings, then Taxes in the left menu).", f'"{n} HST" is listed.'), (f'Click "{n} HST".', 'The "Edit Tax" window opens.'), (TAXDEL, "The tax is deleted and is no longer listed."),
     (FINWO(n), "The work order is Closed and its No Charge document shows."), (REOPEN, ["The work order is back to Complete.", 'The only message is the green one that the work order was reopened: no "Tax changed" message shows.']),
     (CARD, f'The "Ship To" field still reads "{n} Yard".'), (LOGW, "The log has no tax change entry from the reopening and no entry about the deleted tax.")], 'S8-R5 with "Closed": "its Ship To follows the same rules as on an Invoiced document"')
n = "ST-V43-10"
new(10, "Deleting a saved address leaves a closed work order's Ship To unchanged", "SV-13636 (S10-R7), SV-13631 (S5-E1)", EDITD,
    [ROLE(V, CE, WOE, IV, IE, FD), NCON, LEGACY("off"), f'Have a customer created for this test, "{n} Shop", whose own address is 1100 Ellis Street, Kelowna, {BC} V1Y 1Z1, Canada, with a saved Ship To address "{n} Yard" at 4310 Pandosy Street, Kelowna, {BC} V1Y 4B1.',
     f'Have a closed No Charge work order for "{n} Shop" created for this test whose Ship To is "{n} Yard" (work order {n}). {NCHOW}', f'No other work order or part sale uses "{n} Yard".'],
    [(CUST(n + " Shop"), "The customer page opens."), (EDITC, "The Edit Customer window opens."), (SHIPF, f'The list shows "{n} Yard" with an edit icon.'), (f'Click the edit icon of "{n} Yard".', 'The "Edit Address" window opens with a red "Delete" at the bottom left.'),
     ('Click "Delete".', f'The confirmation reads "Are you sure you want to delete the Ship To address "{n} Yard"? Documents that already use it keep it."'), ('Click "Delete" in the Delete Address window.', f'"{n} Yard" leaves the list.'), ('Click "Save" in the Edit Customer window.', "The window closes."),
     (OPENWO(n), [f"Work order {n} opens, still Closed.", f'Its "Ship To" field still reads "{n} Yard" with "4310 Pandosy Street, Kelowna" under it.']), ("Click the Finance tab.", "The Finance tab shows the No Charge document."),
     (PRINT, f'The Ship To block prints "{n} Yard" and "4310 Pandosy Street".')], "S10-R7, S5-E1")

# ===== Question 22: where the customer's-own-address question stays
n = "ST-V43-11"
new(11, "Keep This Address saves the customer's own address on a work order", "SV-13629 (S3-R17 S3-R18)", ADDR,
    [ROLE(V, CE, WOE), f'Have a customer created for this test, "{n} Shop", whose own address is 4311 Bernard Avenue, Kelowna, {BC} V1Y 4B2, Canada, with no Address 2 and no saved Ship To addresses.', f'Have an Estimate work order for "{n} Shop" created for this test (work order {n}).'],
    [(OPENWO(n), f'Work order {n} opens and its "Ship To" field reads "This customer".')] + OPENADD + typed(f"{n} Front Gate", "4311 Bernard Avenue", "Kelowna", BC, "V1Y 4B2") +
    [('Make sure "Save to this customer\'s Ship To addresses" is ticked.', "The box is ticked."), ('Click "Save".', OWNQ), ('Click "Keep This Address".', f'The window closes and the "Ship To" field reads "{n} Front Gate".'),
     ("Reload the page.", f'The "Ship To" field still reads "{n} Front Gate".'), (SHIPF, f'"{n} Front Gate" is in the list as a saved address of the customer.')], "S3-R17, S3-R18")
n = "ST-V43-12"
new(12, "Editing a one-off Ship To into the customer's own address asks first", "SV-13629 (S3-R17 S3-R18), SV-13631 (S5-R7)", ADDR,
    [ROLE(V, CE, WOE), f'Have a customer created for this test, "{n} Shop", whose own address is 4312 Bernard Avenue, Kelowna, {BC} V1Y 4B3, Canada, with no Address 2.',
     f'Have an Estimate work order for "{n} Shop" created for this test with a one-off Ship To (not saved to the customer) "{n} Site" at 5312 Bernard Avenue, Kelowna, {BC} V1Y 4B3 (work order {n}).'],
    [(OPENWO(n), f'Work order {n} opens and its "Ship To" field reads "{n} Site".'), (SHIPF, f'The one-off row "{n} Site" shows an edit icon.'), (f'Click the edit icon of "{n} Site".', 'The "Edit Address" window opens.'),
     ('Change Address 1 to "4312 Bernard Avenue".', 'Address 1 reads "4312 Bernard Avenue".'), ('Click "Save".', OWNQ), ('Click "Use This Customer".', 'The window closes and the "Ship To" field reads "This customer".'),
     ("Reload the page.", 'The "Ship To" field still reads "This customer".')], "S3-R17, S3-R18, S5-R7")
n = "ST-V43-13"
new(13, "On a part sale, adding the customer's own address asks to use This customer", "SV-13629 (S3-R17 S3-R18)", ADDR,
    [ROLE(V, CE, PSE), f'Have a customer created for this test, "{n} Shop", whose own address is 4313 Bernard Avenue, Kelowna, {BC} V1Y 4B4, Canada, with no Address 2, and a saved Ship To address "{n} Yard" at 5313 Bernard Avenue, Kelowna, {BC} V1Y 5B4.',
     f'Have an open part sale for "{n} Shop" created for this test whose Ship To is "{n} Yard" (part sale {n}).'],
    [(OPENPS(n), f'Part sale {n} opens and its "Ship To" field reads "{n} Yard".')] + OPENADD + typed(f"{n} Same", "4313 Bernard Avenue", "Kelowna", BC, "V1Y 4B4") +
    [('Click "Save".', OWNQ), ('Click "Use This Customer".', 'The window closes and the "Ship To" field reads "This customer".'), (SHIPF, f'"{n} Same" was not added to the list.')], "S3-R17, S3-R18")
n = "ST-V43-14"
M1 = '"This document is invoiced, so its Ship To can no longer change."'
new(14, "On an invoiced part sale the Ship To says why it cannot change", "SV-13631 (S5-N3)", CARDS,
    [ROLE(V, PSE, IV, IE, FD), f'Have a customer created for this test, "{n} Shop", with a saved Ship To address "{n} Yard" at 4314 Ellis Street, Kelowna, {BC} V1Y 4B5.', f'Have a part sale for "{n} Shop" created for this test whose Ship To is "{n} Yard", invoiced and not paid (part sale {n}).'],
    [(OPENPS(n), f"Part sale {n} opens as invoiced."), (CARD, f'The "Ship To" field reads "{n} Yard", read-only.'), ('Hover over the "Ship To" field.', f"A tooltip reads {M1}"), (SHIPF, [f"A red error toast reads {M1}", f'No list opens and the field still reads "{n} Yard".'])], "S5-N3, message M1")

# ===== Question 23: the seven points
n = "ST-V43-15"
new(15, "Saved addresses are listed A to Z by name", "SV-13632 (S6-R1)", PICK,
    [ROLE(V, CE, WOE), f'Have a customer created for this test, "{n} Shop", in Canada, with three saved Ship To addresses added in this order: "{n} Cedar Yard" (4315 Main Street, Vernon, {BC} V1T 4B6), "{n} Aspen Yard" (5315 Main Street, Vernon, {BC} V1T 5B6) and "{n} Birch Yard" (6315 Main Street, Vernon, {BC} V1T 6B6).',
     f'Have an Estimate work order for "{n} Shop" created for this test (work order {n}).'],
    [(OPENWO(n), f"Work order {n} opens."), (SHIPF, [f'The list shows, from top to bottom: "{n} Shop" with "This customer" under it, "{n} Aspen Yard", "{n} Birch Yard", "{n} Cedar Yard", then a divider and "Add Address".', "The saved addresses are in A to Z order, not in the order they were added."])], "S6-R1")
n = "ST-V43-16"
new(16, "A new address not saved yet is listed after the saved ones", "SV-13632 (S6-R1)", PICK,
    [ROLE(V, CE), f'Have a customer created for this test, "{n} Shop", in Canada, with two saved Ship To addresses: "{n} Birch Yard" (4316 Main Street, Vernon, {BC} V1T 4B7) and "{n} Cedar Yard" (5316 Main Street, Vernon, {BC} V1T 5B7).'],
    CUSTADD(n + " Shop") + typed(f"{n} Aspen Yard", "6316 Main Street", "Vernon", BC, "V1T 6B7") +
    [('Click "Save" in the Add Address window.', "The Add Address window closes. The Edit Customer window is still open, so the new address is not saved yet."),
     (SHIPF, f'The addresses are listed in this order: "{n} Birch Yard", "{n} Cedar Yard", then the new "{n} Aspen Yard", with "Add Address" last.'), ('Click "Save" in the Edit Customer window.', "The window closes."),
     ('Click the edit icon at the top right of the customer card again.', "The Edit Customer window opens."), (SHIPF, f'Now that it is saved, "{n} Aspen Yard" is listed first, then "{n} Birch Yard" and "{n} Cedar Yard".')], "S6-R1")
n = "ST-V43-17"
new(17, "A tax the app filled in changes when the address matches another job", "SV-13630 (S4-R2)", TAXA,
    [ROLE(V, CE, WOE), f'Have two taxes created for this test: "{n} First" at 5% and "{n} Second" at 12%.',
     f'Have a customer created for this test, "{n} Owner", with two Estimate work orders, each with a one-off Ship To: work order {n}-1 at 4317 Quarry Lane, Kelowna, {BC} V1Z 4B8 with Taxes "{n} First", and work order {n}-2 at 5317 Quarry Lane, Kelowna, {BC} V1Z 4B8 with Taxes "{n} Second". No other document ships to those streets.',
     f'Have another customer created for this test, "{n} Shop", in Canada.'],
    CUSTADD(n + " Shop") + typed(f"{n} Yard", "4317 Quarry Lane", "Kelowna", BC, "V1Z 4B8", f'Taxes reads "{n} First (5%)", filled in by the app.') +
    [('Change Address 1 to "5317 Quarry Lane", then click the City field.', f'Taxes now reads "{n} Second (12%)": the app changed it to the tax used at that address.')], "S4-R2")
n = "ST-V43-18"
new(18, "A tax the app filled in is cleared when the address matches no job", "SV-13630 (S4-R2 S4-R3)", TAXA,
    [ROLE(V, CE, WOE), f'Have a tax created for this test, "{n} HST" at 12%.',
     f'Have a customer created for this test, "{n} Owner", with an Estimate work order whose one-off Ship To is 4318 Quarry Lane, Kelowna, {BC} V1Z 4B9 with Taxes "{n} HST"; it is the only document with a Ship To in V1Z 4B9.', f'Have another customer created for this test, "{n} Shop", in Canada.'],
    CUSTADD(n + " Shop") + typed(f"{n} Yard", "4318 Quarry Lane", "Kelowna", BC, "V1Z 4B9", f'Taxes reads "{n} HST (12%)", filled in by the app.') +
    [('Change Address 1 to "5318 Quarry Lane", then click the City field.', ['Taxes reads "Default Tax Settings" again: no document was shipped to that street.', f'A gray line under Taxes reads "Used before in V1Z 4B9: {n} HST (12%)", because the postal code is the same.'])], "S4-R2, S4-R3")
n = "ST-V43-19"
new(19, "The Used before line names the tax of the most recently updated job", "SV-13630 (S4-R3)", TAXA,
    [ROLE(V, CE, WOE), f'Have two taxes created for this test: "{n} Older" at 5% and "{n} Latest" at 12%.',
     f'Have a customer created for this test, "{n} Owner", with two Estimate work orders, {n}-1 created first and {n}-2 after it. Then give them their one-off Ship To in this order: first work order {n}-2, at 4319 Quarry Lane, Kelowna, {BC} V1Z 5B1 with Taxes "{n} Older"; last work order {n}-1, at 5319 Quarry Lane, Kelowna, {BC} V1Z 5B1 with Taxes "{n} Latest". Do not change either work order after that. No other document has a Ship To in V1Z 5B1.',
     f'Have another customer created for this test, "{n} Shop", in Canada.'],
    CUSTADD(n + " Shop") + typed(f"{n} Yard", "6319 Water Street", "Kelowna", BC, "V1Z 5B1", ['Taxes reads "Default Tax Settings".', f'A gray line under Taxes reads "Used before in V1Z 5B1: {n} Latest (12%)", the tax of work order {n}-1, which was updated last; it does not name "{n} Older".']), "S4-R3")
n = "ST-V43-20"
new(20, "The Used before line skips a deleted tax and names one that still exists", "SV-13630 (S4-R3)", TAXA,
    [ROLE(V, CE, WOE, IV, IE, FD, 'App Settings', extra=TAXSET), f'Have two taxes created for this test: "{n} Kept" at 5% and "{n} Gone" at 12%.',
     f'Have a customer created for this test, "{n} Owner", with two work orders, set up in this order: work order {n}-1 (an Estimate) with a one-off Ship To at 4320 Quarry Lane, Kelowna, {BC} V1Z 5B2 with Taxes "{n} Kept"; then work order {n}-2 with a one-off Ship To at 5320 Quarry Lane, Kelowna, {BC} V1Z 5B2 with Taxes "{n} Gone", invoiced. No other document has a Ship To in V1Z 5B2.',
     f'Delete the tax "{n} Gone" in Settings → Taxes after work order {n}-2 is invoiced (while it was open, the tax could not be deleted).', f'Have another customer created for this test, "{n} Shop", in Canada.'],
    CUSTADD(n + " Shop") + typed(f"{n} Yard", "6320 Water Street", "Kelowna", BC, "V1Z 5B2", ['Taxes reads "Default Tax Settings".', f'A gray line under Taxes reads "Used before in V1Z 5B2: {n} Kept (5%)". The later work order\'s tax, "{n} Gone", was deleted, so it is not named.']), "S4-R3")
n = "ST-V43-21"
new(21, "On a work order, an address someone else just saved is refused with a message", "SV-13629 (S3-N3), SV-13631 (S5-R4)", ADDR,
    [ROLE(V, CE, WOE), f'Have a customer created for this test, "{n} Shop", in Canada, with no saved Ship To addresses.', f'Have an Estimate work order for "{n} Shop" created for this test (work order {n}).', TWOTAB],
    [(OPENWO(n), f"Work order {n} opens.")] + OPENADD + typed(f"{n} Mine", "4321 Main Street", "Vernon", BC, "V1T 5B3") +
    [('Make sure "Save to this customer\'s Ship To addresses" is ticked, and leave the window open.', "The box is ticked."),
     (f'In a second browser tab, open the customer page of "{n} Shop" and click the edit icon at the top right of the customer card.', "The Edit Customer window opens in the second tab."),
     ('In the second tab, click the "Ship To" field, then "Add Address".', 'The "Add Address" window opens in the second tab.')] +
    [("In the second tab, " + s[0].lower() + s[1:], r) for s, r in typed(f"{n} Theirs", "4321 Main Street", "Vernon", BC, "V1T 5B3")] +
    [('In the second tab, click "Save" in the Add Address window.', "The Add Address window closes."), ('In the second tab, click "Save" in the Edit Customer window.', f'The window closes: "{n} Theirs" is saved.'),
     ('Back in the first tab, without reloading, click "Save" in the Add Address window.', [f'A red message at the bottom right reads "Already saved as {n} Theirs".', "The same words show in red in the Add Address window, which stays open."]),
     ('Change Address 1 to "5321 Main Street".', 'Address 1 reads "5321 Main Street".'), ('Click "Save".', f'The window closes and the "Ship To" field reads "{n} Mine".'), (SHIPF, f'The list shows both "{n} Mine" and "{n} Theirs".')], "S3-N3, Story 3 Error Handling")
n = "ST-V43-22"
new(22, "A legacy invoice's Ship To banner prints Address 2 after the street", "SV-13637 (S11-R5)", DOCS,
    [ROLE(V, WOE, IV, IE, FD), LEGACY("on"), f'Have a customer created for this test, "{n} Shop", whose own address is 1100 Ellis Street, Kelowna, {BC} V1Y 1Z1, Canada, with a saved Ship To address "{n} Yard" at 4322 Water Street, Address 2 "Dock 4", Kelowna, {BC} V1Y 5B4, Contact Phone 250-555-0122.',
     f'Have another customer created for this test, "{n} Payer", with a full address.', f'Have a work order for "{n} Shop" created for this test billed to "{n} Payer", whose Ship To is "{n} Yard", invoiced (work order {n}).'],
    [(FINWO(n), "The invoice shows."), (PRINT, f'A full-width Ship To banner under the address row reads, in this order: "{n} Yard" · "4322 Water Street, Dock 4" · the city line with "Kelowna", "{BC}" and "V1Y 5B4" · "250-555-0122".')], "S11-R5")
n = "ST-V43-23"
new(23, "Print Work Order prints the Ship To's Address 2 and no phone", "SV-13637 (S11-R9)", DOCS,
    [ROLE(V, WOE), f'Have a customer created for this test, "{n} Shop", whose own address is 1100 Ellis Street, Kelowna, {BC} V1Y 1Z1, Canada, with a saved Ship To address "{n} Yard" at 4323 Water Street, Address 2 "Dock 5", Kelowna, {BC} V1Y 5B5, Contact Phone 250-555-0123.',
     f'Have an Estimate work order for "{n} Shop" created for this test whose Ship To is "{n} Yard" (work order {n}).'],
    [(OPENWO(n), f'Work order {n} opens and its "Ship To" field reads "{n} Yard".'), ('Click the three dots at the top right of the work order (on its Lines tab), then "Print Work Order".',
      [f'The "Ship To" row right after Company prints one line with the name "{n} Yard", then "4323 Water Street", "Dock 5", "Kelowna", "{BC}" and "V1Y 5B5".', 'The Ship To phone "250-555-0123" is not printed in that row.'])], "S11-R9")
n = "ST-V43-24"
new(24, "Changing only the Ship To's phone writes a Ship To changed entry", "SV-13638 (S12-R1)", LOG,
    [ROLE(V, CE, WOE), "That user can also open the Work Order Log (the Roles screen shows no separate switch for it).", f'Have a customer created for this test, "{n} Shop", in Canada.',
     f'Have an Estimate work order for "{n} Shop" created for this test with a one-off Ship To (not saved to the customer) "{n} Site" at 4324 Cawston Avenue, Kelowna, {BC} V1Y 5B6, Contact Phone 250-555-0124 (work order {n}).'],
    [(OPENWO(n), f'Work order {n} opens and its "Ship To" field reads "{n} Site".'), (SHIPF, f'The one-off row "{n} Site" shows an edit icon.'), (f'Click the edit icon of "{n} Site".', 'The "Edit Address" window opens.'),
     ('Change Contact Phone to "250-555-0199".', "Contact Phone shows the new number."), ('Click "Save".', "The window closes."),
     (LOGW, ['The newest entry is "Ship To changed".', f'Its details show the same address on both sides: "{n} Site · 4324 Cawston Avenue · Kelowna, {BC} V1Y 5B6 → {n} Site · 4324 Cawston Avenue · Kelowna, {BC} V1Y 5B6".'])], "S12-R1")
assert len(D) == 24
json.dump(D, open(HERE + "/DRAFTS.json", "w"), indent=1, ensure_ascii=False)
json.dump({k: {"fields": v} for k, v in D.items()}, open(HERE + "/authoring/proposals.json", "w"), indent=1, ensure_ascii=False)
print(len(D), "drafts")
