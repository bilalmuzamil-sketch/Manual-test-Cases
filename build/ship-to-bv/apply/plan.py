# Build-verification plan for Ship To (TMS folder 10000170) on QA site sv13430, build v26.50.3-2d2209a, 23 Dec 2026.
# Only routes and labels seen on the build this pass (../probe/w01-w77). What a test expects is untouched; there only the last-checked line and the AUTOMATION line change.
# Not planned here: tests on hold, QuickBooks, Public API, customer portal and staging tests (their own passes). Vladimir Tomovic's and Automated tests never.
# Run results: the QA lead said update anyway and keep every result (22 Dec 2026); Rule 125 safeguard runs before and after (apply.py).
import json, re, html, sys, os, collections
D = os.path.dirname(os.path.abspath(__file__)); BUILD = 'v26.50.3-2d2209a (QA site sv13430)'; DAY = '12/23/2026'
SET = 'click your location name and initials at the top right, then Settings'
CUST = 'Customers in the top menu, then click the name; type it in Search if it is not listed'
WOS = 'type its number in the search box at the top of the page and click its row in the results'
PSL = 'Parts in the top menu, then Part Sales in the left menu; clear the Status filter if it is not listed'
AST = "Customers in the top menu, open its owner's customer page, click the Assets tab, then click the asset's row"
EDIT = 'click the edit icon at the top right of the customer card (the "Edit Customer" window opens)'
PAY = 'in the "New Customer Payment" window that opens, pick "Cash" in Payment Method and click "Make Payment" (closing that window with its X removes the invoice)'
PDF = 'click the print icon ("Print") on the Finance tab; the PDF opens in a new tab'
CREDIT = 'click the three dots beside "New Payment" on the Finance tab, then "Issue Credit"; keep the part ticked, pick "Issue Store Credit" under Outcome, type any reason and click "Issue Credit"'
AH = 'click "ShopHub" at the top left, then AccountingHub'
LEG = lambda to: (f'Settings → Invoice tab ({SET}, then Settings in the left menu, then the Invoice tab): switch "Legacy invoice layout" ' + ('on and click "Switch To Legacy" in the window that opens.' if to == 'legacy' else 'off and click "Switch To Modern" in the window that opens.'))
CARD = "Look at the Customer card at the left of the page (on a computer it is already open)."
u = lambda s: s[0].upper() + s[1:]
C = r'((?:"[^"]+")|(?:ST-[A-Za-z0-9-]+))'
STEP = [
 (r'^Expand the Customer card(, if it is collapsed)?\.$', lambda m: CARD),
 (r'^Expand its Customer card\.$', lambda m: "Look at its Customer card at the left of the page (on a computer it is already open)."),
 (r'^Tap the Customer card to expand it\.$', lambda m: "Tap the pencil at the top right of the box with the work order's number; the Customer card opens below it."),
 (r'^Tap the "Ship To" field on the Customer card\.$', lambda m: 'Tap the pencil at the top right of the box with the work order\'s number, then tap the "Ship To" field on the Customer card.'),
 (r'^Open Customers\.$', lambda m: 'Click Customers in the top menu.'),
 (r'^Open the Customers list\.$', lambda m: 'Click Customers in the top menu.'),
 (r'^Open Work Orders\.$', lambda m: 'Click Work Orders in the top menu.'),
 (r'^Open Parts → Part Sales\.$', lambda m: 'Click Parts in the top menu, then Part Sales in the left menu.'),
 (r'^Open Parts → Vendors\.$', lambda m: 'Click Parts in the top menu, then Vendors in the left menu.'),
 (r'^Start a new part sale\.$', lambda m: 'Click the "New Part Sale" button.'),
 (r'^Click "New Customer" in the new part sale window\.$', lambda m: 'In the "New part sale" window, click the "Add" button beside the Customer field (the "New Customer" window opens).'),
 (r'^In the New Work Order window, open New Customer from the customer field.*$', lambda m: 'In the "New Work Order" window, click the "Add" button beside the Customer field (the "New Customer" window opens).'),
 (r'^Open Board View\.$', lambda m: 'Click Work Orders in the top menu, then the "Board View" icon button at the top right.'),
 (r'^Open Tech View for the assigned technician\.$', lambda m: 'Click the "Tech View" icon button at the top right of the Work Orders page and find the assigned technician.'),
 (r'^((?:Straight away, open |Open )|In a second browser tab, open )Settings → Taxes\.$', lambda m: f'{m[1]}Settings → Taxes ({SET}, then Taxes in the left menu).'),
 (r'^Open Settings → Locations\.$', lambda m: f'Open Settings → Locations ({SET}, then Locations in the left menu).'),
 (r'^Open a location for editing\.$', lambda m: 'Click the edit icon at the right of a location\'s row (the "Edit Location" window opens).'),
 (r"^Open the location's Remit To settings\.$", lambda m: f'Open Settings → Locations ({SET}, then Locations in the left menu) and click the edit icon at the right of a location\'s row (the "Edit Location" window opens).'),
 (r'^Open Settings → Settings\.$', lambda m: f'Open Settings → Settings ({SET}, then Settings in the left menu).'),
 (r"^Open the organization's details for editing\.$", lambda m: 'Stay on the Organization tab; its fields are open for editing.'),
 (r'^Open Settings → Integrations → IBS\.$', lambda m: f'Open Settings → IBS ({SET}, then IBS in the left menu, under INTEGRATIONS).'),
 (r'^Open the IBS Remit To address for editing\.$', lambda m: 'Click the edit icon beside "IBS Remit To Address" (its fields open for editing).'),
 (r'^Open a vendor created for this test, (.+?), for editing\.$', lambda m: f'Click the row of the vendor created for this test, {m[1]}, then the edit icon on its page (the "Edit Vendor" window opens).'),
 (r'^(Open the customer page of )the Counter Sale customer\.$', lambda m: 'Open the customer page of the Counter Sale customer (Customers in the top menu; on the QA site sv13430 it is listed as "Bowline Energy Services").'),
 (r'^Pick the Counter Sale customer\.$', lambda m: 'Pick the Counter Sale customer in the Customer field (on the QA site sv13430 it is listed as "Bowline Energy Services").'),
 (r'^(In the organization under test, open|Open) the customer page of (a customer created for this test, )?"([^"]+)"( again)?\.$', lambda m: f'{m[1]} the customer page of {m[2] or ""}"{m[3]}"{m[4] or ""} ({CUST}).'),
 (r'^Click "Edit Customer"( again)?\.$', lambda m: f'{u(EDIT) if not m[1] else EDIT[0].upper() + EDIT[1:].replace(" (the", " again (the")}.'),
 (r'^Click the edit icon at the top right of the customer card\.$', lambda m: f'{u(EDIT)}.'),
 (r'^Open "Edit Customer" for "([^"]+)"\.$', lambda m: f'Open "Edit Customer" for "{m[1]}" ({CUST}; then {EDIT}).'),
 (r'^Click "Create Invoice"\.$', lambda m: f'Click "Create Invoice"; {PAY}.'),
 (r'^Click "Create Invoice" on the Finance tab\.$', lambda m: f'Click "Create Invoice" on the Finance tab; {PAY}.'),
 (r'^(When (?:that )?"Create Invoice" can be used again, click it)\.$', lambda m: f'{m[1]}; {PAY}.'),
 (r'^(Click "Continue" in the "Discount exceeds subtotal" window)\.$', lambda m: f'{m[1]}; if the "New Customer Payment" window opens, pick "Cash" in Payment Method and click "Make Payment" (closing that window with its X removes the invoice).'),
 (r'^(If a window opens to finish the line first, fill in what it asks and finish it)\.$', lambda m: f'{m[1]}; then, {PAY}.'),
 (r"^Straight away, open the work order's ⋮ menu \(top right\)\.$", lambda m: 'Straight away, click the three dots at the top right of the work order (on its Lines tab).'),
 (r"^Click \"Delete Work Order\" in the work order's menu\.$", lambda m: 'Click the three dots at the top right of the work order (on its Lines tab), then "Delete Work Order".'),
 (r"^Click \"Delete Part Sale\" in the part sale's ⋮ menu\.$", lambda m: 'Click the three dots at the top right of the part sale, then "Delete Part Sale".'),
 (r'^Confirm the delete\.$', lambda m: 'Click "Delete" in the Confirmation window.'),
 (r'^Confirm closing\.$', lambda m: 'Click "Close" in the "Confirmation" window.'),
 (r'^Confirm the change\.$', lambda m: 'Click "Update Customer".'),
 (r"^Open the (invoice|estimate)'s PDF( again)?\.$", lambda m: f"{u(PDF)}{m[2] or ''}." if not m[2] else 'Click the print icon ("Print") on the Finance tab again; the PDF opens in a new tab.'),
 (r"^Open work order ([^ ]+|\"[^\"]+\")'s invoice PDF( again)?\.$", lambda m: f"Open work order {m[1]}'s invoice PDF{m[2] or ''} ({WOS}; then {PDF})."),
 (r"^Open part sale ([^ ]+|\"[^\"]+\")'s invoice PDF( again)?\.$", lambda m: f"Open part sale {m[1]}'s invoice PDF{m[2] or ''} ({PSL}; then {PDF})."),
 (r"^Download the estimate's PDF( again)?\.$", lambda m: f"Click the download icon (\"Download\") on the Finance tab{m[1] or ''}, then open the downloaded PDF."),
 (r"^Set the organization's document design setting \(.*?\) (?:back )?to (legacy|modern)\.$", lambda m: 'Open ' + LEG(m[1])),
 (r"^Issue a credit for the part from the invoice's menu\.$", lambda m: f'{u(CREDIT)}.'),
 (r"^Click \"Issue Credit\" in the (?:invoice's|part sale's) ⋮ menu\.$", lambda m: 'Click the three dots beside "New Payment" on the Finance tab, then "Issue Credit".'),
 (r"^Open the credit(?: memo)?'s PDF( again)?\.$", lambda m: f"Open the customer's page ({CUST}), click the Invoices tab, then the three dots on the credit's row and \"Print credit memo\"{m[1] or ''}."),
 (r"^Open the part sale credit's PDF\.$", lambda m: f"Open the customer's page ({CUST}), click the Invoices tab, then the three dots on the part sale credit's row and \"Print credit memo\"."),
 (r'^Reverse the invoice\.$', lambda m: 'Click the three dots beside "New Payment" on the Finance tab, then "Reverse", then "Reverse" in the Warning window.'),
 (r'^(?:Print the work order with Print Work Order|Click "Print Work Order" in the work order\'s menu)\.$', lambda m: 'Click the three dots at the top right of the work order (on its Lines tab), then "Print Work Order".'),
 (r"^Straight away, before the Ship To change finishes saving, open the work order's menu\.$", lambda m: 'Straight away, before the Ship To change finishes saving, click the three dots at the top right of the work order (on its Lines tab).'),
 (r"^Open the Work Order Log from the work order's menu\.$", lambda m: 'Click the three dots at the top right of the work order (on its Lines tab), then "Audit Log" (the "Work Order Log" window opens).'),
 (r'^Open the Work Order Log again\.$', lambda m: 'Click the three dots at the top right of the work order (on its Lines tab), then "Audit Log" again.'),
 (r"^Open work order ([^ ]+)'s Work Order Log\.$", lambda m: f"Open work order {m[1]}'s Work Order Log ({WOS}; click the three dots at the top right of the work order (on its Lines tab), then \"Audit Log\")."),
 (r'^Close the Work Order Log\.$', lambda m: 'Click the X at the top right of the "Work Order Log" window.'),
 (r'^Click the History tab\.$', lambda m: 'Click the three dots at the top right of the work order (on its Lines tab), then "Audit Log" (the "Work Order Log" window lists the history).'),
 (r'^Click the row whose Event is Invoice emailed\.$', lambda m: 'Click the clock icon beside "Invoice emailed" (that version of the work order opens on its Finance tab).'),
 (r"^Open that version's invoice\.$", lambda m: 'Look at the invoice on that version\'s Finance tab, or click its print icon ("Print") for the PDF.'),
 (r'^Click the row for the version made just after the Ship To was set\.$', lambda m: 'Click the clock icon on the row for the version made just after the Ship To was set (that version of the work order opens).'),
 (r"^In work order (.+?)'s History tab, click that row again\.$", lambda m: f"Open work order {m[1]} again ({WOS}), click the three dots at the top right of the work order (on its Lines tab), then \"Audit Log\", and click the clock icon on that row again."),
 (r'^Open work order ([^ ]+) in history mode on its earlier version\.$', lambda m: f'Open work order {m[1]} ({WOS}), click the three dots at the top right of the work order (on its Lines tab), then "Audit Log", and click the clock icon on its earlier version.'),
 (r"^(Open|In a second browser tab, open|In ShopView, open) work order ([^ ]+|\"[^\"]+\")'s Finance tab\.$", lambda m: f"{m[1]} work order {m[2]}'s Finance tab ({WOS}, then click the Finance tab)."),
 (r"^Open work order ([^ ]+)'s Lines tab\.$", lambda m: f"Open work order {m[1]}'s Lines tab ({WOS})."),
 (r'^(Open|In another browser tab, open|In a second browser tab, open|In a second tab, open|In the app, open) work order ([^ ]+|"[^"]+")\.$', lambda m: f'{m[1]} work order {m[2]} ({WOS}).'),
 (r"^Open part sale ([^ ]+|\"[^\"]+\")'s Finance tab\.$", lambda m: f"Open part sale {m[1]}'s Finance tab ({PSL}; click it, then the Finance tab)."),
 (r'^Open part sale ([^ ]+|"[^"]+")\.$', lambda m: f'Open part sale {m[1]} ({PSL}).'),
 (r'^(Open|In a second browser tab, open|In the app, open) asset "([^"]+)"\.$', lambda m: f'{m[1]} asset "{m[2]}" ({AST}).'),
 (r'^Open the asset page of unit "([^"]+)"\.$', lambda m: f'Open the asset page of unit "{m[1]}" ({AST}).'),
 (r'^Open the asset that remains with VIN (\w+)\.$', lambda m: f"Open the asset that remains with VIN {m[1]} (Customers in the top menu, open its owner's customer page, click the Assets tab, then click its row)."),
 (r'^Open "?Edit Asset"?\.$', lambda m: 'Click the edit icon beside the asset\'s name (the "Edit Asset" window opens).'),
 (r'^Open "Edit Asset" for unit "([^"]+)"\.$', lambda m: f'Open "Edit Asset" for unit "{m[1]}" ({AST}; then click the edit icon beside the asset\'s name).'),
 (r'^Open New Asset from the customer page\.$', lambda m: 'Click the Assets tab on the customer page, then "New Asset".'),
 (r'^Open the Assets tab\.$', lambda m: 'Click the Assets tab.'),
 (r'^Open the Finance tab\.$', lambda m: 'Click the Finance tab.'),
 (r'^Open Reports → (?:Sales Tax|Sales Tax Collected)( with a date range (?:that includes today|of today only))?\.$', lambda m: 'Click Reports in the top menu, then "Sales Tax Collected" under FINANCE' + (f'; click "Date Range:" and pick ' + ('"Today"' if 'only' in m[1] else '"This month"') + ', then "Apply"' if m[1] else '') + '.'),
 (r"^Open the statement of \"([^\"]+)\" with today as its end date\.$", lambda m: f'Open the statement of "{m[1]}" with today as its end date (its customer page, Invoices tab, then the print icon "Print statement").'),
 (r'^Open purchase order ([^ ]+)\.$', lambda m: f'Open purchase order {m[1]} (Parts in the top menu, then Purchase Orders in the left menu; click its row).'),
 (r'^Print the purchase order\.$', lambda m: 'Click the print icon ("Print") at the top right of the purchase order.'),
 (r'^Create a new work order for ("[^"]+") on asset ("[^"]+") \((work order [^)]+)\)\.$', lambda m: f'Create a new work order for {m[1]} on asset {m[2]} ({m[3]}): click Work Orders in the top menu, then "Create Work Order", pick the customer and the asset, then "Save".'),
 (r'^Create a new work order for ("[^"]+") \((work order [^)]+)\)\.$', lambda m: f'Create a new work order for {m[1]} ({m[2]}): click Work Orders in the top menu, then "Create Work Order", pick the customer and its asset, then "Save".'),
 (r'^Create a new part sale for ("[^"]+") \((part sale [^)]+)\)\.$', lambda m: f'Create a new part sale for {m[1]} ({m[2]}): click Parts in the top menu, then Part Sales in the left menu, then "New Part Sale", pick the customer, then "Save".'),
 (r'^Create a work order from the due maintenance service of ("[^"]+") \((work order [^)]+)\)\.$', lambda m: f'Open asset {m[1]} ({AST}), click the Maintenance tab, then the three dots on the due service and "Create work order" ({m[2]}).'),
 (r'^Change the Contact to ("[^"]+")\.$', lambda m: f'Click the Contact on the Customer card and pick {m[1]}.'),
 (r'^Delete ("[^"]+")\.$', lambda m: f'Click the bin icon on the row of {m[1]}, then "Delete" in the Confirmation window.'),
 (r'^Open the customer\'s Invoices tab\.$', lambda m: f'Open AccountingHub\'s Invoices list ({AH}, then Invoices in the left menu).'),
 (r'^Open the invoices list\.$', lambda m: f'Open AccountingHub\'s Invoices list ({AH}, then Invoices in the left menu).'),
 (r'^Tick both invoices\.$', lambda m: 'Tick the box on the rows of both invoices.'),
 (r'^Select the invoices of (.+)\.$', lambda m: f'Tick the box on the rows of the invoices of {m[1]}.'),
 (r'^(?:Print the ticked invoices as one batch invoice|Print the selected invoices as one PDF)\.$', lambda m: 'Click "Print" above the list; one PDF with both invoices downloads. Open it.'),
 (r'^In AccountingHub, open the invoice with that number\.$', lambda m: f'In AccountingHub ({AH}), click Invoices in the left menu, then the row of the invoice with that number.'),
 (r'^In AccountingHub, start a new manual invoice\.$', lambda m: f'In AccountingHub ({AH}), click Invoices in the left menu, then "New invoice".'),
 (r'^Click "New Work Order"\.$', lambda m: 'Click the "Create Work Order" button (the "New Work Order" window opens).'),
 (r'^Click the edit icon on the asset details card\.$', lambda m: 'Click the edit icon beside the asset\'s name (the "Edit Asset" window opens).'),
 (r'^Delete customer ("[^"]+")\.$', lambda m: f'Open the customer page of {m[1]} ({CUST}), then {EDIT}; click "Delete" in it, then "Delete" in the Confirmation window.'),
 (r'^Split work order (.+?), moving only ("[^"]+") to the new work order\.$', lambda m: f'Split work order {m[1]}, moving only {m[2]} to the new work order: on the Lines tab point at that line, tick its box, click "More" on the dark bar, then "Split work order" twice (the second click confirms).'),
 (r'^Split part sale (.+?), moving only ("[^"]+") to the new part sale\.$', lambda m: f'Split part sale {m[1]}, moving only {m[2]} to the new part sale: on the Parts tab tick that part, click the three dots above the list, then "Split Part Sale".'),
 (r'^Open the new work order\.$', lambda m: 'Stay on the new work order; it opens by itself after the split.'),
 (r'^Add a line with one part sold at \$100\.00 and no labor\.$', lambda m: 'Add a line with one part sold at $100.00 and no labor: click "New Line", type a Title, click "Save & Add Part", fill in the part with Sell Price 100.00 and click "Save & Close".'),
 (r'^Add one part sold at \$100\.00\.$', lambda m: 'Add one part sold at $100.00: click "Add Part", fill in the part with Sell Price 100.00 and click "Save & Close".'),
 (r'^Open the Remit To address for editing\.$', lambda m: 'Pick "Custom Address" in the Remit To field (a "Remit To Address" block with its own fields opens in the window).'),
 (r"^Open the batch invoice's PDF\.$", lambda m: f'Open AccountingHub\'s Invoices list ({AH}, then Invoices in the left menu), tick the box on the rows of its invoices and click "Print" above the list; open the PDF that downloads.'),
 (r'^Open its PDF\.$', lambda m: u(PDF) + '.'),
 (r'^Open the exported file\.$', lambda m: "Open the exported file from your browser's downloads list."),
]
PRE = [
 (r"'View History Logs'", lambda m: "access to the Work Order Log (the Roles screen shows no separate switch for it)"),
 (r"Use a location whose invoices use the (modern|legacy) document design\.", lambda m: f'Make sure the switch "Legacy invoice layout" is {"on" if m[1] == "legacy" else "off"} in Settings → Invoice tab (it applies to the whole organization).'),
 (r"Make sure the organization's document design setting \([^)]*\) is (modern|legacy)\.", lambda m: f'Make sure the switch "Legacy invoice layout" is {"on" if m[1] == "legacy" else "off"} in Settings → Invoice tab (it applies to the whole organization).'),
 (r"Know which customer is the organization's Counter Sale customer\.", lambda m: 'Know which customer is the organization\'s Counter Sale customer (on the QA site sv13430 it is listed as "Bowline Energy Services").'),
]
# Tests that cannot be followed on this build as written: text untouched, line says what was looked for; each one is in the report with its question.
NOTBUILT = {
 '10005699': 'the "Change Customer" button on an invoiced work order (not shown there)',
 '10005698': 'a way to reopen a paid work order onto a new one (none shown)', '10006539': 'a way to reopen a paid work order onto a new one (none shown)',
 '10005674': 'a "Merge" button on the asset page (not shown)', '10005675': 'a "Merge" button on the asset page (not shown)',
 '10005691': 'a way to make a work order from an inspection (none shown)',
 '10005689': 'an appointment that has no work order (the Schedule makes the work order and its appointment together)',
 '10005682': 'a new work order without an asset (the window asks for one)', '10007805': 'a new work order without an asset (the window asks for one)', '10005896': 'a new work order without an asset (the window asks for one)',
}
NOTBUILT['10005890'] = 'a way to change the VIN on the work order itself (it shows there as plain text)'
PARTLY = {'10005893': 'a completed No Charge work order and its PDF (Internal Work Orders is switched off on that site)', '10005723': 'a user who cannot reach the other location'}
LATER = re.compile(r'QuickBooks|Public API|[Cc]ustomer portal')
BYCASE = {('10005889', 'Click "Save".'): 'Click "Save", then "Yes" in the "Warning!" window (it asks to merge with the already existing asset).',
 ('10005795', 'Close the window without saving.'): 'Leave the page without clicking "Save Details".', ('10005796', 'Close the window without saving.'): 'Click "Cancel" (nothing is saved).'}
