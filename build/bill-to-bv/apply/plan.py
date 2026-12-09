# Build-verification plan for Bill To (TMS folder 10000025) on QA site qb1, build v26.48.3-eb29626, 9 Dec 2026.
# Only routes/labels seen on the build this pass (../probe/q01-q11, ../qbo/z01-z04). Expected substance untouched; only the last-checked line and the AUTOMATION line change there.
# Never planned: Vladimir Tomovic's tests (TMS user 2, Rule 38) and the 12 release-day tests (the staging worker owns them; stamped separately).
# Run results: none exist on any run item today; the QA lead said update anyway (9 Dec 2026).
import json, re, html, sys, os, collections
D = os.path.dirname(os.path.abspath(__file__))
B = json.load(open(sys.argv[1])); REL = set(open(os.path.join(D, '..', 'release-day-ids.txt')).read().split())
SET = 'click your location name and initials at the top right, then Settings'
CUST = 'Customers in the top menu, then click the name; type it in Search if it is not listed'
WOS = 'type its number in the search box at the top of the page and click its row in the results'
QBC = 'in QuickBooks, Customer Hub in the left menu, then Customers & leads; type the name in Search and click it'
QBS = 'the search bar at the top of QuickBooks ("Navigate. Find transactions, contacts, help, reports, and more.")'
STEP = [
 (r'^Use a build that has Internal Work Orders \(internal customers and No Charge work orders\)\.$', lambda m: f'Internal Work Orders is turned on ({SET}; the Work Orders tab, switch on "Internal Work Orders", then "Save Settings"; the first time, a window "Which customers are your own company?" opens: click "Do This Later").'),
 (r'^Open Customers\.$', lambda m: 'Click Customers in the top menu.'),
 (r'^Open the CSV file\.$', lambda m: "Open the downloaded CSV file from your browser's downloads list."),
 (r'^Open the credits of "(.+?)"( again)? on its customer page\.$', lambda m: f'Open the customer page of "{m[1]}"{m[2] or ""} ({CUST}), then click the Invoices tab (the "Issue Credit" button is there).'),
 (r'^Open the imported invoice\.$', lambda m: "Click the imported invoice's row in the Invoices tab."),
 (r'^Open the Work Orders list\.$', lambda m: 'Click Work Orders in the top menu, then the "List" icon button at the top right.'),
 (r'^Open (Board View|Tech View)\.$', lambda m: f'Click the "{m[1]}" icon button at the top right of the Work Orders page.'),
 (r'^Open the part sale\.$', lambda m: 'Open the part sale (Parts in the top menu, then Part Sales in the left menu; clear the Status filter if it is not listed).'),
 (r'^Click Change Bill To in the banner\.$', lambda m: 'Click the "Change Bill To" button in the Credit Hold banner.'),
 (r'^Start on the work order page\.$', lambda m: f'Start on the work order\'s page ({WOS}).'),
 (r'^Create a work order from the due maintenance service of "(.+?)"\.$', lambda m: f'Open the page of asset "{m[1]}" (Customers in the top menu, open its owner\'s customer page, click the Assets tab, then click the asset\'s row), click the Maintenance tab, and create a work order from its due maintenance service.'),
 (r'^Open the (invoice|estimate|new invoice)\'s (PDF|document|printed document)( \(PDF\))?( again)?\.$', lambda m: f'Click the print icon ("Print") on the Finance tab{m[4] or ""}; the {m[1]}\'s PDF opens in a new tab.'),
 (r'^Confirm the change\.$', lambda m: 'Click "Update Customer".'),
 (r'^Open the work order\.$', lambda m: f'Open the work order ({WOS}).'),
 (r'^Open the page of asset "(.+?)"\.$', lambda m: f'Open the page of asset "{m[1]}" (Customers in the top menu, open its owner\'s customer page, click the Assets tab, then click the asset\'s row).'),
 (r'^Open the Edit Customer window of (.+?)\.$', lambda m: f'Open the customer page of {m[1]} ({CUST}), then click the edit icon at the top right of the customer card (the "Edit Customer" window opens).'),
 (r'^Open the customer page of the organization\'s Counter Sale customer\.$', lambda m: f'Open the customer page of the organization\'s Counter Sale customer ({CUST}).'),
 (r'^(On the Customers page, click "New Customer"|Click New Customer|Click "New Customer")\.$', lambda m: 'Click Customers in the top menu, then the "New Customer" button.'),
 (r'^Click "?Create Work Order"?\.$', lambda m: 'Click Work Orders in the top menu, then the "Create Work Order" button (the "New Work Order" window opens).'),
 (r'^(Click|Hover over) the Bill To value\.$', lambda m: f'{m[1]} the "Bill To" field on the work order\'s Customer card.'),
 (r'^Hover over the Pays for counter\.$', lambda m: 'Hover over the "Pays for" counter on the customer card.'),
 (r'^Open the Sales by Customer report for today\.$', lambda m: 'Open the Sales By Customer report for today (Reports in the top menu, then "Sales By Customer" under PERFORMANCE).'),
 (r'^Open work order (BT-[A-Za-z0-9-]+)( again)?\.$', lambda m: f'Open work order {m[1]}{m[2] or ""} ({WOS}).'),
 (r"^Open work order (BT-[A-Z0-9-]+)'s Finance tab\.$", lambda m: f"Open work order {m[1]}'s Finance tab ({WOS}, then click the Finance tab)."),
 (r"^Open part sale (BT-[A-Z0-9-]+)'s Finance tab\.$", lambda m: f"Open part sale {m[1]}'s Finance tab (Parts in the top menu, then Part Sales in the left menu; clear the Status filter if it is not listed; click it, then the Finance tab)."),
 (r'^Open part sale (BT-[A-Z0-9-]+)( again)?\.$', lambda m: f'Open part sale {m[1]}{m[2] or ""} (Parts in the top menu, then Part Sales in the left menu; clear the Status filter if it is not listed).'),
 (r'^Open the customer page of "(.+?)"( again)?\.$', lambda m: f'Open the customer page of "{m[1]}"{m[2] or ""} ({CUST}).'),
 (r'^Open "(.+?)"\'s page\.$', lambda m: f'Open the customer page of "{m[1]}" ({CUST}).'),
 (r'^Click "Edit Customer"\.$', lambda m: 'Click the edit icon at the top right of the customer card (the "Edit Customer" window opens).'),
 (r'^Open (its )?Edit Customer( window)?( again)?\.$', lambda m: f'Click the edit icon at the top right of the customer card{(" " + m[3].strip()) if m[3] else ""} (the "Edit Customer" window opens).'),
 (r'^Open its Edit Customer window\.$', lambda m: 'Click the edit icon at the top right of its customer card (the "Edit Customer" window opens).'),
 (r'^Open the Edit Customer window again\.$', lambda m: 'Click the edit icon at the top right of the customer card again (the "Edit Customer" window opens).'),
 (r'^Click "?Reverse"? on the invoice\.$', lambda m: 'On the Finance tab, click the three dots on the invoice, then "Reverse".'),
 (r'^Confirm the reverse\.$', lambda m: 'Click "Reverse" in the Warning window.'),
 (r"^Open the Work Order Log from the work order's menu\.$", lambda m: 'Click the three dots at the top right of the work order, then "Audit Log" (the "Work Order Log" window opens).'),
 (r'^Open the Unexported report\.$', lambda m: 'Open the QB Unexported report (Reports in the top menu, then "QB Unexported" under ACCOUNTING).'),
 (r"^Open the invoice's email window\.$", lambda m: 'Click the envelope icon ("Send Email") on the Finance tab (the "Sending invoice" window opens).'),
 (r'^Click the "Customer" chip\.$', lambda m: 'Click the "Customer:" filter above the list (it reads "Customer: All customers" until a name is ticked).'),
 (r'^Click the Customer chip\.$', lambda m: 'Click the "Customer:" filter above the list (it reads "Customer: All customers" until a name is ticked).'),
 (r'^Open the statement of "(.+?)" with today as its end date\.$', lambda m: f'Open the statement of "{m[1]}" with today as its end date (its customer page, Invoices tab, then the print icon "Print statement").'),
 (r"^In QuickBooks, search invoices for (.+?)'s invoice number\.$", lambda m: f"In QuickBooks, type {m[1]}'s invoice number in {QBS} and look under Transactions."),
 (r"^In QuickBooks, open the invoice with (.+?)'s invoice number\.$", lambda m: f"In QuickBooks, type {m[1]}'s invoice number in {QBS} and click the Invoice row under Transactions; the invoice shows its Customer."),
 (r'^In QuickBooks, open the customer "(.+?)" and its transactions\.$', lambda m: f'In QuickBooks, open the customer "{m[1]}" ({QBC}); its Transaction List tab shows its transactions.'),
 (r'^In QuickBooks, search customers for "(.+?)"\.$', lambda m: f'In QuickBooks, search customers for "{m[1]}" (Customer Hub in the left menu, then Customers & leads; type it in Search).'),
]
PORTAL = 'AUTOMATION: HOLD - customer portal only exists on staging; this case cannot run on the QA branch'
STAMP = 'Last checked against build v26.48.3-eb29626 (QA site qb1) on 12/9/2026.'
PART = 'Partly checked against build v26.48.3-eb29626 (QA site qb1) on 12/9/2026; not yet seen on that build: '
UNSEEN = [
 (r'"Remove as default Bill To"', 'the "Remove as default Bill To" window'),
 (r'OPEN PAYMENTS|Open Payments|OPEN DEPOSITS|Open Deposits|Go To Invoice|Reverse the deposit', 'the window that stops Reverse while payments or deposits are on the invoice'),
 (r'Change Bill To', 'the Credit Hold banner and its "Change Bill To" button'),
 (r'Move Customers|Move 1 Customer', 'the Move Customers window'),
 (r'due maintenance service', 'a due maintenance service and the way a work order is made from it'),
 (r'On production', 'the production side of the comparison (this pass checked the QA site only)'),
]
def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&#34;').replace("'", '&#039;')
def plain(h): return html.unescape(re.sub(r'<[^>]+>', '\n', h or ''))
def apply_rules(h, rules, ctx):
    ch = []
    def li(mo):
        t = html.unescape(mo.group(2)); new = t
        for r in rules:
            m = re.match(r[0], new)
            if m: new = r[1](m); break
        if new == 'Click "New Work Order".' and (ctx.get('wo_page') or ctx['i'] == 0): new = 'Click Work Orders in the top menu, then the "Create Work Order" button (the "New Work Order" window opens).'
        if new in ('Click Delete.', 'Click "Delete".') and ctx['i'] == 0: new = 'Click the "Delete" button.'
        mm = re.match(r'^Pick "(.+?)"( \(and its asset if asked\))?\.$', new)
        if mm and ctx.get('prev', '').startswith(('Click Change Customer', 'Click "Change Customer"', 'In the second tab, click "Change Customer"')) or (mm and 'click "Change Customer"' in ctx.get('prev', '')): new = f'In the Change Customer window, pick "{mm[1]}" in the Customer field{mm[2] or ""}.'
        ctx['i'] += 1; ctx['prev'] = t
        if new == t:
            return mo.group(0)
        ch.append((t, new)); return mo.group(1) + esc(new) + mo.group(3)
    return re.sub(r'(<li>)(.*?)(</li>)', li, h or ''), ch
