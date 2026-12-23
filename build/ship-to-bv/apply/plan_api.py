# Outside-connection (Public API) tests: same plan.json/plan-info.json format as plan.py, applied by apply.py. Request names, address and required fields were read on the QA site's API Documentation page
# and answered for our own records on 23 Dec 2026 (probe w80-w83). Marker follows the Bill To tests of the same kind (needs a REST client): HOLD - not manually testable; the documentation-only test is READY.
import json, sys, re, html
B = json.load(open(sys.argv[1])); D = sys.argv[2]; ST = 'against build v26.50.3-2d2209a (QA site sv13430) on 12/23/2026'
e = lambda s: html.escape(s, quote=True)
HOLD = 'AUTOMATION: HOLD - not manually testable (developer/automated check only)'
DOC = 'click your location name and initials at the top right, then Settings, then Open API in the left menu, then the "API Documentation" button'
R = {'Send the Public API request for a single work order': 'Send the Public API request "Get work order"', 'Send the Public API request for a single invoice': 'Send the Public API request "Get invoice with totals"',
 'Send the Public API request that updates an asset': 'Send the Public API request "Update asset"', 'Send the Public API request that creates a work order': 'Send the Public API request "Create work order"',
 'Send the Public API request that updates a work order, changing the customer of work order ST-V35-8 to "ST-V35-8 Second Shop"': 'Send the Public API request "Update work order", changing the customer of work order ST-V35-8 to "ST-V35-8 Second Shop" and its contact to one of that customer\'s contacts (the documentation requires both)',
 'Open the Public API documentation for work orders, invoices, customers and assets.': f'Open the API Documentation page ({DOC}) and look at Work Orders, Invoices, Customers and Assets under ENDPOINTS.',
 'You have a Public API key for the organization, the Public API documentation, and a REST client (for example Postman) to send requests.': f'You have a Public API key for the organization (made with "Create API Key" in Settings → Open API), the Public API documentation ("API Documentation" on the same page; it shows the address to send requests to), and a REST client (for example Postman) to send requests.',
 'In the app, open the customer page of "ST-API-6 Shop".': 'In the app, open the customer page of "ST-API-6 Shop" (Customers in the top menu, then click the name; type it in Search if it is not listed).',
 'Click "Edit Customer".': 'Click the edit icon at the top right of the customer card (the "Edit Customer" window opens).', 'Confirm the delete.': 'Click "Delete" in the Confirmation window.',
 'Expand the Customer card.': 'Look at the Customer card at the left of the page (on a computer it is already open).', 'Open the Finance tab.': 'Click the Finance tab.',
 'Add a line with one part sold at $100.00 and no labor.': 'Add a line with one part sold at $100.00 and no labor: click "New Line", type a Title, click "Save & Add Part", fill in the part with Sell Price 100.00 and click "Save & Close".'}
WO = lambda m: f'In the app, open work order {m[1]} (type its number in the search box at the top of the page and click its row in the results).'
AS = lambda m: f'In the app, open asset {m[1]} (Customers in the top menu, open its owner\'s customer page, click the Assets tab, then click the asset\'s row).'
def fix(h, k):
    ch = []
    def li(mo):
        t = html.unescape(mo.group(1)); n = t
        if k == '10005781' and t.startswith('You have a Public API key'): n = "Sign in as a user whose role has 'Settings → Integrations' (to reach Settings → Open API)."
        else:
            for a, b in sorted(R.items(), key=lambda z: -len(z[0])):
                if a in n: n = n.replace(a, b); break
            n = re.sub(r'^In the app, open work order (\S+?)\.$', WO, n); n = re.sub(r'^In the app, open asset ("[^"]+")\.$', AS, n)
        if n == t: return mo.group(0)
        ch.append((t, n)); return '<li>' + e(n) + '</li>'
    return re.sub(r'<li>([^<]*)</li>', li, h), ch
P, I = {}, {}
for k in ('10005780', '10005781', '10005782', '10005783', '10005784', '10007814', '10007824'):
    c = B[k]; p, a = fix(c['preconditions'], k); s, b = fix(c['steps'], k)
    x = re.sub(r'<p>AUTOMATION:[^<]*</p>\s*$', '', c['expected']); assert x != c['expected'], k
    if k == '10005783': x += '<p>Partly checked ' + ST + '; not possible on that build: creating a work order without an asset through the Public API (the request is refused with &#34;vehicle_id is required&#34;).</p><p>AUTOMATION: Not available on Build to test Yet - Last checked 12/23/2026</p>'; s, b = c['steps'], []
    else: x += '<p>Last checked ' + ST + '.</p><p>' + ('AUTOMATION: READY' if k == '10005781' else HOLD) + '</p>'
    f = {'expected': x}
    if a and k != '10005783': f['preconditions'] = p
    if b: f['steps'] = s
    P[k] = f; I[k] = {'base_version': c['version_no'], 'updated_by': c['updated_by'], 'pre': a, 'steps': b}
    print(k, len(a), len(b)); [print('   ', y[1][:260]) for y in a + b]
json.dump(P, open(D + '/plan.json', 'w')); json.dump(I, open(D + '/plan-info.json', 'w'))
