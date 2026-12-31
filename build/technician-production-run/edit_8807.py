#!/usr/bin/env python3
"""edit_8807.py — 31 Dec 2026, QA lead "yes, make both wording changes": adds one sentence (6 is the same as 6.00) to step 6 expected of test 10008807. Usage: python3 edit_8807.py [--apply]"""
import html, json, os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, f'{H}/../testing-tools'); import case_edit_guard
T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'; i = '10008807'
def c(m, u, b=None):
    r = subprocess.run(['curl', '-s', '-m', '60', '-X', m, '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + (['-H', 'Content-Type: application/json', '--data', json.dumps(b)] if b is not None else []) + [B + u], capture_output=True, text=True).stdout; return json.loads(r) if r.strip() else {}
OLD = 'Total Hours has grown to the hours of all your records (6.00 in the example).'; NEW = OLD + ' Without the card the page may leave out closing zeros: 6 is the same as 6.00.'
d = c('GET', f'/cases/{i}'); assert d['expected'].count(OLD) == 1 and 'closing zeros' not in d['expected']; ex = d['expected'].replace(OLD, NEW); print(html.unescape(ex)[-420:])
if '--apply' in sys.argv:
    case_edit_guard.require(i, 'step 6 sentence'); assert d['created_by'] != 2 and d['automation_status'] != 3
    json.dump(d, open(f'{H}/edits-1231/{i}-before.json', 'w'), indent=1); c('PATCH', f'/cases/{i}', {'expected': ex}); print(c('POST', '/runs/90/items/update-version', {'case_ids': [int(i)]})); z = c('GET', f'/cases/{i}'); print('read back', html.unescape(z['expected']) == html.unescape(ex) and all(z[k] == d[k] for k in ('title', 'preconditions', 'steps', 'refs')))
