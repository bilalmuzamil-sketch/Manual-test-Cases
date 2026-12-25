#!/usr/bin/env python3
"""edit_tests.py — 24 Dec 2026, Ship To run 70: the wording corrections the QA lead ordered on 24 Dec ("I would suggest correcting the test now and running them", his named 11 tests = 114(c))
and the two that follow Chris Ward's answer to question 52 (requirements v40 S7-R10; Rule 153). Each change is an exact replacement that must match once; Vladimir's (1) and Automated (3) cases
are refused; the run item moves to the new version and the case is read back. Usage: python3 edit_tests.py [--apply] [ids…] (without --apply: shows what would change)"""
import json, subprocess, sys, html
import os as _o, sys as _s; _s.path.insert(0, _o.path.join(_o.popen('git rev-parse --show-toplevel').read().strip(), 'build/testing-tools')); import case_edit_guard
T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'; AP = '--apply' in sys.argv; ONLY = [a for a in sys.argv[1:] if a.isdigit()]
def c(m, u, b=None):
    r = subprocess.run(['curl', '-s', '-m', '60', '-X', m, '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + (['-H', 'Content-Type: application/json', '--data', json.dumps(b)] if b is not None else []) + [B + u], capture_output=True, text=True)
    try: return json.loads(r.stdout)
    except Exception: return {'raw': r.stdout[:300]}
q = lambda s: s.replace('"', '&#34;').replace("'", '&#039;').replace(' + ', ' &#43; ')
LC = '<p>Last checked against'
def dec(t): return (LC, f'<p>{q(t)}</p>' + LC)   # one short dated line of what was decided, above the "Last checked" line
E = {
 '10006555': {'expected': [('<li>One toast shows, reading "Tax changed to ST-T6 HST (12%)."; no second toast follows.</li>', '<li>The list closes.</li><li>If the work order stays open, one toast shows, reading "Tax changed to ST-T6 HST (12%)."; no second toast follows. If the asset page opens, no toast shows.</li>')]},
 '10005825': {'expected': [('A window titled "Confirmation" opens on top', 'A window titled "Delete Address" opens on top'), dec('Decision 24 Dec 2026 (QA lead): the title "Delete Address" is right, like the app\'s other delete windows; the attached picture says "Confirmation". Question 53 is with Chris Ward.')]},
 '10005813': {'expected': [('with a + at its right; "City *"', 'with a + at the right inside the field; "City *"'), ('with a grey x at its right, and the + is gone', 'with an x at the right inside the field, and the + is gone'), dec('Decision 24 Dec 2026 (QA lead): the + and the x sit inside the field and are blue, as in New Customer today; the attached picture shows a grey + beside the field. Question 54 is with Chris Ward.')]},
 '10005818': {'expected': [('each get a red border, a red label and a red round "!" icon at their right.', 'each get a red border and a red label.'), dec('Decision 24 Dec 2026 (QA lead): no red "!" icon shows in the fields, as in New Customer today; the attached picture shows one. Question 54 is with Chris Ward.')]},
 '10005819': {'expected': [('red border, red label and red "!" icon, with', 'red border and a red label, with'), dec('Decision 24 Dec 2026 (QA lead): no red "!" icon shows in the field, as in New Customer today; the attached picture shows one. Question 54 is with Chris Ward.')]},
 '10005820': {'expected': [('red border, red label and red "!" icon, with', 'red border and a red label, with'), dec('Decision 24 Dec 2026 (QA lead): no red "!" icon shows in the field, as in New Customer today; the attached picture shows one. Question 54 is with Chris Ward.')]},
 '10005821': {'expected': [('red border, red label and red "!" icon, with', 'red border and a red label, with'), dec('Decision 24 Dec 2026 (QA lead): no red "!" icon shows in the field, as in New Customer today; the attached picture shows one. Question 54 is with Chris Ward.')]},
 '10007809': {'title': "The browser's Back button closes Edit Customer, as in every window today", 'expected': [('The Edit Customer window stays open: going back a page never closes it.', 'The Edit Customer window closes and the page you were on before the customer page opens.'), dec('Decision 24 Dec 2026 (QA lead): Back works as in every window of the app today. Question 55 is with Chris Ward.')]},
 '10007810': {'title': "The browser's Back button closes New Work Order, as in every window today", 'expected': [('The New Work Order window stays open: going back a page never closes it.', 'The New Work Order window closes and the page you were on before the work order list opens.'), dec('Decision 24 Dec 2026 (QA lead): Back works as in every window of the app today. Question 55 is with Chris Ward.')]},
 '10006555-first': {'steps': [('<li>Click the Finance tab.</li>', '<li>If another page opened (the second click can land on the asset link behind the list), open work order ST-T6 again: type its number in the search box at the top of the page and click its row in the results.</li><li>Click the Finance tab.</li>')],
   'expected': [('<li>The field reads "ST-T6 Yard".</li><li>One toast', '<li>One toast'), ('<p><strong>Step 5:</strong></p>', '<p><strong>Step 5:</strong></p><ul><li>The "Ship To" field of work order ST-T6 reads "ST-T6 Yard".</li></ul><p><strong>Step 6:</strong></p>'), ('<p><strong>Step 6:</strong></p><ul><li>Exactly one', '<p><strong>Step 7:</strong></p><ul><li>Exactly one'), dec('Decision 24 Dec 2026 (QA lead): the second click may open the asset page, as it does with the Bill To list today. Question 56 is with Chris Ward.')]},
 '10005604': {'steps': [('in the Add Address window.</li></ol>', 'in the Add Address window.</li><li>Click "Save" in the Edit Customer window.</li></ol>')],
   'expected': [('<ul><li>The save is refused with "That tax no longer exists. Choose another tax."</li><li>The Add Address window stays open.</li></ul>', '<ul><li>The Add Address window closes; nothing is saved yet: "Every saved-address change in New Customer and Edit Customer (Add Address, an edit from a row\'s edit icon, Delete in Edit Address, a copy of another customer\'s address) is held and saved only with the window\'s Save." (S1-R6)</li></ul><p><strong>Step 14:</strong></p><ul><li>The save is refused with "That tax no longer exists. Choose another tax."</li><li>The Edit Customer window stays open.</li></ul>')]},
 '10005895': {'title': 'Invoices printed together each print their own Ship To', 'expected': [('The first invoice (ST-S11-26-1) prints no Ship To box.', 'The first invoice (ST-S11-26-1) prints no Ship To.'), ('prints a "Ship To" box with "ST-S11-26 Yard" and "1126 Water Street", a white box with rounded corners and a thin gray border, like its Bill To box.', 'prints "Ship To" with "ST-S11-26 Yard" and "1126 Water Street" in its address row, in the older invoice layout: "Legacy design and batch invoice: Ship To is added to the row" (S11-R6).')]},
 '10007907': {'title': "Completing a work order with another customer's VIN merges the two assets", 'steps': [('Click the row of "ST-V38-6 Unit A".', 'Click the row of "ST-V38-6 Unit B".'), ('<li>Click "Are You Sure?".</li>', '<li>Click "Are You Sure?". If the app then asks for the mileage, type any number and click "Finish Work Order".</li>')],
   'expected': [('Both "ST-V38-6 Unit A" and "ST-V38-6 Unit B" are listed: the two assets were not merged.', '"ST-V38-6 Unit B" is listed and "ST-V38-6 Unit A" is not: "When the VIN belongs to another customer\'s asset and the user picks "Add To Customer" while completing a work order, the two assets merge, the same as in Edit Asset." (S7-R10, version 40)'), ('The asset details show "Ship To: ST-V38-6 Yard".', 'The asset details show "Ship To: ST-V38-6 Yard": "The kept asset keeps its Ship To; it takes the merged asset\'s only when it has none." (S7-R10)'), ('AUTOMATION: HOLD - the app merges the two assets here, the requirements say it does not; released when Chris answers question 52 on the Ship To Questions page', 'AUTOMATION: READY')]},
 '10005674': {'expected': [('"Merge" button either: two assets become one only when the VIN is changed here to one another asset already has.', '"Merge" button either.')]},
}
for i, ch in E.items():
    if not i.isdigit(): continue   # '-first' = applied 02:36 UTC, kept as the record
    if ONLY and i not in ONLY: continue
    d = c('GET', f'/cases/{i}'); d = d.get('data', d); assert d['created_by'] != 1 and d['automation_status'] != 3, (i, 'held')
    body = {'title': ch['title']} if ch.get('title') else {}; bad = []
    for f in ('steps', 'expected'):
        if f not in ch: continue
        t = d[f]
        for a, b in ch[f]:
            a2, b2 = (a, b) if a == LC else (q(a), q(b)); n = t.count(a2)
            if n != 1: bad.append((f, n, a[:70])); continue
            t = t.replace(a2, b2)
        body[f] = t
    if bad: print(i, 'NOT CHANGED — text not found once:', bad); continue
    if not AP: print(i, 'ok', list(body)); continue
    json.dump({k: d.get(k) for k in ('id', 'title', 'steps', 'expected', 'version_no')}, open(f'/home/user/Manual-test-Cases/build/ship-to/run70/edits-1224/{i}-before.json', 'w'), indent=1)
    case_edit_guard.require(i, 'case text'); p = c('PATCH', f'/cases/{i}', body); u = c('POST', '/runs/70/items/update-version', {'case_ids': [int(i)]}); z = c('GET', f'/cases/{i}'); z = z.get('data', z)
    print(i, 'v', d['version_no'], '→', z.get('version_no'), 'read back', all(html.unescape(z.get(k) or '') == html.unescape(v) for k, v in body.items()), '| run', str(u)[:100])