def plan_case(k, c):
    ps, st = plain(c['preconditions']), plain(c['steps'])
    ctx = {'wo_page': bool(re.search(r'Work Orders page', ps + st)) and not re.search(r'customer page', st[:st.find('New Work Order')] if 'New Work Order' in st else '')}
    ctx['i'] = 99; ctx['prev'] = ''; p2, c1 = apply_rules(c['preconditions'], STEP, ctx); ctx['i'] = 0; ctx['prev'] = ''; s2, c2 = apply_rules(c['steps'], STEP, ctx)
    e = c['expected']; blob = ps + ' ' + st + ' ' + c['title']
    portal = bool(re.search(r'[Ss]ign in to the customer portal|customer portal as|portal payment page|deposit link|in the customer portal', ps + ' ' + st))
    unseen = [w for r, w in UNSEEN if re.search(r, ps + ' ' + st)]
    if portal: unseen.insert(0, 'the customer portal (not reachable from this QA site; the portal runs on staging)')
    m = re.search(r'<p>(AUTOMATION:[^<]*)</p>\s*$', e); assert m, k
    old = html.unescape(m.group(1)); new = old
    api = bool(re.search(r'Public API key|Public API documentation', ps))
    ah = 'AccountingHub' in blob
    if ah: unseen.append('AccountingHub (the Accounting module is not switched on for this test site)')
    if portal: new = PORTAL
    elif ah and (old.startswith('AUTOMATION: Not available') or old == 'AUTOMATION: READY'): new = 'AUTOMATION: HOLD - the Accounting module (AccountingHub) is not switched on for this test site'
    elif api and old.startswith('AUTOMATION: Not available'): new = 'AUTOMATION: HOLD - not manually testable (developer/automated check only)'
    elif re.search(r'On production', st) and old.startswith('AUTOMATION: Not available'): new = 'AUTOMATION: Not available on Build to test Yet - Last checked 12/9/2026'
    elif old.startswith('AUTOMATION: Not available on Build to test Yet'): new = 'AUTOMATION: READY'
    line = ('<p>' + esc(PART + '; '.join(unseen) + '.') + '</p>') if unseen else '<p>' + esc(STAMP) + '</p>'
    e0 = re.sub(r'<p>(Last|Partly) checked against build[^<]*</p>', '', e[:m.start()])
    e2 = e0 + line + '<p>' + esc(new) + '</p>' + e[m.end():]
    f = {}
    if p2 != c['preconditions']: f['preconditions'] = p2
    if s2 != c['steps']: f['steps'] = s2
    f['expected'] = e2
    return f, {'pre': c1, 'steps': c2, 'marker': (old, new), 'unseen': unseen, 'base_version': c['version_no'], 'updated_by': c['updated_by']}
