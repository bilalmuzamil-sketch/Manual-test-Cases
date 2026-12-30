#!/usr/bin/env python3
"""edit_fixed_values.py — 30 Dec 2026, QA lead "Yes": puts the approved general words into the Ship To tests of proposed-fixed-values-1230.json (each old line replaced at its own place), then reads back. Without --apply it only checks that every old line is found. --only id,id. Before texts: run70/edits-1230/<id>-before-fixed.json."""
import html, json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, f'{H}/../../testing-tools'); import case_edit_guard
T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'; GO = '--apply' in sys.argv; ONLY = sys.argv[sys.argv.index('--only') + 1].split(',') if '--only' in sys.argv else None
def c(m, u, b=None):
    r = subprocess.run(['curl', '-s', '-m', '60', '-X', m, '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + (['-H', 'Content-Type: application/json', '--data', json.dumps(b)] if b is not None else []) + [B + u], capture_output=True, text=True).stdout; j = json.loads(r) if r.strip() else {}; return j.get('data', j) if isinstance(j, dict) else j
def L(h):
    h = re.sub(r'(?i)<li[^>]*>', '\n', h or ''); h = re.sub(r'(?i)</?(p|ol|ul|div|br|hr)[^>]*>', '\n', h); return [x.strip() for x in html.unescape(re.sub(r'<[^>]+>', '', h)).split('\n') if x.strip()]
def put(t, no, old, new):
    ls = L(t)
    if no > len(ls) or ls[no - 1] != old: return None
    k = ls[:no].count(old); n = 0
    for m in re.finditer(r'>([^<>]+)<', t):
        if html.unescape(m[1]).strip() == old:
            n += 1
            if n == k: return t[:m.start(1)] + html.escape(new, quote=False).replace('"', '&#34;') + t[m.end(1):]
def one(o):
    i = str(o['id']); d = c('GET', f'/cases/{i}'); nv = {'steps': d['steps'], 'expected': d['expected']}
    if d['created_by'] == 2 or d['automation_status'] == 3: return i, 'HELD'
    for x in o['changes']:
        f = 'steps' if x['part'] == 'step' else 'expected'; r = put(nv[f], x['no'], x['old'], x['new'])
        if r is None: return i, 'NOT FOUND ' + x['old']
        nv[f] = r
    if not GO: return i, 'ready'
    case_edit_guard.require(i, 'fixed values, words of the page'); os.makedirs(f'{H}/edits-1230', exist_ok=True); json.dump(d, open(f'{H}/edits-1230/{i}-before-fixed.json', 'w'), indent=1)
    c('PATCH', f'/cases/{i}', nv); c('POST', '/runs/70/items/update-version', {'case_ids': [int(i)]}); z = c('GET', f'/cases/{i}')
    return i, 'done' if all(html.unescape(z[k]) == html.unescape(v) for k, v in {**{k: d[k] for k in ('title', 'preconditions', 'refs')}, **nv}.items()) else 'READ BACK DIFFERS'
O = [o for o in json.load(open(f'{H}/../proposed-fixed-values-1230.json')) if o['changes'] and o['auto'] != 3 and (not ONLY or str(o['id']) in ONLY)]
with ThreadPoolExecutor(6) as e: R = list(e.map(one, O))
import collections; print(collections.Counter(r[1].split(' ')[0] for r in R)); [print(*r) for r in R if r[1] not in ('ready', 'done')]