def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&#34;').replace("'", '&#039;')
def rules_li(h, rules, k):
    ch, st = [], {'prev': ''}
    def li(mo):
        t = html.unescape(mo.group(2)); new = t
        for r in rules:
            m = re.match(r[0], t)
            if m: new = r[1](m); break
        new = BYCASE.get((k, t), new)
        if new == t and st['prev'].startswith('Click "Change Customer"') and re.match(r'^Pick "[^"]+"\.$', t): new = t[:-1] + ' in the Customer field of the "Change Customer" window.'
        if t == 'Click "New Customer".' and not st['prev']: new = 'Click Customers in the top menu, then the "New Customer" button.'
        st['prev'] = t
        if new == t: return mo.group(0)
        ch.append((t, new)); return mo.group(1) + esc(new) + mo.group(3)
    return re.sub(r'(<li>)(.*?)(</li>)', li, h or '', flags=re.S), ch
def rules_pre(h, steps):
    ch = []
    def li(mo):
        t = html.unescape(mo.group(2)); new = t
        for rx, f in PRE: new = re.sub(rx, f, new)
        if t.startswith('Sign in as a user whose role') and 'AP/AR' not in t and re.search(r'Print credit memo', html.unescape(steps)): new += " The role also needs 'View and Manage AP/AR Data' (it shows the customer's Invoices tab)."
        if t.startswith('Sign in as a user whose role') and re.search(r"AccountingHub.s Invoices list", html.unescape(steps)): new += " The role also needs 'Accounting access' and Sales 'View' under Accounting."
        if new == t: return mo.group(0)
        ch.append((t, new)); return mo.group(1) + esc(new) + mo.group(3)
    return re.sub(r'(<li>)(.*?)(</li>)', li, h or '', flags=re.S), ch
