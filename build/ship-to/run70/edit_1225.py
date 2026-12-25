#!/usr/bin/env python3
"""edit_1225.py — 25 Dec 2026, QA lead "yes, make all four corrections …": (1) Escape + click elsewhere: 10005833, 10005873; (2) second Create Invoice click while offline
(PRD v42 S5-E3): 10007827, 10007898; (3) the New Line window sentence in every "open work order" step of the 80 tests in new-line-tests.txt ("each time it opens": closed quickly, it opens again 2 to 7 s later, tests/78). The "Last checked" line (4) is set later by
stamp_1225.py, only for tests that passed again. Before-texts in edits-1225/, read back, run 70 version updated. Usage: python3 edit_1225.py [--apply] [--only id,id]"""
import html, json, os, re, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'; O = f'{H}/edits-1225'; os.makedirs(O, exist_ok=True)
sys.path.insert(0, f'{H}/../../testing-tools'); import case_edit_guard   # Rule 176: every edit script of this folder writes through c() below
def c(m, u, b=None):
    if m == 'PATCH' and u.startswith('/cases/'): case_edit_guard.require(u.split('/')[2], 'case text')
    r = subprocess.run(['curl', '-s', '-m', '60', '-X', m, '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + (['-H', 'Content-Type: application/json', '--data', json.dumps(b)] if b is not None else []) + [B + u], capture_output=True, text=True).stdout
    return json.loads(r) if r.strip() else {}
def case(i): d = c('GET', f'/cases/{i}'); return d.get('data', d)
q = lambda s: s.replace('&', '&amp;').replace('"', '&#34;').replace("'", '&#039;')
def rep(i, t, a, b): a, b = q(a), q(b); assert t.count(a) == 1, (i, a, t.count(a)); return t.replace(a, b)
NL = 'f a "New Line" window opens by itself, close it with its X, each time it opens'; ROW = 'click its row in the results'
def newline(i, st):
    n = 0; out = []
    for li in re.split(r'(<li>.*?</li>)', st, flags=re.S):
        t = html.unescape(li)
        if li.startswith('<li>') and 'New Line' not in t and (re.search(r'[Oo]pen work order ', t) or re.match(r'<li>Reload work order \S+\.</li>', t)):
            if f'{ROW}; click the three dots' in t: li = li.replace(f'{ROW}; ', q(f'{ROW}; i{NL}; ')); n += 1
            elif f'{ROW}, then ' in t: li = li.replace(f'{ROW}, then ', q(f'{ROW}; i{NL}; then ')); n += 1
            else: assert re.search(rf'{ROW}\)\.</li>$|^<li>Reload', t), (i, t); li = li[:-5] + q(f' I{NL}.') + '</li>'; n += 1
        out.append(li)
    assert n, i; return ''.join(out), n
def offline(i, d):
    w = 'The part sale' if i == '10007898' else 'Work order'
    st = rep(i, d['steps'], 'Click "Create Invoice".', '@@').replace('@@', q('Click "Create Invoice".') + '</li><li>' + q('Wait until the message is gone, then click "Create Invoice" again (the internet is still off).'))
    e = d['expected']; 
    for a, b in (('Step 7:', 'Step 8:'), ('Step 6:', 'Step 7:')): assert e.count(a) == 1; e = e.replace(a, b)
    k = e.index('<p><strong>Step 7:</strong></p>'); e = e[:k] + '<p><strong>Step 6:</strong></p><ul><li>No invoice is created.</li><li>' + q('The same message shows again: "Invoice not created. The Ship To change is waiting for a connection."') + '</li></ul>' + e[k:]
    k = e.index('<p>Last checked'); e = e[:k] + '<p>' + q('Based on Ship To PRD version 42, S5-E3 (story SV-13631): "While the change is still waiting for a connection, every click on Create Invoice or Continue creates no invoice and shows "Invoice not created. The Ship To change is waiting for a connection." again."') + '</p>' + e[k:]
    return {'steps': st, 'expected': e}
ids = open(f'{H}/new-line-tests.txt').read().split(); ALL = sorted(set(ids) | {'10005833', '10005873', '10007827', '10007898'}); A = '--apply' in sys.argv
if '--only' in sys.argv: ALL = sys.argv[sys.argv.index('--only') + 1].split(',')
tot = 0; P = {}
for i in ALL:
    d = case(i); assert d['created_by'] != 2 and d['automation_status'] != 3, i; ch = {}
    if i in ('10007827', '10007898'): ch = offline(i, d)
    if i in ids: s, n = newline(i, ch.get('steps', d['steps'])); ch['steps'] = s; tot += n
    if i in ('10005833', '10005873'): ch['steps'] = rep(i, ch['steps'], 'Press Escape.', 'Press Escape, then click an empty place on the page.')
    P[i] = {'steps': ch.get('steps', d['steps']), 'expected': ch.get('expected', d['expected']), 'version_no': d['version_no']}
    if not A:
        if '-v' in sys.argv: print(i, *(html.unescape(re.sub(r'<[^>]+>', ' ', v)) for v in ch.values()), sep='\n  ')
        continue
    f = f'{O}/{i}-before.json'
    if not os.path.exists(f): json.dump({k: d.get(k) for k in ('id', 'title', 'section_id', 'preconditions', 'steps', 'expected', 'version_no')}, open(f, 'w'), indent=1)
    c('PATCH', f'/cases/{i}', ch); c('POST', '/runs/70/items/update-version', {'case_ids': [int(i)]}); z = case(i); ok = all(html.unescape(z[k]) == html.unescape(v) for k, v in ch.items()) and all(z[k] == d[k] for k in ('title', 'preconditions') + (() if 'expected' in ch else ('expected',)))
    print(i, 'v', d['version_no'], '→', z['version_no'], 'read back', ok, flush=True)
if not A and '--only' not in sys.argv: json.dump(P, open(f'{O}/proposed.json', 'w'), indent=1)   # run first (proposed_cases.py), written to the library only when passed
print(len(ALL), 'tests;', tot, 'steps get the New Line sentence')
