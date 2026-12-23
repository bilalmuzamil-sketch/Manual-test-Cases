# QA lead, 23 Dec 2026: "Yes to all four" + "No on hold test case should be on hold without something that can release them".
# Four approved changes + the 6 outside-connection tests released (the API Documentation page has "Send API Request": seen 23 Dec, walks w121, w123, w125) + a named release on every hold that had none.
# Expected results never change; only the checked line and the marker at their end do. Usage: plan_release.py <shipto plan dir> <billto plan dir>
import json, sys, re, os; sys.path.insert(0, os.path.abspath('../../bill-to-bv/tms')); DS, DB = map(os.path.abspath, sys.argv[1:3]); os.chdir('../../bill-to-bv'); from tms_client import TMS
from concurrent.futures import ThreadPoolExecutor
q = lambda s: s.replace('&', '&amp;').replace('"', '&#34;').replace("'", '&#039;')
B = 'v26.50.4-8e20e02 (QA site sv13430)'; NA = 'AUTOMATION: Not available on Build to test Yet - Last checked 12/23/2026'
def tail(e, checked, marker):
    x, n = re.subn(r'(<p>(?:Last|Partly) checked against build [^<]*</p>\s*)?<p>AUTOMATION: [^<]*</p>\s*$', lambda m: (f'<p>{q(checked)}</p>' if checked else (m.group(1) or '')) + f'<p>{q(marker)}</p>', e); assert n == 1; return x
def sub(s, a, b, k=1): a, b = q(a), q(b); assert s.count(a) == k, (a, s.count(a)); return s.replace(a, b)
C = {}; ids = [10005698, 10006539, 10007847, 10007850, 10007807, 10007829, 10007830, 10006546, 10005780, 10005782, 10005783, 10005784, 10007814, 10007824, 10005550, 10005596, 10005605, 10005677, 10005678, 10005551, 10005564, 10005635, 10005676, 10005658, 10005771, 10007825, 10007826, 10005594, 10005595, 10005574, 10005779, 10007838, 10007839]
for i, c in zip(ids, ThreadPoolExecutor(8).map(lambda i: TMS().case(i), ids)): C[i] = c
N = {i: {k: C[i][k] for k in ('preconditions', 'steps', 'expected')} for i in ids}
# 1. Reopening a paid work order: the route of Bill To C10000673 (Chris Ward, question 42).
OLD = '''. Only work orders from before Create Invoice marked work orders Invoiced are like this (Chris Ward, Bill To question sheet, question 42, 10 Dec 2026: "The action exists, but only on old data. Adding a line to a Complete work order whose invoice is Sent or Paid (from before Create Invoice marked work orders Invoiced) creates a new work order, and the Bill To is copied onto it."). New work orders can never reach this state; on a QA site ask a developer to set a paid work order back to Complete keeping its invoice and payment.'''
for i, w, exp in ((10005698, 'ST-S8-19', 'invoiced and paid in full (work order ST-S8-19).'), (10006539, 'ST-S8-27', 'invoiced and paid in full (work order ST-S8-27).')):
    n = N[i]; n['preconditions'] = sub(n['preconditions'], exp, f'whose status is Complete while its invoice is Paid in full (work order {w})' + OLD)
    n['steps'] = sub(n['steps'], f"Reopen work order {w} onto a new work order with the work order's reopen action.", f'On its Lines tab click "New Line", type a title (for example "Added after paid") and click "Save & Close". The app puts the new line on a new work order: open it (Work Orders in the top menu; it is the newest work order of "{w} Shop" and holds the line you added).')
    n['expected'] = tail(n['expected'], f'Partly checked against build {B} on 12/23/2026; not seen on that build: an old paid work order whose status is Complete (a developer has to set one).', NA)