if __name__ == '__main__':
    PLAN, INFO, SKIP = {}, {}, {}
    for k, c in sorted(B.items()):
        if c['created_by'] == 2: SKIP[k] = 'Vladimir Tomovic'; continue
        if k in REL: SKIP[k] = 'release-day (staging worker)'; continue
        if c['automation_status'] == 3: SKIP[k] = 'Automated'; continue
        PLAN[k], INFO[k] = plan_case(k, c)
    json.dump(PLAN, open(f'{D}/plan.json', 'w'), indent=1); json.dump(INFO, open(f'{D}/plan-info.json', 'w'), indent=1); json.dump(SKIP, open(f'{D}/skip.json', 'w'), indent=1)
    print('planned', len(PLAN), '| skipped', collections.Counter(SKIP.values()))
    print('markers', collections.Counter(v['marker'][1][:70] for v in INFO.values()))
    print('partly', sum(1 for v in INFO.values() if v['unseen']), collections.Counter(u[:50] for v in INFO.values() for u in v['unseen']))
    print('pre edits', sum(1 for v in INFO.values() if v['pre']), '| step edits', sum(1 for v in INFO.values() if v['steps']))
    print('rule hits', collections.Counter(re.sub(r'BT-[A-Z0-9-]+', 'BT-x', n)[:80] for v in INFO.values() for _, n in v['pre'] + v['steps']).most_common(40))
