#!/usr/bin/env python3
"""edit_5594.py — 26 Dec 2026, QA lead: "yes, change the texts, post it as Passed and delete the dm": precondition 2 and step 1 of 10005594, exactly as shown to him (words-10005594.md). --apply writes; the text before is kept in edits-1226/."""
import html, json, os, sys
GO = '--apply' in sys.argv; H = os.path.dirname(os.path.abspath(__file__)); src = open(f'{H}/edit_newline_1226.py').read(); sys.argv = [f'{H}/edit_newline_1226.py']; exec(src.split("S = ' If a")[0].replace("__file__", "'" + f'{H}/edit_newline_1226.py' + "'"))
i = '10005594'; d = case(i); P, S = html.unescape(d['preconditions']), html.unescape(d['steps'])
a = 'On the QA site sv13430, customer "Test-SV-13430 Shop A" has the saved Ship To address "Old Canada Texas": 1375 Border Road, Ottawa, K1A 0B1, stored with Country Canada and State/Province Texas. A developer put it there, because only older data can hold such an address.'
b = 'Have a customer with a saved Ship To address named "Old Canada Texas" whose Country is Canada and whose State/Province is Texas. A developer must put it there, because ShopView refuses to save such an address.'
a1 = 'Open the customer page of "Test-SV-13430 Shop A" (Customers'; b1 = "Open that customer's page (Customers"; assert P.count(a) == 1 and S.count(a1) == 1
esc = lambda t: t.replace('&', '&amp;').replace('"', '&#34;').replace("'", '&#039;'); raw = lambda t: t.replace('&', '&amp;')
P2, S2 = raw(P).replace(raw(a), raw(b)), raw(S).replace(raw(a1), raw(b1)); print(P2, S2, sep='\n')
if GO:
    case_edit_guard.require(i, 'precondition 2 and step 1')
    json.dump({x: d.get(x) for x in ('id', 'title', 'section_id', 'preconditions', 'steps', 'expected', 'version_no')}, open(f'{O}/{i}-before.json', 'w'), indent=1)
    c('PATCH', f'/cases/{i}', {'preconditions': P2, 'steps': S2}); c('POST', '/runs/70/items/update-version', {'case_ids': [int(i)]}); z = case(i)
    print('done' if html.unescape(z['preconditions']) == P.replace(a, b) and html.unescape(z['steps']) == S.replace(a1, b1) and all(z[x] == d[x] for x in ('title', 'expected')) else 'READ BACK DIFFERS')
