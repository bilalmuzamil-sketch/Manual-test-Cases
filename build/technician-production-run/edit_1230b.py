#!/usr/bin/env python3
"""edit_1230b.py — 30 Dec 2026, his yes after the run: steps 5 and 7 of 10008396 (Block requests > Block request URL; close the F12 panel). Changes only these two steps, brings run 90 to the new wording, reads everything back. Usage: edit_1230b.py [--dry]"""
import html, json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../testing-tools'); import case_edit_guard as g, tms_prefix_sweep as t
I = 10008396; K = ('title', 'preconditions', 'steps', 'expected', 'refs', 'automation_status', 'priority'); g.require(I, 'steps 5 and 7, approved 30 Dec')
case = lambda: (lambda d: d.get('data', d))(t.c(f'/cases/{I}')); d = case(); n = html.unescape(d['steps'])
for a, b in (('<li>Right-click the line that shows and choose "Block request URL".</li>', '<li>Right-click the line that shows, point at "Block requests" and choose "Block request URL".</li>'), ('<li>Unblock it and reload the page.</li>', '<li>Close the F12 panel. This ends the blocking.</li>')): assert n.count(a) == 1, n; n = n.replace(a, b)
if '--dry' in sys.argv: print(n); sys.exit()
item = lambda: [x for x in t.items(90) if x['case_id'] == I][0]; i0 = item(); res = lambda: [r['id'] for r in t.c(f"/run-items/{i0['id']}/results")['data']]; r0 = res()
json.dump({'id': I, 'version_no': d['version_no'], **{k: d.get(k) for k in K}}, open(f'{H}/edits-1230/{I}-before-b.json', 'w'), indent=1)
t.c(f'/cases/{I}', 'PATCH', {'steps': n}); t.c('/runs/90/items/update-version', 'POST', {'case_ids': [I]}); m = case(); j = item()
print('words as approved:', html.unescape(m['steps']) == n, '| nothing else changed:', all(m.get(k) == d.get(k) for k in K if k != 'steps'), '| version', d['version_no'], '->', m['version_no'], '| run newest:', j.get('is_latest_version'), '| status', i0['current_status'], '->', j['current_status'], '| results kept:', r0 == res())
