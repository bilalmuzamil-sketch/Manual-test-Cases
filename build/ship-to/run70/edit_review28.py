#!/usr/bin/env python3
"""edit_review28.py — 24 Dec 2026, QA lead "yes, make all the corrections and mark C10006555 Failed": the build verification session's 28-test check. Wording (12 tests) + folder moves (16 tests); before-texts in edits-review28/, read back, run 70 version updated.
Usage: python3 edit_review28.py [--apply] [--moves]"""
import html, json, os, re, subprocess, sys
import os as _o, sys as _s; _s.path.insert(0, _o.path.join(_o.popen('git rev-parse --show-toplevel').read().strip(), 'build/testing-tools')); import case_edit_guard
H = os.path.dirname(os.path.abspath(__file__)); T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'; O = f'{H}/edits-review28'; os.makedirs(O, exist_ok=True)
def c(m, u, b=None):
    r = subprocess.run(['curl', '-s', '-m', '60', '-X', m, '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + (['-H', 'Content-Type: application/json', '--data', json.dumps(b)] if b is not None else []) + [B + u], capture_output=True, text=True).stdout
    return json.loads(r) if r.strip() else {}
def case(i): d = c('GET', f'/cases/{i}'); return d.get('data', d)
q = lambda s: s.replace('&', '&amp;').replace('"', '&#34;').replace("'", '&#039;')
def rep(i, t, a, b): a, b = q(a), q(b); assert t.count(a) == 1, (i, a, t.count(a)); return t.replace(a, b)
CH = 'Chris Ward, 24 Dec 2026 (requirements version 41): '; N = {'53': (CH + '"“Delete Address” stays as the title".', ['10005825']), '54': (CH + '"the design pictures get updated to match the app".', ['10005813', '10005818', '10005819', '10005820', '10005821']), '55': (CH + '"browser Back and the offline field behavior stay as they are."', ['10007809', '10007810'])}
W = {i: (lambda t, i=i, n=n, a=a: rep(i, t, f'Question {n} is with Chris Ward.', a)) for n, (a, l) in N.items() for i in l}
W['10006555'] = lambda t: rep('10006555', rep('10006555', t, 'If the asset page opens, that toast does not show. A red message "Not found. Please try to resolve this." may show there for a few seconds although the address is saved: the Bill To list does the same, so it does not fail this test (QA lead, 24 Dec 2026).', 'If the asset page opens, that toast does not show, and no red message shows there either.'), 'Question 56 is with Chris Ward.', 'Chris Ward, 24 Dec 2026, about the red "Not found. Please try to resolve this." on the asset page: "If it comes from the page refreshing as you leave, one fix should cover both the Ship To and Bill To lists." It does (SV-14863).')
W['10007912'] = lambda t: rep('10007912', t, 'The "Ship To" field still reads "ST-V38-3 Yard".', 'The "Ship To" field now reads "ST-V38-3 Yard": the change is saved.')
W['10005771'] = lambda t: rep('10005771', t, 'AUTOMATION: HOLD - not manually testable (developer/automated check only); run for the tester in the test browser on 12/23/2026', 'AUTOMATION: READY')
W['10005708'] = lambda t: rep('10005708', t, 'AUTOMATION: READY', 'AUTOMATION: HOLD - retired on 12/24/2026 (QA lead): the app always keeps one default tax for the company, so no user can create this situation')
M = json.load(open(f'{H}/moves28.json')) if os.path.exists(f'{H}/moves28.json') else {}
A = '--apply' in sys.argv
for i, f in ({} if '--moves' in sys.argv else W).items():
    d = case(i); assert d['created_by'] != 2 and d['automation_status'] != 3; n = f(d['expected'])
    if not A: print(i, 'v', d['version_no'], 'ready'); continue
    json.dump({k: d.get(k) for k in ('id', 'title', 'section_id', 'preconditions', 'steps', 'expected', 'version_no')}, open(f'{O}/{i}-before.json', 'w'), indent=1)
    case_edit_guard.require(i, 'case text'); c('PATCH', f'/cases/{i}', {'expected': n}); c('POST', '/runs/70/items/update-version', {'case_ids': [int(i)]}); z = case(i); print(i, 'v', d['version_no'], '→', z['version_no'], 'read back', html.unescape(z['expected']) == html.unescape(n))
if '--moves' in sys.argv:
    for i, s in M.items():
        d = case(i); r = c('POST', f'/cases/{i}/move', {'section_id': s}) if A else {}; z = case(i); print(i, d['section_id'], '→', z['section_id'], 'want', s, z['section_id'] == s, 'v', z['version_no'], '' if z['section_id'] == s else json.dumps(r)[:200])
