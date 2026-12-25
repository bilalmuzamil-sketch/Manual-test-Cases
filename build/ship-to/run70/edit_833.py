#!/usr/bin/env python3
"""edit_833.py — 24 Dec 2026, QA lead "yes, correct the long name test": 10005833 to PRD v41 S5-R2 (step 1 ends in "…", new step 2 full name on hover, old steps 2-3 become 3-4, waiting line gone). Before-text in edits-1224b/. Usage: python3 edit_833.py [--local] [--apply]"""
import glob, html, json, os, re, subprocess, sys
import os as _o, sys as _s; _s.path.insert(0, _o.path.join(_o.popen('git rev-parse --show-toplevel').read().strip(), 'build/testing-tools')); import case_edit_guard
H = os.path.dirname(os.path.abspath(__file__)); T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'
def c(m, u, b=None):
    r = subprocess.run(['curl', '-s', '-m', '60', '-X', m, '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + (['-H', 'Content-Type: application/json', '--data', json.dumps(b)] if b is not None else []) + [B + u], capture_output=True, text=True); return json.loads(r.stdout)
q = lambda s: s.replace('&', '&amp;').replace('"', '&#34;').replace("'", '&#039;'); i = '10005833'
d = c('GET', f'/cases/{i}'); d = d.get('data', d); assert d['created_by'] != 2 and d['automation_status'] != 3 and 'wraps or ends in' in d['expected']
S = re.findall(r'<li>.*?</li>', d['steps'], re.S); assert len(S) == 3
new = [S[0], '<li>' + q('Rest the mouse pointer on the name in the "Ship To" field of the Customer card for a few seconds.') + '</li>', '<li>' + q('Click the "Ship To" field on the Customer card.') + '</li>', S[2]]; print(S)
x = d['expected']; a, b = q('it wraps or ends in "…", never running'), q('it ends in "…", never running'); assert x.count(a) == 1; x = x.replace(a, b)
x = x.replace('Step 3:', 'Step 4:').replace('Step 2:', 'Step 3:'); k = x.index('<p><strong>Step 3:')
x = x[:k] + '<p><strong>Step 2:</strong></p><ul><li>' + q('The full name "ST-D-33 NorthernPlainsHeavyTruckAndTrailerServiceYardNumberThree" shows in a small box by the field, as it does for a long Bill To name.') + '</li></ul>' + x[k:]
m = re.search(r'<p>Last checked against build', x); src = 'Based on Ship To PRD version 41, S5-R2 (story SV-13631): "A name too long for the field ends in "…", and the full name shows on hover or tap, as Bill To does."'
x = x[:m.start()] + f'<p>{q(src)}</p><p>Last checked against build v26.52.2-9d4c7d0 (QA site sv13430) on 12/24/2026.</p><p>AUTOMATION: READY</p>'
body = {'steps': '<ol>' + ''.join(new) + '</ol>', 'expected': x}
if '--apply' in sys.argv:
    json.dump({k: d.get(k) for k in ('id', 'title', 'preconditions', 'steps', 'expected', 'version_no')}, open(f'{H}/edits-1224b/{i}-before-v41.json', 'w'), indent=1)
    case_edit_guard.require(i, 'case text'); c('PATCH', f'/cases/{i}', body); u = c('POST', '/runs/70/items/update-version', {'case_ids': [int(i)]}); z = c('GET', f'/cases/{i}'); z = z.get('data', z); print(i, 'v', d['version_no'], '→', z['version_no'], 'read back', all(html.unescape(z[k]) == html.unescape(body[k]) for k in body), u)
if '--local' in sys.argv:
    L = lambda h: [html.unescape(re.sub(r'<[^>]+>', '', y)).strip() for y in re.findall(r'<li>(.*?)</li>', h, re.S)]
    for f in glob.glob(f'{H}/../e2e/cases/*.json'):
        J = json.load(open(f)); hit = [y for y in J if y['id'] == i]
        if hit: hit[0].update(steps=L(body['steps']), exp={n: L(z) for n, z in re.findall(r'Step (\d+):</strong></p>(.*?)(?=<p><strong>Step|\Z)', x, re.S)}); json.dump(J, open(f, 'w'), indent=1, ensure_ascii=False); print('local', os.path.basename(f), hit[0]['steps'], hit[0]['exp'])
if len(sys.argv) == 1: print(body)
