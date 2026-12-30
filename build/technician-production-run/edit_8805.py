#!/usr/bin/env python3
"""edit_8805.py — 30 Dec 2026, QA lead "Yes, and then run the tests again": takes step 2 (Press Escape / The menu closes) out of test 10008805, steps 3-6 become 2-5 with the same words. Usage: python3 edit_8805.py [--apply]"""
import html, json, os, re, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, f'{H}/../testing-tools'); import case_edit_guard
T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'; i = '10008805'
def c(m, u, b=None):
    r = subprocess.run(['curl', '-s', '-m', '60', '-X', m, '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + (['-H', 'Content-Type: application/json', '--data', json.dumps(b)] if b is not None else []) + [B + u], capture_output=True, text=True).stdout; j = json.loads(r) if r.strip() else {}; return j.get('data', j) if isinstance(j, dict) else j
d = c('GET', f'/cases/{i}'); S, X = '<li>Press Escape.</li>', '<p><strong>Step 2:</strong></p><ul><li>The menu closes.</li></ul>'
if d['steps'].count(S) != 1 or d['expected'].count(X) != 1: sys.exit('text differs, nothing changed')
st = d['steps'].replace(S, ''); ex = d['expected'].replace(X, ''); ex = re.sub(r'Step ([3-6]):', lambda m: f'Step {int(m[1]) - 1}:', ex); print(st, ex, sep='\n')
if '--apply' in sys.argv:
    case_edit_guard.require(i, 'step 2 out'); assert d['created_by'] != 2 and d['automation_status'] != 3
    json.dump(d, open(f'{H}/edits-1230/{i}-before.json', 'w'), indent=1); c('PATCH', f'/cases/{i}', {'steps': st, 'expected': ex}); print(str(c('POST', '/runs/90/items/update-version', {'case_ids': [int(i)]}))[:200]); z = c('GET', f'/cases/{i}')
    print('read back', all(html.unescape(z[k]) == html.unescape(v) for k, v in {**{k: d[k] for k in ('title', 'preconditions', 'refs')}, 'steps': st, 'expected': ex}.items()), z['version_no'])
