"""fetch_cases.py — 9 Dec 2026, Bill To run 62: fetch every run item's pinned case content into cases/<item>.json and write one plain-text file per section
(sections/<nn>-<name>.txt: preconditions, steps, expected without the source block). Usage: python3 fetch_cases.py"""
import json, subprocess, html, re, os
from concurrent.futures import ThreadPoolExecutor
T = open('/tmp/tms/token').read().strip(); items = json.load(open('items.json')); os.makedirs('cases', exist_ok=True); os.makedirs('sections', exist_ok=True)
f = lambda s: re.sub(r'[ \t]+', ' ', html.unescape(re.sub(r'<img[^>]*>', '[img]', re.sub(r'<[^>]+>', '', re.sub(r'<(li)[^>]*>', '\n - ', re.sub(r'</(p|ul|ol|h\d)>|<br ?/?>', '\n', s or '')))))).strip()
def get(x):
    p = 'cases/%d.json' % x['id']
    if not os.path.exists(p) or os.path.getsize(p) < 50:
        r = subprocess.run(['curl', '-s', '--max-time', '60', '-H', 'Authorization: Bearer ' + T, 'https://tms.shopview.com/api/v1/run-items/%d' % x['id']], capture_output=True, text=True); open(p, 'w').write(r.stdout)
with ThreadPoolExecutor(8) as ex: list(ex.map(get, items))
order = []; by = {}
for x in sorted(items, key=lambda x: x['display_order']):
    s = x['section_name']; 
    if s not in by: by[s] = []; order.append(s)
    c = json.load(open('cases/%d.json' % x['id']))['content']; e = f(c.get('expected'))
    for cut in ('Source', 'Last checked', 'Exact quotes'):
        k = e.find(cut); e = e[:k] if k > 40 else e
    st = c.get('steps'); st = '\n'.join('%d. %s => %s' % (i + 1, f(s.get('content')), f(s.get('expected'))) for i, s in enumerate(st)) if isinstance(st, list) else f(st)
    by[s].append('### item %d · case %d · %s\nPRE:\n%s\nSTEPS:\n%s\nEXPECTED:\n%s\n' % (x['id'], x['case_id'], x['title'], f(c.get('preconditions')), st, e.strip()))
for n, s in enumerate(order, 1):
    open('sections/%02d-%s.txt' % (n, re.sub(r'[^A-Za-z0-9]+', '-', s)[:50]), 'w').write('\n'.join(by[s]))
print('\n'.join('%02d %3d %6d  %s' % (n, len(by[s]), len('\n'.join(by[s])), s) for n, s in enumerate(order, 1)))