# 2. Dipesh's changes not on the build yet.
for i, w in ((10007847, "documents you can't edit listed first"), (10007850, 'the message "Update All can change up to 500 documents at once. Choose Just The Saved Address."'), (10007807, 'the tax can be deleted straight after its only work order is deleted'), (10007829, 'the tax can be deleted straight after its only part sale is deleted'), (10007830, "an older version compared with the customer's address as it is now")):
    N[i]['expected'] = tail(N[i]['expected'], f'Partly checked against build {B} on 12/23/2026; not on that build yet: {w}.', NA)
# 3. Bill To C10006546: Net 30, so the invoice can be charged to the account.
n = N[10006546]; n['preconditions'] = sub(n['preconditions'], 'all on the COD credit term.', 'all on the Net 30 credit term, so the invoice can be charged to the account and stays unpaid.')
n['steps'] = sub(n['steps'], 'Straight away, before the Bill To change finishes saving, click "Create Invoice".', 'Straight away, before the Bill To change finishes saving, click "Create Invoice", then click "Charge Account" in the payment window.')
# 4. The outside-connection tests: by hand on the API Documentation page.
SEND = 'You have a Public API key for the organization: in Settings → Open API click "Create API Key", type a Name, leave Permissions on Full Access, click "Save" and copy the key. The requests are sent by hand from "API Documentation" on the same page: click the request\'s name in the list on the left, paste the key in "Token" and fill the boxes the step names, then click "Send API Request". The answer shows under "Response Preview".'
ID = ' The id of a customer, asset or work order is the long code in the browser\'s address bar while its page is open.'
for i in (10005780, 10005782, 10005783, 10005784, 10007814, 10007824):
    p, k = re.subn(r'<li>You have a Public API key for the organization.*?REST client \(for example Postman\) to send requests\.</li>', lambda m: '<li>' + q(SEND + ID) + '</li>', N[i]['preconditions'], flags=re.S); assert k == 1, i; N[i]['preconditions'] = p
    N[i]['expected'] = tail(N[i]['expected'], f'Last checked against build {B} on 12/23/2026.', 'AUTOMATION: READY' if i not in (10005783, 10005784) else 'AUTOMATION: HOLD - step 1 says "200" but a created work order answers "201 Created"; released when the QA lead approves that wording (asked 12/23/2026)')
