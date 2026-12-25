#!/usr/bin/env python3
"""edit_v41.py — 24 Dec 2026, Chris's answers 58 and 59 (PRD v41): 10007811 step 22 (one red message at the bottom right, window stays open; QA lead's yes "1. A"), 10007910/10007911 steps 5 and 7 (grey earlier Ship To with a loading ring while offline; needs the QA lead's yes first). Before-texts in edits-1224b/.
Usage: python3 edit_v41.py [--local | --apply] <ids…>   --local = only e2e/cases/*.json"""
import glob, html, json, os, re, subprocess, sys
import os as _o, sys as _s; _s.path.insert(0, _o.path.join(_o.popen('git rev-parse --show-toplevel').read().strip(), 'build/testing-tools')); import case_edit_guard
H = os.path.dirname(os.path.abspath(__file__)); T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'
def c(m, u, b=None):
    r = subprocess.run(['curl', '-s', '-m', '60', '-X', m, '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + (['-H', 'Content-Type: application/json', '--data', json.dumps(b)] if b is not None else []) + [B + u], capture_output=True, text=True); return json.loads(r.stdout)
q = lambda s: s.replace('&', '&amp;').replace('"', '&#34;').replace("'", '&#039;')
TAIL = '<p>Last checked against build v26.52.2-9d4c7d0 (QA site sv13430) on 12/24/2026.</p><p>AUTOMATION: READY</p>'
def rep(i, t, a, b): a, b = q(a), q(b); assert t.count(a) == 1, (i, a, t.count(a)); return t.replace(a, b)
def new(i, d):
    t = d['expected']
    if i == '10007811':
        t = rep(i, t, '"Name already used" shows in the Edit Asset window in red, and the window stays open: the customer already has a saved address named "ST-TP-9 Yard".', 'One red message, "Name already used", shows at the bottom right for about 5 seconds, and the Edit Asset window stays open: the customer already has a saved address named "ST-TP-9 Yard".')
        src = 'Based on Ship To PRD version 41, S3-N6 (story SV-13629): "If another user saves the same Name first, the later save is refused at the window\'s Save with the app\'s standard error toast "Name already used" and the window stays open; renaming the address and saving again works." Chris Ward, 24 Dec 2026: "the refused save should show one error pop-up, not two".'
    else:
        n = {'10007910': '1', '10007911': '2'}[i]; y = f'"ST-V38-{n} Yard"'
        t = rep(i, t, f'The "Ship To" field reads {y}. The change waits for the connection.', 'The "Ship To" field keeps showing "This customer", in grey with a loading ring: the change waits for the connection.')
        t = rep(i, t, f'The "Ship To" field still reads {y}.', f'The loading ring goes away and the "Ship To" field reads {y}: the change is saved.')
        src = 'Based on Ship To PRD version 41, S5-E3 (story SV-13631): "While a change waits for a connection, the field keeps showing the earlier Ship To in grey with a loading ring; when the connection is back it switches to the new Ship To and saves."'
    m = re.search(r'(<p>Last checked against build[^<]*</p>\s*)?<p>AUTOMATION: [^<]*</p>\s*$', t); assert m, i
    return {'expected': t[:m.start()] + f'<p>{q(src)}</p>' + TAIL}
for i in [a for a in sys.argv[1:] if a.isdigit()]:
    d = c('GET', f'/cases/{i}'); d = d.get('data', d); assert d['created_by'] != 2 and d['automation_status'] != 3
    b = new(i, d)
    if '--local' in sys.argv:
        L = lambda h: [html.unescape(re.sub(r'<[^>]+>', '', x)).strip() for x in re.findall(r'<li>(.*?)</li>', h, re.S)]
        for f in glob.glob(f'{H}/../e2e/cases/*.json'):
            J = json.load(open(f)); hit = [x for x in J if x['id'] == i]
            if hit: hit[0]['exp'] = {n: L(z) for n, z in re.findall(r'Step (\d+):</strong></p>(.*?)(?=<p><strong>Step|\Z)', b['expected'], re.S)}; json.dump(J, open(f, 'w'), indent=1, ensure_ascii=False); print(i, 'local', os.path.basename(f))
    elif '--apply' in sys.argv:
        json.dump({k: d.get(k) for k in ('id', 'title', 'preconditions', 'steps', 'expected', 'version_no')}, open(f'{H}/edits-1224b/{i}-before-v41.json', 'w'), indent=1)
        case_edit_guard.require(i, 'case text'); c('PATCH', f'/cases/{i}', b); u = c('POST', '/runs/70/items/update-version', {'case_ids': [int(i)]}); z = c('GET', f'/cases/{i}'); z = z.get('data', z); print(i, 'v', d['version_no'], '→', z['version_no'], 'read back', html.unescape(z['expected']) == html.unescape(b['expected']), u)
    else: print(i, b['expected'][-900:])