def plan_case(k, c):
    if k in NOTBUILT: p2, c1, s2, c2 = c['preconditions'], [], c['steps'], []
    else:
        s2, c2 = rules_li(c['steps'], STEP, k); p2, c1 = rules_pre(c['preconditions'], s2)
    e = c['expected']; m = re.search(r'<p>(AUTOMATION:[^<]*)</p>\s*$', e); assert m, k
    old = html.unescape(m.group(1)); assert old.startswith('AUTOMATION: Not available on Build'), (k, old)
    miss = NOTBUILT.get(k) or PARTLY.get(k)
    line = f'Partly checked against build {BUILD} on {DAY}; not seen on that build: {miss}.' if miss else f'Last checked against build {BUILD} on {DAY}.'
    new = f'AUTOMATION: Not available on Build to test Yet - Last checked {DAY}' if k in NOTBUILT else 'AUTOMATION: READY'
    e2 = re.sub(r'<p>(Last|Partly) checked against build[^<]*</p>', '', e[:m.start()]) + f'<p>{esc(line)}</p><p>{esc(new)}</p>' + e[m.end():]
    f = {'expected': e2}
    if p2 != c['preconditions']: f['preconditions'] = p2
    if s2 != c['steps']: f['steps'] = s2
    return f, {'pre': c1, 'steps': c2, 'marker': (old, new), 'miss': miss, 'base_version': c['version_no'], 'updated_by': c['updated_by']}
