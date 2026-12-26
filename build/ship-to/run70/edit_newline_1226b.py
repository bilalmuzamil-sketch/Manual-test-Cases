#!/usr/bin/env python3
"""edit_newline_1226b.py — 26 Dec 2026, QA lead "yes, accept the wording changes": the sentence 'If a "New Line" window opens by itself, close it with its X.' is added at the end of ONE step of the 86 tests in new-line-proposal-2.csv, nothing else. The live step must read exactly as the list shows, else the test is skipped and named. Before-texts in edits-1226/. Usage: python3 edit_newline_1226.py [--apply]"""
import csv, html, json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
H = os.path.dirname(os.path.abspath(__file__)); T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'; O = f'{H}/edits-1226'; os.makedirs(O, exist_ok=True)
sys.path.insert(0, f'{H}/../../testing-tools'); import case_edit_guard; A = '--apply' in sys.argv
def c(m, u, b=None):
    if m == 'PATCH': case_edit_guard.require(u.split('/')[2], 'New Line sentence')
    r = subprocess.run(['curl', '-s', '-m', '60', '-X', m, '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + (['-H', 'Content-Type: application/json', '--data', json.dumps(b)] if b is not None else []) + [B + u], capture_output=True, text=True).stdout
    return json.loads(r) if r.strip() else {}
def case(i): d = c('GET', f'/cases/{i}'); return d.get('data', d)
S = ' If a &#34;New Line&#34; window opens by itself, close it with its X.'; norm = lambda t: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', t))).strip()
def one(r):
    i, _, _, n, now, _ = r; d = case(i)
    if d['created_by'] == 2 or d['automation_status'] == 3: return i, 'HELD (author or automated)'
    li = re.findall(r'<li>.*?</li>', d['steps'], flags=re.S); k = int(n) - 1
    if 'window opens by itself' in html.unescape(d['steps']): return i, 'already there'
    if k >= len(li) or norm(li[k]) != norm(now): return i, 'STEP DIFFERS: ' + (norm(li[k])[:120] if k < len(li) else 'none')
    if li.count(li[k]) != 1 and d['steps'].count(li[k]) != li.count(li[k]): return i, 'unclear'
    pos = 0
    for x in li[:k]: pos = d['steps'].index(x, pos) + len(x)
    p = d['steps'].index(li[k], pos); new = d['steps'][:p] + re.sub(r'\s*</li>$', S + '</li>', li[k]) + d['steps'][p + len(li[k]):]
    if not A: return i, 'ready'
    json.dump({x: d.get(x) for x in ('id', 'title', 'section_id', 'preconditions', 'steps', 'expected', 'version_no')}, open(f'{O}/{i}-before.json', 'w'), indent=1)
    c('PATCH', f'/cases/{i}', {'steps': new}); c('POST', '/runs/70/items/update-version', {'case_ids': [int(i)]}); z = case(i)
    return i, 'done' if html.unescape(z['steps']) == html.unescape(new) and all(z[x] == d[x] for x in ('title', 'preconditions', 'expected')) else 'READ BACK DIFFERS'
R = list(csv.reader(open(f'{H}/new-line-proposal-2.csv')))[1:]; from collections import Counter
with ThreadPoolExecutor(6) as ex: res = list(ex.map(one, R))
print(Counter(s.split(':')[0] for _, s in res)); [print(i, s) for i, s in res if s not in ('ready', 'done')]
