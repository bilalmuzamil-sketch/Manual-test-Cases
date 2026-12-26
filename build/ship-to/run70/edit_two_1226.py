#!/usr/bin/env python3
"""edit_two_1226.py — 26 Dec 2026, QA lead "yes, accept the wording changes": one line each in tests 10006551 (step 6) and 10008139 (expected of step 9), exactly as shown to him; before-texts in edits-1226/. --apply writes."""
import html, json, os, re, sys
A = '--apply' in sys.argv; H = os.path.dirname(os.path.abspath(__file__)); src = open(f'{H}/edit_newline_1226.py').read(); sys.argv = [f'{H}/edit_newline_1226.py']; exec(src.split("S = ' If a")[0].replace("__file__", "'" + f'{H}/edit_newline_1226.py' + "'"))
E = [('10006551', 'steps', 'pick &#34;Cash&#34; in Payment Method and click &#34;Make Payment&#34; (closing that window with its X removes the invoice).', 'close it with its X: this invoice is $0.00 and already Paid, so there is nothing to pay and the invoice stays.'),
     ('10008139', 'expected', 'A red error message shows, saying the address was not found or is already gone; the click is never answered with nothing.', 'A red error message shows (&#34;Error creating/updating customer&#34;); the click is never answered with nothing.')]
for i, f, old, new in E:
    d = case(i); n = d[f].count(old); print(i, d['title'][:70], 'author', d['created_by'], 'automation', d['automation_status'], 'found', n)
    if n != 1: print(re.findall(r'.{0,80}New Customer Payment.{0,260}|.{0,20}red error.{0,160}', d[f])); continue
    if A and d['created_by'] != 2 and d['automation_status'] != 3:
        case_edit_guard.require(i, 'the wording shown to him')   # Rule 176
        json.dump({x: d.get(x) for x in ('id', 'title', 'section_id', 'preconditions', 'steps', 'expected', 'version_no')}, open(f'{O}/{i}-before.json', 'w'), indent=1); nv = d[f].replace(old, new)
        c('PATCH', f'/cases/{i}', {f: nv}); c('POST', '/runs/70/items/update-version', {'case_ids': [int(i)]}); z = case(i); print('done' if html.unescape(z[f]) == html.unescape(nv) and all(z[x] == d[x] for x in ('title', 'preconditions', 'steps', 'expected') if x != f) else 'READ BACK DIFFERS')
