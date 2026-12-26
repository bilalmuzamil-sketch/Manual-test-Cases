"""Ship To: the Enter-key test for ticket SV-14833, approved by the QA lead on 26 Dec 2026."""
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

n = "ST-SM-19"
new("SM-19", "Pressing Enter in the Ship To list keeps the address already chosen", "SV-14833, SV-13632 (S6-R3), SV-13631 (S5-R3)", 10000265,
    [MONEYWO, f'Have two taxes created for this test, each {ON}: "{n} HST" at 12% and "{n} Other" at 9%.',
     f'Have a customer created for this test, "{n} Shop", with Taxes on "Default Tax Settings" and three saved Ship To addresses: "{n} Calgary Yard" (7319 Fisher Street SE, Calgary, Alberta T2H 2H8) with Taxes "{n} Other", "{n} Kelowna Yard" (5319 Water Street, Kelowna, British Columbia V1Y 5T1) with Taxes "{n} HST", and "{n} Vernon Yard" (6319 30 Avenue, Vernon, British Columbia V1T 6T1) with Taxes "{n} Other".',
     f'Have an Estimate work order for "{n} Shop" created for this test {PARTWO}, whose Ship To is "{n} Kelowna Yard" (work order {n}).',
     "The chosen address must not be the first one in the list: the fault this test looks for does not show then."],
    [(FINWO(n), "The tax is $12.00 and the total is $112.00."), ("Reload the page.", "The work order opens again."), (CARD, f'The "Ship To" field reads "{n} Kelowna Yard".'),
     (SHIPF, f'The Ship To list opens.'), ("Wait until all three addresses are listed.", [f'"{n} Kelowna Yard" has the check mark and is the highlighted row.', f'"{n} Calgary Yard", the first address in the list, is not highlighted.']),
     ("Press Enter on the keyboard, without clicking or using the arrow keys.", [f'The "Ship To" field still reads "{n} Kelowna Yard".', 'No "Tax changed" message shows.']),
     ("Reload the page.", f'The "Ship To" field still reads "{n} Kelowna Yard".'), ("Click the Finance tab.", "The tax is still $12.00 and the total is still $112.00.")], "SV-14833", "S6-R3 (\"The current pick shows a check mark.\"), ticket SV-14833 and the approved design picture st-p04-wo-list-1-new.png")
json.dump(D, open(HERE + "/DRAFTS.json", "w"), indent=1, ensure_ascii=False)
json.dump({k: {"fields": v} for k, v in D.items()}, open(HERE + "/authoring/proposals.json", "w"), indent=1, ensure_ascii=False)
print(len(D), "drafts")
