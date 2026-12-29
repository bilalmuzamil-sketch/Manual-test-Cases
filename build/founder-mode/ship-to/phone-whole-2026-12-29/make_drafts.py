"""Ship To: 4 new tests for SV-15020 (the phone number in the printed Ship To banner stays in one piece) + PRD v43 S11-R5. QA lead's yes: 29 Dec 2026 ("Yes, do both"). No existing test's behaviour changes; 10005682 is retired."""
import json, os, html as H
HERE = os.path.dirname(os.path.abspath(__file__))
AUTO = "AUTOMATION: Not available on Build to test Yet - Not yet checked against a build"
e = lambda s: H.escape(s, quote=False).replace("'", "&#039;").replace('"', "&#34;")
ul = lambda i: "<ul>" + "".join(f"<li>{e(x)}</li>" for x in i) + "</ul>"
ol = lambda i: "<ol>" + "".join(f"<li>{e(x)}</li>" for x in i) + "</ol>"
exp = lambda rs: "".join(f"<p><strong>Step {n}:</strong></p>" + ul(r) for n, r in enumerate(rs, 1)) + f"<p></p><p>{e(AUTO)}</p>"
D = {}; DOCS = 10000181; REFS = "SV-13637, SV-15020 (S11-R5)"
def new(k, title, pre, sr):
    assert len(title) <= 80 and ";" not in title, (k, len(title))
    D["PH-%d" % k] = dict(kind="NEW", title=title, refs=REFS, section_id=DOCS, preconditions=ul(pre), steps=ol([s for s, _ in sr]), expected=exp([r for _, r in sr]),
        source='SV-15020 Expected Result: "the phone number stays in one piece. When it does not fit, the whole number moves to the next line." PRD v43 S11-R5 (banner on both designs).')
def role(first, more=""): return f"Sign in as a user whose role has 'Customers → View', '{first}', 'Invoicing & payments → View', 'Invoicing & payments → Create & Edit' and 'See Financial Data'." + more
WO, PS = "Work orders → Create & Edit", "Part sales → Create & Edit"
LAY = lambda s: f'Make sure the switch "Legacy invoice layout" is {s} in Settings → Invoice tab (it applies to the whole organization).'
REMIT = 'Make sure the location you work at has another location picked in its "Remit To" field, not "To this address": click your location name and initials at the top right, then Settings, then Locations in the left menu, then the edit icon at the right of that location. Only then do printed documents show "Remit Payment To".'
CUST = lambda n: f'Have a customer created for this test, "{n} Shop", whose own address is 1100 Ellis Street, Kelowna, British Columbia V1Y 1Z1, Canada.'
PAYER = lambda n: f'Have another customer created for this test, "{n} Payer", with a full address.'
def long_(n, no, z, ph): return f'"{n} Shop" has a saved Ship To address "{n} Okanagan Lakeshore Heavy Equipment Marshalling Yard" at {no} Okanagan Valley Industrial Park Boulevard Northeast, Address 2 "Building 14, Loading Dock South Entrance", Kelowna, British Columbia {z}, Contact Phone 250-555-{ph} (shown in the app as (250) 555-{ph}).'
FINWO = lambda w: f"Open work order {w}'s Finance tab (type its number in the search box at the top of the page and click its row in the results, then click the Finance tab)."
FINPS = lambda w: f"Open part sale {w}'s Finance tab (Parts in the top menu, then Part Sales in the left menu; clear the Status filter if it is not listed; click it, then the Finance tab)."
PRINT = 'Click the print icon ("Print") on the Finance tab; the PDF opens in a new tab.'
BAN = "The address row prints Customer, Bill To and Remit Payment To, and the Ship To banner prints under it."
WHOLE = lambda ph: f'In the banner the phone number "(250) 555-{ph}" prints whole on one line. "{ph}" never stands alone at the start of the next line.'
IN = "The whole name, both address lines, the city line and the phone show. Nothing is cut off."
n = "ST-PH-1"
new(1, "A legacy invoice's Ship To banner keeps the phone number in one piece", [role(WO), LAY("on"), CUST(n),
    f'"{n} Shop" has a saved Ship To address "{n} Yard" at 1201 Water Street, Kelowna, British Columbia V1Y 1Z7, Contact Phone 250-555-0131 (shown in the app as (250) 555-0131).', long_(n, "12010", "V1Y 1Z5", "0132"), PAYER(n),
    f'Have two work orders for "{n} Shop" created for this test, both billed to "{n} Payer" and invoiced: work order {n}-1 with Ship To "{n} Yard", and work order {n}-2 with the long Ship To address.'],
    [(FINWO(n + "-1"), ["The invoice shows."]), (PRINT, [BAN, WHOLE("0131")]), (FINWO(n + "-2"), ["The invoice shows."]), (PRINT, [BAN, WHOLE("0132"), IN])])
for k, s, t in ((2, "off", "A modern part sale invoice's Ship To banner keeps the phone in one piece"), (3, "on", "A legacy part sale invoice's Ship To banner keeps the phone in one piece")):
    n = "ST-PH-%d" % k; ph = "013%d" % (k + 1)
    new(k, t, [role(PS), LAY(s)] + ([REMIT] if s == "off" else []) + [CUST(n), long_(n, "120%d0" % k, "V1Y 1Z5", ph), PAYER(n),
        f'Have a part sale for "{n} Shop" created for this test billed to "{n} Payer", whose Ship To is that address, invoiced (part sale {n}).'],
        [(FINPS(n), ["The invoice shows."]), (PRINT, [BAN, WHOLE(ph), IN])])
n = "ST-PH-4"
new(4, "Invoices printed together keep the Ship To banner's phone in one piece", [role(WO, " The role also needs 'Accounting access' and Sales 'View' under Accounting."), REMIT, CUST(n), long_(n, "12040", "V1Y 1Z5", "0135"), PAYER(n),
    f'Have two work orders for "{n} Shop" created for this test, both billed to "{n} Payer", with that Ship To address, invoiced today and unpaid: work orders {n}-1 and {n}-2.'],
    [('Open AccountingHub\'s Invoices list (click "ShopHub" at the top left, then AccountingHub, then Invoices in the left menu).', ["Both invoices are listed."]),
     (f"Tick the box on the row of work order {n}-1's invoice.", ["The row is ticked."]), (f"Tick the box on the row of work order {n}-2's invoice.", ["Both rows are ticked."]),
     ('Click "Print" above the list.', ["One PDF downloads."]), ("Open the PDF.", ["It holds both invoices.", "On each invoice the address row prints Customer, Bill To and Remit Payment To, and the Ship To banner prints under it.", "On each invoice the" + WHOLE("0135")[len("In the banner the"):], IN])])
json.dump(D, open(HERE + "/DRAFTS.json", "w"), ensure_ascii=False, indent=1); json.dump({k: {"fields": v} for k, v in D.items()}, open(HERE + "/authoring/proposals.json", "w"), ensure_ascii=False, indent=1); print(len(D))
