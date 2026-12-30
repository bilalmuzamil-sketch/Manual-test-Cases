#!/usr/bin/env python3
"""edit_5635_title.py — 30 Dec 2026, QA lead "keep it in a separate folder and the test case header should say that not to be run by the manual tester": only the title of 10005635; it is already in the folder "Not runnable by a manual tester" (section 10000189). Usage: python3 edit_5635_title.py [--apply]"""
import json, os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, f'{H}/../../testing-tools'); import case_edit_guard
T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'; i = '10005635'; NEW = 'Not for manual run: If the Ship To save fails the field keeps its previous value'
def c(m, u, b=None):
    r = subprocess.run(['curl', '-s', '-m', '60', '-X', m, '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + (['-H', 'Content-Type: application/json', '--data', json.dumps(b)] if b is not None else []) + [B + u], capture_output=True, text=True).stdout; return json.loads(r) if r.strip() else {}
d = c('GET', f'/cases/{i}'); print(d['title'], '->', NEW, len(NEW), 'folder', c('GET', f"/sections/{d['section_id']}")['name'])
if '--apply' in sys.argv:
    case_edit_guard.require(i, 'title'); os.makedirs(f'{H}/edits-1230', exist_ok=True); json.dump(d, open(f'{H}/edits-1230/{i}-before.json', 'w'), indent=1)
    c('PATCH', f'/cases/{i}', {'title': NEW}); print(c('POST', '/runs/70/items/update-version', {'case_ids': [int(i)]})); z = c('GET', f'/cases/{i}'); print('read back', z['title'] == NEW and all(z[k] == d[k] for k in ('preconditions', 'steps', 'expected', 'section_id', 'refs')))