if __name__ == '__main__':
    B = json.load(open(sys.argv[1])); OUT = sys.argv[2]; PLAN, INFO, SKIP = {}, {}, {}
    for k, c in sorted(B.items()):
        t = html.unescape(re.sub('<[^>]+>', ' ', c['steps'])); mk = html.unescape(c['expected'][-400:])
        if c['created_by'] == 2: SKIP[k] = 'Vladimir Tomovic'
        elif c['automation_status'] == 3: SKIP[k] = 'Automated'
        elif 'AUTOMATION: HOLD' in mk: SKIP[k] = 'on hold'
        elif LATER.search(t) or (LATER.search(html.unescape(c['preconditions'])) and re.search('QuickBooks|Public API', c.get('section_path') or '')): SKIP[k] = 'later pass: ' + LATER.search(t + c['preconditions'])[0]
        else: PLAN[k], INFO[k] = plan_case(k, c)
    json.dump(PLAN, open(f'{OUT}/plan.json', 'w')); json.dump(INFO, open(f'{OUT}/plan-info.json', 'w')); json.dump(SKIP, open(f'{OUT}/skip.json', 'w'))
    print('planned', len(PLAN), '| skipped', collections.Counter(SKIP.values()))
    print('markers', collections.Counter(v['marker'][1][:70] for v in INFO.values()), '| partly', sum(bool(v['miss']) for v in INFO.values()))
    print('pre edits', sum(bool(v['pre']) for v in INFO.values()), '| step edits', sum(bool(v['steps']) for v in INFO.values()))
    left = collections.defaultdict(set)
    for k, f in PLAN.items():
        done = {a for a, _ in INFO[k]['steps']}
        for x in re.findall(r'<li>(.*?)</li>', B[k]['steps'], re.S):
            x = html.unescape(re.sub('<[^>]+>', '', x))
            if x not in done and k not in NOTBUILT: left[re.sub(r'"[^"]*(ST-|\d)[^"]*"', '"X"', x)].add(k)
    json.dump({a: sorted(b) for a, b in left.items()}, open(f'{OUT}/untouched-steps.json', 'w'))
    print('kinds of step left as they are:', len(left))