G = lambda w: f'In API Documentation open Work Orders → "Get work order", paste the id of work order {w} in "id" and click "Send API Request"'
st = N[10005780]; st['steps'] = sub(sub(st['steps'], 'Send the Public API request "Get work order", for work order ST-API-1.', G('ST-API-1') + '.'), 'Send the Public API request "Get invoice with totals", for work order ST-API-1\'s invoice.', 'Open Invoices → "Get invoice with totals", paste the id of work order ST-API-1\'s invoice in "id" and click "Send API Request" (to get that id, send Invoices → "List invoices" with the invoice number in "invoice_number": it is the first "id" in the answer).')
st = N[10005782]; st['steps'] = sub(st['steps'], 'Send the Public API request "Update asset", for "ST-API-3 Unit", changing its Notes to "ST-API-3 updated".', 'In API Documentation open Assets → "Update asset", paste the id of "ST-API-3 Unit" in "id", replace the text in the Body box with { "notes": "ST-API-3 updated" } and click "Send API Request".')
CR = lambda n: f'In API Documentation open Work Orders → "Create work order", replace the text in the Body box with {{ "location_id": "...", "company_id": "...", "vehicle_id": "..." }} holding the ids of your location (send Locations → "List locations" to get it), of "{n} Shop" and of "{n} Unit", and click "Send API Request".'
st = N[10005783]; st['steps'] = sub(st['steps'], 'Send the Public API request that creates a work order for "ST-API-4 Shop" on asset "ST-API-4 Unit".', CR('ST-API-4'))
st = N[10005784]; st['steps'] = sub(st['steps'], 'Send the Public API request "Create work order" for "ST-API-5 Shop" on asset "ST-API-5 Unit".', CR('ST-API-5'))
st = N[10007814]; st['steps'] = sub(sub(st['steps'], 'Send the Public API request "Get work order", for work order ST-API-6.', G('ST-API-6') + '.'), 'Send the Public API request "Get work order", for work order ST-API-6, again.', 'Send the request "Get work order" for work order ST-API-6 again, as in step 1.')
st = N[10007824]; st['steps'] = sub(st['steps'], 'Send the Public API request "Update work order", changing the customer of work order ST-V35-8 to "ST-V35-8 Second Shop" and its contact to one of that customer\'s contacts (the documentation requires both).', 'In API Documentation open Work Orders → "Update work order", paste the id of work order ST-V35-8 in "id", replace the text in the Body box with { "company_id": "...", "customer_id": "..." } holding the id of "ST-V35-8 Second Shop" and the id of its contact (send Customers → "List contacts for customer" with the customer\'s id to get it), and click "Send API Request".')
st['preconditions'] = sub(st['preconditions'], "set as its default Ship To; note the customer's id.", "set as its default Ship To, and one contact; note the customer's id.")
# 5. Every other hold names what releases it.
R = 'released by one direct run in the test browser (asked the QA lead 12/23/2026)'
for i in (10005550, 10005596, 10005605, 10005677, 10005678): N[i]['expected'] = tail(N[i]['expected'], None, f'AUTOMATION: HOLD - the screen never sends this request; {R}')
for i in (10005551, 10005564, 10005635, 10005676): N[i]['expected'] = tail(N[i]['expected'], None, f'AUTOMATION: HOLD - a tester cannot make the save fail by hand; {R}')
N[10005658]['expected'] = tail(N[10005658]['expected'], None, f'AUTOMATION: HOLD - a tester cannot stop the suggestions from loading by hand; {R}')
N[10005771]['expected'] = tail(N[10005771]['expected'], None, f'AUTOMATION: HOLD - a tester cannot make the QuickBooks sync fail by hand; {R}')
for i in (10007825, 10007826): N[i]['expected'] = tail(N[i]['expected'], None, f'AUTOMATION: HOLD - a tester cannot click Continue at that exact moment; {R}')
N[10005779]['expected'] = tail(N[10005779]['expected'], None, f'AUTOMATION: HOLD - the data the portal reads is on no screen; {R}')
for i in (10007838, 10007839): N[i]['expected'] = tail(N[i]['expected'], None, f'AUTOMATION: HOLD - QuickBooks shows this address on no screen; {R}')
N[10005594]['expected'] = tail(N[10005594]['expected'], None, 'AUTOMATION: HOLD - needs an old address a developer must put on the test site; released when Dipesh adds it')
N[10005595]['expected'] = tail(N[10005595]['expected'], None, "AUTOMATION: HOLD - a saved address with no country cannot be made by hand; released when the QA lead approves the hand route (copy the address of a customer saved with no country)")
N[10005574]['expected'] = tail(N[10005574]['expected'], None, "AUTOMATION: HOLD - every country in the app's list has a State/Province list, so this can never show; released when the QA lead decides on retiring it")
for D, sel in ((DS, [i for i in ids if i != 10006546]), (DB, [10006546])):
    os.makedirs(D, exist_ok=True)
    for i in sel:
        L = lambda b: len(re.findall('<li>', b)); assert L(N[i]['steps']) == L(C[i]['steps']) and L(N[i]['preconditions']) == L(C[i]['preconditions'])
        cut = lambda e: re.sub(r'(<p></p>)?(<p>(Last|Partly) checked[^<]*</p>)?\s*<p>AUTOMATION: [^<]*</p>\s*$', '', e); assert cut(N[i]['expected']) == cut(C[i]['expected']), i
    [json.dump(o, open(f'{D}/{n}.json', 'w')) for o, n in (({str(i): N[i] for i in sel}, 'plan'), ({str(i): {'base_version': C[i]['version_no'], 'updated_by': C[i]['updated_by']} for i in sel}, 'plan-info'), ({str(i): C[i] for i in sel}, 'before'))]
    print(len(sel), D.split('/')[-1], 'automated or not ours:', [i for i in sel if C[i]['automation_status'] == 3 or C[i]['created_by'] != 4])
