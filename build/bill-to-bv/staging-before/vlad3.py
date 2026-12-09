# Vladimir Tomovic's three Bill To release-day tests moved to staging with their before values (9 Dec 2026).
# QA lead's explicit decision for THESE THREE ONLY (asked under Rule 63): "Change these 3 only" — Rule 38 stands for every other Vladimir test.
# Guard: live version_no must equal the one read here; read back after write; run 62 moved to the new versions.
import json, sys, os, re, html, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tms')); from tms_client import TMS
t = TMS(); ALLOW = {10005191, 10005193, 10005194}
def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&#34;').replace("'", '&#039;')
def ul(items): return '<ul>' + ''.join('<li>' + esc(x) + '</li>' for x in items) + '</ul>'
FOLDER = "the QA team's Bill To before-values folder (build/bill-to-bv/staging-before in the test-case repository)"
WHEN = 'on staging on 12/9/2026, before the Bill To release reached staging (staging build v26.48.3-a6f7622)'
SIGN = 'Sign in to staging (app.staging.shopview.com) as the shared Admin user, the user the before values were taken with (its role includes %s), at the location "Staging Heavy Duty - 9919". Run this on staging after the Bill To release has reached staging.'
SAME = "Use the same user and the same location, and make sure the app's time-zone setting and your computer's time zone are both the same as when the before-release copy above was made (America/Edmonton, Mountain time) (and the same as-of date, where one applies)."
SIDE = 'In this same sitting, keep the before-release copy open side by side with the screen, and take a screenshot of both sides for each result.'
STD = 'AUTOMATION: HOLD - needs the before values taken on staging before Bill To reaches staging; run on staging after it arrives'
CUST = 'Customers in the top menu, then click the name; type it in Search if it is not listed'
PRE = {
 10005191: [SIGN % "'Customers → View' and it can view assets and their work orders",
   'Asset "BT-REL-5 Unit" is the staging asset with VIN/Serial # TESTSV12289REL5B (unit "TEST-SV-12289 BT-REL-5 UNIT B"). Before the release it belonged to customer "BT-REL-5 Old Owner", the staging customer "Test-SV-12289 BT-REL-5 Old Owner", which has work order S2-43594 on it; it was then added to customer "BT-REL-5 New Owner", the staging customer "Test-SV-12289 BT-REL-5 New Owner", which has work order S2-43596 on it. Both are service work orders at "Staging Heavy Duty - 9919".',
   'Before the release, a screenshot of the asset\'s Work Orders tab (opened from "Test-SV-12289 BT-REL-5 New Owner") was saved %s: the file "BT-REL-5-asset-work-orders-before.png" in %s. It lists only the new owner\'s work order S2-43596, with the Status filter left as it opens.' % (WHEN, FOLDER),
   SAME, SIDE],
 10005193: [SIGN % "'Work orders → Create & Edit', 'Invoicing & payments → View' and 'See Financial Data', and it can create invoices and export invoices",
   'The before file is an invoice export taken %s with Reports → Export Reports → Report Name "Customer Invoice" → Date range "Custom", Start 03/03/2022, End 03/03/2022 → Export: the file "BT-S19-2-before-03-03-2022.csv" in %s (below: the before file). Compare only its heading row with the new file\'s.' % (WHEN, FOLDER),
   'Customer "BT-REL-7 Solo" is the staging customer "Test-SV-12289 BT-REL-7 Solo", which no other test uses and bills itself. Work order BT-REL-7 is its work order S2-43591, in Complete with one line, total $73.50, not invoiced.',
   'For step 3, use Reports → Export Reports → Report Name "Customer Invoice" → Date range "Custom" with today as Start and End → Export.',
   SAME, SIDE],
 10005194: [SIGN % "'Customers → View', 'Customers → Create & Edit', 'Work orders → Create & Edit', 'Invoicing & payments → View' and 'See Financial Data'",
   'Make sure the organization\'s document design setting is modern: the legacy Bill To block prints no phone. (On 12/9/2026 it was modern on staging.)',
   'Customer "BT-REL-8 Solo" is the staging customer "Test-SV-12289 BT-REL-8 Solo", phone (403) 555-0101, billing itself.',
   'Work order BT-REL-8a is its work order S2-43588, invoiced %s: invoice INV-S2-43588, total $84.00. Its PDF from then is the file "BT-REL-8a-invoice-before.pdf" in %s.' % (WHEN, FOLDER),
   'After the Bill To release reaches staging, and before step 1: make work order BT-REL-8b for "Test-SV-12289 BT-REL-8 Solo" (Customers in the top menu, open the customer, "New Work Order"; add one line) and invoice it (its Finance tab, "Create Invoice") while the phone is still (403) 555-0101.'],
}
STEPS = {
 10005191: [('Open the Work Orders tab of asset "BT-REL-5 Unit" from the customer page of "BT-REL-5 New Owner".', 'Open the customer page of "Test-SV-12289 BT-REL-5 New Owner" (%s), click the Assets tab, click the asset with VIN/Serial # TESTSV12289REL5B, then its Work Orders tab.' % CUST),
            ('Click the "Customer" chip.', 'Click the "Customer:" filter above the list (it reads "Customer: All customers" until a name is ticked).')],
 10005194: [('Open the customer page of "BT-REL-8 Solo".', 'Open the customer page of "Test-SV-12289 BT-REL-8 Solo" (%s).' % CUST),
            ('Click "Edit Customer".', 'Click the edit icon at the top right of the customer card (the "Edit Customer" window opens).'),
            ('Change the phone number to 555-0199.', 'Change the phone number to (403) 555-0199.'),
            ('Change the phone number back to 555-0101.', 'Change the phone number back to (403) 555-0101.'),
            ("Open work order BT-REL-8a's Finance tab.", "Open work order S2-43588's Finance tab (type S2-43588 in the search box at the top of the page and click its row in the results, then the Finance tab)."),
            ("Open work order BT-REL-8b's Finance tab.", "Open work order BT-REL-8b's Finance tab (type its number in the search box at the top of the page and click its row in the results, then the Finance tab)."),
            ("Open the invoice's printed document (PDF).", 'Click the print icon ("Print") on the Finance tab; the invoice\'s PDF opens in a new tab.')],
 10005193: [("Open work order BT-REL-7's Finance tab.", "Open work order S2-43591's Finance tab (type S2-43591 in the search box at the top of the page and click its row in the results, then the Finance tab)."),
            ('Open the new file and the before file side by side.', "Open the new file from your browser's downloads list and the before file side by side.")],
}
log = open('write-log-vlad3.jsonl', 'a'); done = []
norm = lambda h: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h or ''))).strip()
for k in sorted(ALLOW):
    c = t.case(k); assert c['created_by'] == 2, k
    p0 = c['preconditions']; i = p0.find('</ul>'); tail = p0[i + 5:] if i >= 0 else ''
    f = {'preconditions': ul(PRE[k]) + tail}
    s = c['steps']
    for a, b in STEPS.get(k, []):
        n = s.count('<li>' + esc(a) + '</li>'); assert n >= 1, (k, a); s = s.replace('<li>' + esc(a) + '</li>', '<li>' + esc(b) + '</li>')
    if s != c['steps']: f['steps'] = s
    e = c['expected']; m = re.search(r'<p>(AUTOMATION:[^<]*)</p>\s*$', e); assert m, k
    f['expected'] = e[:m.start()] + '<p>' + esc(STD) + '</p>' + e[m.end():]
    if os.environ.get('DRY'): print(k, json.dumps({x: norm(y)[:700] for x, y in f.items()}, ensure_ascii=False)); continue
    v0 = c['version_no']; c2 = t.case(k); assert c2['version_no'] == v0
    code, d = t.update_case(k, f); g = t.case(k); ok = all(norm(g[x]) == norm(f[x]) for x in f)
    rec = dict(case=k, op='update', http=code, version=g['version_no'], readback='OK' if ok else 'DIFF', at=time.strftime('%H:%M:%S', time.gmtime()), why='QA lead 9 Dec 2026: Change these 3 only'); log.write(json.dumps(rec) + '\n'); print(rec); done.append(k)
if done: print('run62', t.call('POST', '/runs/62/items/update-version', {'case_ids': done}))
