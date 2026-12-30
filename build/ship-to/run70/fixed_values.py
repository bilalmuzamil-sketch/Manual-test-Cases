#!/usr/bin/env python3
"""fixed_values.py — read only: fetches the live text of every test in TMS run 70 (8 at a time), saves it to /tmp/claude-0/st/run70-text.json, for the list of fixed values the QA lead asked for after the release (Rule 180). 30 Dec 2026."""
import html, json, os, re, subprocess
from concurrent.futures import ThreadPoolExecutor
T = open('/tmp/tms/token').read().strip()
def g(u):
    for _ in range(3):
        r = subprocess.run(['curl', '-s', '-m', '60', '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json', 'https://tms.shopview.com/api/v1' + u], capture_output=True, text=True).stdout
        try: return json.loads(r)
        except ValueError: pass
    raise SystemExit('no answer: ' + u)
def L(h):
    h = re.sub(r'(?i)<li[^>]*>', '\n', h or ''); h = re.sub(r'(?i)</?(p|ol|ul|div|br|hr)[^>]*>', '\n', h); return [x.strip() for x in html.unescape(re.sub(r'<[^>]+>', '', h)).split('\n') if x.strip()]
I = []; p = 1
while True:
    d = g(f'/runs/70/items?per_page=200&page={p}'); x = d.get('data') or d.get('items') or []; I += x; p += 1
    if len(x) < 200: break
ids = [i['case_id'] for i in I if not i.get('case_deleted')]
def one(c): d = g(f'/cases/{c}'); d = d.get('data') or d; return {'id': c, 'title': d['title'], 'by': d.get('created_by'), 'auto': d.get('automation_status'), 'pre': L(d['preconditions']), 'steps': L(d['steps']), 'exp': L(d['expected'])}
os.makedirs('/tmp/claude-0/st', exist_ok=True)
with ThreadPoolExecutor(8) as e: R = list(e.map(one, ids))
json.dump(R, open('/tmp/claude-0/st/run70-text.json', 'w'), ensure_ascii=False, indent=1); print(len(R))
