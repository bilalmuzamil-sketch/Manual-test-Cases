#!/usr/bin/env python3
"""edit_5790_view.py — 26 Dec 2026, QA lead: "yes, add the Work orders View permission and post the result": one permission more in the first precondition of 10005790, exactly as shown to him. --apply writes; the text before is kept in edits-1226/."""
import html, json, os, sys
GO = '--apply' in sys.argv; H = os.path.dirname(os.path.abspath(__file__)); src = open(f'{H}/edit_newline_1226.py').read(); sys.argv = [f'{H}/edit_newline_1226.py']; exec(src.split("S = ' If a")[0].replace("__file__", "'" + f'{H}/edit_newline_1226.py' + "'"))
i = '10005790'; d = case(i); t = d['preconditions']; hit = [o for o in ("'See Financial Data' and 'View and Manage", "&#39;See Financial Data&#39; and &#39;View and Manage", "&#039;See Financial Data&#039; and &#039;View and Manage") if t.count(o) == 1]; assert len(hit) == 1, hit
nv = t.replace(hit[0], hit[0].replace(" and ", ", 'Work orders → View' and ", 1)); print(html.unescape(nv)[:420])
if GO:
    case_edit_guard.require(i, 'Work orders → View')
    json.dump({x: d.get(x) for x in ('id', 'title', 'section_id', 'preconditions', 'steps', 'expected', 'version_no')}, open(f'{O}/{i}-before-view.json', 'w'), indent=1)
    c('PATCH', f'/cases/{i}', {'preconditions': nv}); c('POST', '/runs/70/items/update-version', {'case_ids': [int(i)]}); z = case(i); print('done' if html.unescape(z['preconditions']) == html.unescape(nv) and all(z[x] == d[x] for x in ('title', 'steps', 'expected')) else 'READ BACK DIFFERS')
