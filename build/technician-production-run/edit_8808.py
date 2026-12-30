#!/usr/bin/env python3
"""edit_8808.py — 30 Dec 2026, QA lead "yes to all three": adds one sentence (3.5 is the same as 3.50) to step 10 expected of test 10008808. Usage: python3 edit_8808.py [--apply]"""
import html, json, os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, f'{H}/../testing-tools'); import case_edit_guard
T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'; i = '10008808'
def c(m, u, b=None):
    r = subprocess.run(['curl', '-s', '-m', '60', '-X', m, '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + (['-H', 'Content-Type: application/json', '--data', json.dumps(b)] if b is not None else []) + [B + u], capture_output=True, text=True).stdout; return json.loads(r) if r.strip() else {}
OLD = 'their order and the Totals row are the same.'; NEW = OLD + ' Without the card the page may leave out a closing zero: 3.5 is the same as 3.50.'
d = c('GET', f'/cases/{i}'); assert d['expected'].count(OLD) == 1 and 'closing zero' not in d['expected']; ex = d['expected'].replace(OLD, NEW); print(html.unescape(ex)[-420:])
if '--apply' in sys.argv:
    case_edit_guard.require(i, 'step 10 sentence'); assert d['created_by'] != 2 and d['automation_status'] != 3
    json.dump(d, open(f'{H}/edits-1230/{i}-before.json', 'w'), indent=1); c('PATCH', f'/cases/{i}', {'expected': ex}); print(c('POST', '/runs/90/items/update-version', {'case_ids': [int(i)]})); z = c('GET', f'/cases/{i}'); print('read back', html.unescape(z['expected']) == html.unescape(ex) and all(z[k] == d[k] for k in ('title', 'preconditions', 'steps', 'refs')))
