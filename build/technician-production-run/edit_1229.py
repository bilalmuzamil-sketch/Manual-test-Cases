#!/usr/bin/env python3
"""edit_1229.py — 29 Dec 2026, his yes ("Yes add the sentence"): 10006198 tells the tester to log out before opening the invitation email, same words as 10006205 and 10008407. Changes that one line only, brings run 90 to the new wording for this test, reads everything back."""
import html, json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../testing-tools'); import case_edit_guard as g, tms_prefix_sweep as t
I = 10006198; g.require(I, 'set-up line about the invitation email'); case = lambda: (lambda d: d.get('data', d))(t.c(f'/cases/{I}'))
d = case(); a = '<li>Open the email that says you have been invited'; b = '<li>Log out of ShopView first (click your initials at the top right, then Logout); while you are signed in as Admin the invitation only opens the Work Orders page. Then open the email that says you have been invited'
K = ('title', 'steps', 'expected', 'refs', 'automation_status', 'priority'); os.makedirs(H + '/edits-1229', exist_ok=True)
assert d['preconditions'].count(a) == 1; item = [x for x in t.items(90) if x['case_id'] == I][0]; res = lambda: [r['id'] for r in t.c(f"/run-items/{item['id']}/results")['data']]; r0 = res()
json.dump({k: d.get(k) for k in ('id', 'title', 'preconditions', 'steps', 'expected', 'version_no')}, open(f'{H}/edits-1229/{I}-before.json', 'w'), indent=1)
new = d['preconditions'].replace(a, b); t.c(f'/cases/{I}', 'PATCH', {'preconditions': new}); t.c('/runs/90/items/update-version', 'POST', {'case_ids': [I]}); n = case(); j = [x for x in t.items(90) if x['case_id'] == I][0]
print('words as approved:', html.unescape(n['preconditions']) == html.unescape(new), '| nothing else changed:', all(n.get(k) == d.get(k) for k in K), '| version', d.get('version_no'), '->', n.get('version_no'), '| run shows the newest:', j.get('is_latest_version'), '| status', item['current_status'], '->', j['current_status'], '| results kept:', r0 == res())
