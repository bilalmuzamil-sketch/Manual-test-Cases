#!/usr/bin/env python3
"""edit_nine_1226.py — 26 Dec 2026: approved by the QA lead 26 Dec ("yes, change the wording of all nine tests, but …"): wording of the last nine Ship To tests found by running them literally on Staging. Without --apply it only shows whether each old text is found once. --only <ids> limits it."""
import html, json, os, re, sys
GO = '--apply' in sys.argv; ONLY = sys.argv[sys.argv.index('--only') + 1].split(',') if '--only' in sys.argv else None; H = os.path.dirname(os.path.abspath(__file__)); src = open(f'{H}/edit_newline_1226.py').read(); sys.argv = [f'{H}/edit_newline_1226.py']; exec(src.split("S = ' If a")[0].replace("__file__", "'" + f'{H}/edit_newline_1226.py' + "'"))
A = GO   # the borrowed helper file sets its own A
NL = ' If a "New Line" window opens by itself, close it with its X, each time it opens.'; FIN = 'then click the Finance tab).'
# his answer 26 Dec: yes, worded the way the writing and the build session word their tests (one action per step, one plain result per step, the library's own sentences), and no hard-coded values
E = [('10005812', 'steps', 'Type "422 Macaw Avenue" in Address 1.', 'Type a street address in Address 1 (for example "437 Wharf Street").'), ('10005812', 'steps', 'Type "V6B 1A1" in ZIP/Postal Code.', 'Type a Vancouver postal code that no saved address uses yet in ZIP/Postal Code (for example "V6B 4K9").'), ('10005812', 'expected', 'ZIP/Postal Code reads "V6B 1A1".', 'ZIP/Postal Code reads the code you typed.'),
     ('10005867', 'preconditions+', 'at 100% zoom.', 'Make sure the switch "Legacy invoice layout" is on in Settings → Invoice tab (it applies to the whole organization).'),
     ('10005860', 'steps', '"ST-D-60-1"\'s Finance tab (type its number in the search box at the top of the page and click its row in the results, ' + FIN, NL), ('10005898', 'steps', '"ST-D-80-1"\'s Finance tab (type its number in the search box at the top of the page and click its row in the results, ' + FIN, NL),
     ('10007842', 'steps', 'choose the Payment Method "Charge Account". Do not', 'leave Payment Method empty. Do not'), ('10007842', 'expected', '"Charge Account" is selected.', 'Payment Method is empty and the "Charge Account" button can be clicked.'),
     ('10007842', 'expected', 'The credit is created; note its number.', 'A green "Credit issued" message shows.'), ('10007842', 'steps', 'open the credit memo with that number.', 'open the credit memo whose number ends with this part sale\'s number in brackets.'),
     ('10007841', 'expected', 'The credit is created; note its number.', 'A green "Credit issued" message shows.'), ('10007841', 'steps', 'open the credit memo with that number.', 'open the credit memo whose number ends with this work order\'s number in brackets.'),
     *[x for i in ('10007843', '10007846') for x in ((i, 'expected', 'The credit is created and refunded; note its number.', 'A green "Refund issued" message shows.'), (i, 'steps', 'Open the credit memo with that number.', 'Open the credit memo whose number ends with this work order\'s number in brackets.'))],
     ('10005790', 'preconditions', "'Invoicing & payments → Create & Edit' and 'See Financial Data'.", "'Invoicing & payments → Create & Edit', 'See Financial Data' and 'View and Manage AP/AR Data' (it shows the customer's Invoices tab)."),
     ('10005790', 'steps+', 'Open the PDF of invoice INV-S2-48475.', 'Click the print icon ("Print") on the Finance tab; the PDF opens in a new tab.'), ('10005790', 'steps', 'Open the PDF of invoice INV-S2-48475.', 'Click the invoice\'s number in the list.'),
     ('10005790', 'expected!', '<p><strong>Step 3:</strong></p>', '<p><strong>Step 3:</strong></p><ul><li>The work order&#39;s Finance tab opens.</li></ul><p><strong>Step 4:</strong></p>')]
for i in dict.fromkeys(e[0] for e in E):
    if ONLY and i not in ONLY: continue
    d = case(i); nv = {}; ok = True
    for _, f, old, new in [e for e in E if e[0] == i]:
        g = f.rstrip('+!'); t = nv.get(g, d[g]); hit = next((o for o in (old, html.escape(old, quote=True), html.escape(old, quote=False), html.escape(old).replace('&quot;', '&#34;').replace('&#x27;', '&#39;'), old.replace(' & ', ' &amp; ').replace('"', '&#34;').replace("'", '&#039;')) if t.count(o) == 1), None); print(i, g, 'found' if hit else 'NOT FOUND', '|', old[:70])
        if not hit: ok = False; continue
        n2 = new if f.endswith('!') else html.escape(new, quote=False)
        if f.endswith('+'): k = t.index(hit); e = t.index('</li>', k) + 5; s = t.rindex('<li', 0, k); nv[g] = t[:e] + re.match(r'<li[^>]*>(?:<p[^>]*>)?', t[s:]).group(0) + n2 + ('</p>' if '<p' in t[s:k] else '') + '</li>' + t[e:]
        elif new == NL: nv[g] = t.replace(hit, hit + n2)
        else: nv[g] = t.replace(hit, n2)
    if ok and A and d['created_by'] != 2 and d['automation_status'] != 3:
        case_edit_guard.require(i, 'the wording shown to him')   # Rule 176
        json.dump({x: d.get(x) for x in ('id', 'title', 'section_id', 'preconditions', 'steps', 'expected', 'version_no')}, open(f'{O}/{i}-before-nine.json', 'w'), indent=1)
        c('PATCH', f'/cases/{i}', nv); c('POST', '/runs/70/items/update-version', {'case_ids': [int(i)]}); z = case(i); print('done' if all(html.unescape(z[x]) == html.unescape(nv.get(x, d[x])) for x in ('title', 'preconditions', 'steps', 'expected')) else 'READ BACK DIFFERS')
