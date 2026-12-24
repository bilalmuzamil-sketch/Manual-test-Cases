#!/usr/bin/env python3
"""edit_tests_new_tester.py — 24 Dec 2026, Rule 171: the wording corrections of `build/new-qa-audit-2026-12-24.md`, on the QA lead's yes ("1. A - Yes", 24 Dec) so that a new tester passes each test from its text alone.
Ship To (run 70), Bill To (run 62), Credit Terms (run 66). Each change is an exact replacement that must match once; Vladimir's (2) and Automated (3) cases are refused; before-texts saved in edits-1224b/; read back.
Usage: python3 edit_tests_new_tester.py [--apply | --local] [--old = Bill To + Credit Terms] [ids…]   --local = change only e2e/cases/*.json, to try the script on the new words before the test is touched"""
import glob, html, json, os, re, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'; AP = '--apply' in sys.argv; LOC = '--local' in sys.argv; ONLY = [a for a in sys.argv[1:] if a.isdigit()]
def c(m, u, b=None):
    r = subprocess.run(['curl', '-s', '-m', '60', '-X', m, '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + (['-H', 'Content-Type: application/json', '--data', json.dumps(b)] if b is not None else []) + [B + u], capture_output=True, text=True)
    try: return json.loads(r.stdout)
    except Exception: return {'raw': r.stdout[:300]}
P, S, X = 'preconditions', 'steps', 'expected'
DONE = 'Last checked against build v26.52.2-9d4c7d0 (QA site sv13430) on 12/24/2026.'
DEL = ('Click "Delete".', 'Click "Delete", then "Delete" again in the window that asks "Are you sure you want to delete this tax?".')
FIN = 'clear the Status filter if it is not listed), then click its Finance tab.'
AUTO = 'Automated check only, not for a manual tester: a person cannot do these steps by hand.'
AUTO_IDS = '10005682 10005550 10005551 10005564 10005596 10005605 10005635 10005658 10005676 10005677 10005678 10005779 10007825 10007826 10007838 10007839 10007897 10007905 10007906 10007912'.split()
STALE = '10007827 10007891 10007892 10007893 10007894 10007895 10007896 10007898 10007914 10007915'.split()
PAID = 'invoiced today and paid in full today (this report lists an invoice only when it is paid or partly paid)'
RED = '<li>The change is saved.</li>'
DEV = lambda no, site: f'Only a developer can prepare such a work order, and each one can be used once: ask for a new one before you start (the one on {site}, {no}, was used on 23 Dec 2026) and use its number in place of the one named here.'
E = {
 '10005755': {P: [('invoiced today: work order', PAID + ': work order')]},
 '10005756': {P: [('invoiced today (work order', PAID + ' (work order')]},
 '10005757': {P: [('all invoiced today.', 'all ' + PAID + '.')]},
 '10005758': {P: [('invoiced today (work order', PAID + ' (work order')]},
 '10006561': {P: [('invoiced today (work order', PAID + ' (work order')]},
 '10005620': {P: [('whose Ship To reads "This customer" (work order ST-S5-14).', 'whose Ship To reads "This customer" and whose Bill To is another customer, "ST-S5-14 Payer", also created for this test (work order ST-S5-14). For a user who cannot edit work orders, "Bill To" shows only when somebody else pays.')]},
 '10005644': {P: [('Commercial Transport and Heavy Haul Limited"', 'Commercial Transport and Heavy Haul Limited Partnership"'), ('6090 Okanagan Valley Industrial Park Boulevard Northeast, Kelowna', '6090 Okanagan Valley Industrial Park Boulevard Northeast Building Fourteen Loading Dock South Entrance, Kelowna')]},
 '10007848': {P: [('note their numbers.</li>', 'note their numbers.</li><li>Use a browser window about 700 pixels high (a small laptop screen). In a taller window all 25 lines fit and nothing has to scroll.</li>')]},
 '10007808': {S: [('<li>Click "Delete" in the Confirmation window.</li><li>Back in the first tab, without reloading, pick "ST-TP-6 Depot" in the "Ship To" field.</li>', '<li>In the first tab, click the "Ship To" field so that its list is open (the list is read again each time it opens, so open it before the address is deleted).</li><li>In the second tab, click "Delete" in the delete window.</li><li>Back in the first tab, without reloading, click "ST-TP-6 Depot" in the list that is still open.</li>')],
    X: [('<p><strong>Step 10:</strong></p>', '<p><strong>Step 11:</strong></p>'), ('<p><strong>Step 9:</strong></p>', '<p><strong>Step 10:</strong></p>'), ('<p><strong>Step 8:</strong></p>', '<p><strong>Step 8:</strong></p><ul><li>The list shows "ST-TP-6 Yard" and "ST-TP-6 Depot".</li></ul><p><strong>Step 9:</strong></p>')]},
 '10007804': {S: [('clear the Status filter if it is not listed).', FIN)]}, '10007898': {S: [('clear the Status filter if it is not listed).', FIN)]}, '10007911': {S: [('clear the Status filter if it is not listed).', FIN)]},
 '10005783': {P: [('note the ids of the customer and the asset.', 'and a contact; note the ids of the customer and the asset.')], S: [('<li>Open the Finance tab.</li>', '<li>On the Customer card, click "Contact" and pick the customer\'s contact (a work order made through the Public API has none, and without a contact the Finance tab stays grey). Click "Yes" if it asks to change the asset\'s contact too.</li><li>Open the Finance tab.</li>')],
    X: [('<p><strong>Step 5:</strong></p>', '<p><strong>Step 5:</strong></p><ul><li>The Contact shows the customer\'s contact.</li></ul><p><strong>Step 6:</strong></p>')]},
 '10005780': {X: [('<p><strong>Step 1:</strong></p><ul><li>The response is 200 and names "ST-API-1 Shop".</li>', '<p><strong>Step 1:</strong></p><ul><li>The response is 200 and holds the id of "ST-API-1 Shop" in "company_id" (this answer gives the customer\'s id, not the name).</li>')]},
 '10007824': {X: [('The request is accepted and the response names "ST-V35-8 Second Shop".', 'The request is accepted and the answer holds the id of "ST-V35-8 Second Shop" in "company_id" (this answer gives the customer\'s id, not the name).')]},
 '10007908': {X: [(RED, '<li>The change is saved. Two red messages ("Not found" and "Failed to load vehicle data. Please try again.") may show for a few seconds: the app shows them without Ship To too, so they do not fail this test (QA lead, 24 Dec 2026).</li>')]},
 '10005682': {P: [('its default Ship To.</li>', 'its default Ship To.</li><li>The New Work Order window and the Public API always ask for an asset, so a work order without one can only be made behind the screens.</li>')]},
 '10005893': {P: [('<li>Have a No Charge work order for "ST-S11-24 Shop" created for this test whose Ship To is "ST-S11-24 Yard", completed (work order ST-S11-24).</li>', '<li>Make sure "Internal Work Orders" is on in Settings → Work Orders (it applies to the whole organization; turn it off again after the test if it was off), and that Settings → Internal Work Orders has at least one No Charge category.</li><li>Have a No Charge work order for "ST-S11-24 Shop" created for this test whose Ship To is "ST-S11-24 Yard", completed (work order ST-S11-24). To make it No Charge, click the three dots of the work order, then "Convert to No Charge", pick a category and click "Convert to No Charge".</li>')]},
 '10005798': {S: [('Click Work Orders in the top menu.', 'Click Work Orders in the top menu, click the "All" tab, clear the filters if any is set (for example "Status: Invoiced"), then click "Search" and type the number of work order ST-REL-14 (the list shows one page at a time).')]},
 '10005799': {S: [('then the "Board View" icon button at the top right.', 'then the "Board View" icon button at the top right, then the "All" tab; clear the filters if any is set (for example "Status: Invoiced") and type the number of work order ST-REL-15 in Search.'), ('and find the assigned technician.', ', then the "All" tab; type the number of work order ST-REL-15 in Search and find the assigned technician.')]},
 '10006538': {S: [DEL]}, '10007807': {S: [DEL]}, '10007819': {S: [DEL]}, '10007821': {S: [DEL]}, '10007829': {S: [DEL]},
 '10005891': {S: [('<li>Click "Save".</li>', '<li>Click "Save", then "Yes" in the "Warning!" window (it asks to merge with the already existing asset).</li>')]},
 '10007903': {S: [('Click "Yes" in the "Warning!" window.', 'Click "Yes" in the "Warning!" window. If the app then asks for the mileage, type any number and click "Finish Work Order" again.')]},
 '10007828': {X: [('"Create invoice" can\'t be used and no invoice is created.', '"Create invoice" can\'t be used and no invoice is created. It may not look grey: clicking it does nothing.')]},
 '10005771': {P: [('<li>This check needs the QuickBooks sync to fail, which a tester cannot cause on purpose.</li>', '<li>Have a tax created for this test, "ST-S13-11 Unmatched" at 12%, with Tax Labor, Tax Parts and Tax Shop Supplies all on. Do not match it to anything under "ShopView Taxes" on Settings → QuickBooks: an invoice with a tax that is matched to nothing cannot be sent.</li><li>Have a customer created for this test, "ST-S13-11 Shop", with Taxes on "Default Tax Settings" and a saved Ship To address "ST-S13-11 Yard" (1311 Ellis Street, Kelowna, British Columbia V1Y 8F2) with Taxes "ST-S13-11 Unmatched".</li><li>Have a work order for "ST-S13-11 Shop" created for this test with one line carrying one part sold at $100.00, and no labor, fees or shop supplies, whose Ship To is "ST-S13-11 Yard", Complete and ready to invoice (work order ST-S13-11).</li>')],
    S: [('<li>Create an invoice with a Ship To while the sync fails.</li>', '<li>Open work order ST-S13-11\'s Finance tab (type its number in the search box at the top of the page and click its row in the results, then click the Finance tab).</li><li>Click "Create Invoice"; in the "New Customer Payment" window that opens, pick "Cash" in Payment Method and click "Make Payment" (closing that window with its X removes the invoice).</li><li>Click Reports in the top menu, then "QB Unexported" under ACCOUNTING.</li>')],
    X: [('<p><strong>Step 1:</strong></p><ul><li>The invoice appears in the Unexported report.</li></ul>', '<p><strong>Step 1:</strong></p><ul><li>The estimate shows the tax "ST-S13-11 Unmatched" at $12.00 and a total of $112.00.</li></ul><p><strong>Step 2:</strong></p><ul><li>The invoice is created.</li></ul><p><strong>Step 3:</strong></p><ul><li>The invoice appears in the Unexported report.</li></ul>')]},
 '10005698': {P: [('On the QA site sv13430 a developer has prepared one: use work order S13430-20950 in place of ST-S8-19. Its customer is Test-SV-13430 Shop A, its Ship To is Test-SV-13430 Hint, and the customer default is Test-SV-13430 Yard. It can be used once.', DEV('S13430-20950', 'the QA site sv13430'))]},
 '10006539': {P: [('On the QA site sv13430 use work order S13430-21557 in place of ST-S8-27 (its customer is Test-SV-13430 S27 Shop, its Ship To is Test-SV-13430 S27 Job Site, its deleted tax was Test-SV-13430 S27 Gone). It can be used once.', DEV('S13430-21557', 'the QA site sv13430'))]},
 '10005906': {P: [('Work at a location that has no tax of its own.', 'Work at a location that has no tax of its own. ShopView always asks for a tax, so ask a developer to empty the tax of a spare location; do not edit that location or make part sales there until the developer has put the tax back.'), ('Make sure the organization-wide default tax is set to "ST-S9-15 GST".', 'Make sure the organization-wide default tax is set to "ST-S9-15 GST". No screen sets it: ask the same developer, who also puts the old default back after the test.')]},
}
SELF = 'pays to itself: in Settings → Locations its Remit To is "To this address" (the app has no "no Remit To" choice; a location that pays to itself is the one without another Remit To).'
OLD = {   # Bill To (run 62) and Credit Terms (run 66)
 '10005483': {X: [('the field reads "BT-D-83 Branch (this customer)": the top row took the click.', 'the field reads "This Customer" (the customer now pays for itself): the top row took the click.')]},
 '10005413': {X: [('with an empty tick box, as in the picture', 'with a tick box that is not ticked (it shows a small dash), as in the picture')]},
 '10005425': {X: [('(the Total Price header shows only its first letter)', '(the "Total Price" header is cut off)')]},
 '10005525': {X: [('prints "Walshhaven," on one line and "British Columbia P5H 7C4" on the next, with', 'prints "Walshhaven," and "British Columbia P5H 7C4", on one line or on two, with'), ('prints "North Walterberg," on one line and the province followed by "E1P 1X4" on the next, with', 'prints "North Walterberg," and the province followed by "E1P 1X4", on one line or on two, with')]},
 '10005359': {X: [('in its own A to Z place, not moved to the top.', 'in its own A to Z place, not moved to the top. In a shop with more than 50 customers it can be second instead, right after the "(this customer)" row: "when it is not among the first 50 matches, it is listed second so the field can show its name." (Bill To PRD v35, S3-R3)')]},
 '10000935': {P: [('"Location B" has no Remit To set.', '"Location B" ' + SELF)]}, '10005339': {P: [('"Location B" has no Remit To set.', '"Location B" ' + SELF)]},
 '10005391': {P: [('Make sure the test location has no Remit To set.', 'Make sure the test location ' + SELF)]}, '10005399': {P: [('Make sure the test location has no Remit To set.', 'Make sure the test location ' + SELF)]},
 '10006545': {},
 '723885': {'title': 'Switching location keeps the same terms, counts and default', S: [('with the location switcher at the top right.', 'with the location switcher at the top right, then open the Credit Terms page again (switching location opens another page).')], X: [('The page reloads and shows exactly the same rows', 'Credit Terms shows exactly the same rows')]},
 '723900': {X: [('are the same six as before the release (App Settings, Service, Parts, Finance, Data Import, View/Manage Wages).', 'are the same seven as before the release (App Settings, Service, Parts, Finance, Integrations, Data Import, View/Manage Wages).')]},
 '723991': {S: [('Press Escape.', 'Click an empty part of the page.')]}, '723992': {S: [('Press Escape.', 'Click an empty part of the page.')]},
 '724011': {S: [('Click "Cancel".', 'Click the X at the top right of the window (if it asks "Are you sure you want to close this dialog?", click "Close").')]},
 '724189': {X: [('Credit Limit reads "$ 0.00" in grey on a light-grey, greyed box.', 'Credit Limit reads "$ 0.00" in grey and is locked. Its box is white, not light grey as in the picture: "confirmed: keep the app\'s standard disabled look (white with grey text)." (Chris Ward, SV-13846, 5 Dec 2026)')]},
 '724064': {S: [('Pick customer A as the customer.', 'Pick customer A as the customer, and one of its assets (the window asks for one).')]}, '724067': {S: [('Pick customer A as the customer.', 'Pick customer A as the customer, and one of its assets (the window asks for one).')]},
}
E['10007909'] = E['10007908']
for i in AUTO_IDS: E.setdefault(i, {}).setdefault(P, []).append(('<li>', f'<li>{AUTO}</li><li>'))   # first line of the preconditions
q = lambda s: re.sub(r'&(?!amp;|#|lt;|gt;)', '&amp;', s).replace('"', '&#34;').replace("'", '&#039;')
def rep(t, a, b, esc=True):
    if esc: a, b = q(a), q(b)
    if a == '<li>': return t.replace(a, b, 1), 1
    return t.replace(a, b), t.count(a)
NOTAIL = '10007838 10007839 10007905 10007906 10005779 10005698 10006539 10007911'.split()   # not run again on this build: their closing line stays
TAIL = re.compile(r'<p>(?:Last checked against build|Partly checked against build|Not yet checked against)[^<]*</p>(\s*(?:<p>AUTOMATION: [^<]*</p>)?)')
def tail(i, t):
    """the closing lines: the build it was last checked on; an old 'not available on the build' becomes READY; a HOLD stays"""
    m = list(TAIL.finditer(t)); hold = 'AUTOMATION: HOLD' in t; mk = re.search(r'<p>AUTOMATION: ([^<]*)</p>', t)
    if i in NOTAIL: return t, True
    if i == '10005771': t = re.sub(r'<p>AUTOMATION: HOLD[^<]*</p>', '<p>AUTOMATION: READY</p>', t)   # it can be done by hand now
    if not m and mk: return t.replace(mk[0], f'<p>{DONE}</p>' + (mk[0] if hold else '<p>AUTOMATION: READY</p>')), True
    if len(m) != 1: return t, False
    n = f'<p>{DONE}</p>' + (mk[0] if hold and mk else '<p>AUTOMATION: READY</p>'); return t[:m[0].start()] + n + t[m[0].end():], True
def local(d, body):
    """put the new words into e2e/cases/<section>.json only"""
    li = lambda h: [html.unescape(re.sub(r'<[^>]+>', '', x)).strip() for x in re.findall(r'<li>(.*?)</li>', h, re.S)]; g = lambda k: body.get(k, d[k]); cid = str(d['id'])
    for f in glob.glob(f'{H}/../e2e/cases/*.json'):
        L = json.load(open(f)); hit = [x for x in L if x['id'] == cid]
        if hit: hit[0].update(pre=li(g(P)), steps=li(g(S)), exp={n: li(b) for n, b in re.findall(r'Step (\d+):</strong></p>(.*?)(?=<p><strong>Step|\Z)', g(X), re.S)}); json.dump(L, open(f, 'w'), indent=1, ensure_ascii=False); print(cid, 'local', os.path.basename(f), [len(v) for v in hit[0]['exp'].values()])
def main():
    global E
    old = '--old' in sys.argv; run = lambda i: 62 if i.startswith('1000') else 66
    if old: E = OLD
    for i in dict.fromkeys(list(E) + ([] if old else STALE)):
        if ONLY and i not in ONLY: continue
        ch = E.get(i, {}); d = c('GET', f'/cases/{i}'); d = d.get('data', d); assert d['created_by'] != 2 and d['automation_status'] != 3, (i, 'held'); body, bad = ({'title': ch['title']} if ch.get('title') else {}), []
        for f in (P, S, X):
            t = d[f]
            for a, b in ch.get(f, []):
                t2, n = rep(t, a, b)
                if n != 1: bad.append((f, n, a[:70])); continue
                t = t2
            if i == '10006545' and f == X: t = re.sub(r'<p>What you should see today \(SV-14445.*?</p>', '', t, flags=re.S)
            if f == X and i not in ('724064', '724067'): t, ok = tail(i, t); bad += [] if ok else [('closing line', 0, t[-160:])]
            if t != d[f]: body[f] = t
        if bad: print(i, 'NOT CHANGED — text not found once:', bad); continue
        if LOC: local(d, body); continue
        if not AP: print(i, 'ok', list(body)); continue
        os.makedirs(f'{H}/edits-1224b', exist_ok=True); json.dump({k: d.get(k) for k in ('id', 'title', P, S, X, 'version_no')}, open(f'{H}/edits-1224b/{i}-before.json', 'w'), indent=1)
        c('PATCH', f'/cases/{i}', body); u = c('POST', f'/runs/{run(i) if old else 70}/items/update-version', {'case_ids': [int(i)]}); z = c('GET', f'/cases/{i}'); z = z.get('data', z)
        print(i, 'v', d['version_no'], '→', z.get('version_no'), 'read back', all(html.unescape(z.get(k) or '') == html.unescape(v) for k, v in body.items()), '| run', str(u)[:80])
if __name__ == '__main__': main()
