#!/usr/bin/env python3
"""edit_w30.py — 24 Dec 2026, QA lead "1. a 2. a 3. A 4. A" (W30): 10005678 becomes a screen test, "PDF" → "printed invoice" in 10005777, the red "Not found" in 10006555. Before-texts in edits-1224b/, read back, run version updated.
Usage: python3 edit_w30.py [--apply | --local]   --local = only e2e/cases/*.json"""
import glob, html, json, os, re, subprocess, sys
import os as _o, sys as _s; _s.path.insert(0, _o.path.join(_o.popen('git rev-parse --show-toplevel').read().strip(), 'build/testing-tools')); import case_edit_guard
H = os.path.dirname(os.path.abspath(__file__)); T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'
def c(m, u, b=None):
    r = subprocess.run(['curl', '-s', '-m', '60', '-X', m, '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + (['-H', 'Content-Type: application/json', '--data', json.dumps(b)] if b is not None else []) + [B + u], capture_output=True, text=True); return json.loads(r.stdout)
P, S, X = 'preconditions', 'steps', 'expected'; q = lambda s: s.replace('&', '&amp;').replace('"', '&#34;').replace("'", '&#039;'); li = lambda *a: ''.join(f'<li>{q(x)}</li>' for x in a)
TAIL = '<p></p><p>Last checked against build v26.52.2-9d4c7d0 (QA site sv13430) on 12/24/2026.</p><p>AUTOMATION: READY</p>'
def new(i, d):
    if i == '10005678':
        pic = d[P][d[P].index('<p><strong>Attached pictures'):]
        ex = [['The asset page opens.'], ['The "Ship To" field shows.'], ['The list shows the customer row and "ST-S7-18 Yard" only: no "Add Address" and no edit icon, so no new address can be typed.'], ['The field reads "ST-S7-18 Yard".'], ['The asset details show "Ship To: ST-S7-18 Yard".'], ['The list still shows only the customer row and "ST-S7-18 Yard": no address was added.']]
        src = 'Based on Ship To PRD version 40, S7-N2 (story SV-13633): "Without \'Customers → Create & Edit\', "Add Address" and the edit icon on unsaved rows are absent, and the server refuses adding an address." This test checks what a person can do on the screen (QA lead, 24 Dec 2026).'
        return {'title': 'Without Customers Create & Edit no address can be added from an asset',
          P: '<ul>' + li("Sign in as a user whose role has 'Customers → View' and 'Work orders → Create & Edit', can open Edit Asset and does not have 'Customers → Create & Edit'.", 'Have a customer created for this test, "ST-S7-18 Shop", with an asset "ST-S7-18 Unit" and a saved Ship To address "ST-S7-18 Yard" (718 Main Street, Vernon, British Columbia V1T 3B9).') + '</ul>' + pic,
          S: '<ol>' + li('Open asset "ST-S7-18 Unit" (Customers in the top menu, open its owner\'s customer page, click the Assets tab, then click the asset\'s row).', 'Click the edit icon beside the asset\'s name (the "Edit Asset" window opens).', 'Click the "Ship To" field.', 'Pick "ST-S7-18 Yard".', 'Click "Save".', 'Click the edit icon beside the asset\'s name again, then click the "Ship To" field.') + '</ol>',
          X: ''.join(f'<p><strong>Step {n}:</strong></p><ul>{li(*e)}</ul>' for n, e in enumerate(ex, 1)) + f'<p></p><p>{q(src)}</p>' + TAIL.replace('<p></p>', '')}
    def rep(t, a, b): a, b = q(a), q(b); assert t.count(a) == 1, (i, a, t.count(a)); return t.replace(a, b)
    def tail(t): n = re.subn(r'<p>Last checked against build[^<]*</p>\s*<p>AUTOMATION: READY</p>', TAIL.replace('<p></p>', ''), t); assert n[1] == 1, i; return n[0]
    if i == '10005777': return {S: rep(d[S], 'the PDF opens in a new tab.', 'the printed invoice opens in a new tab.'), X: tail(rep(d[X], 'The PDF shows a Ship To block', 'The printed invoice shows a Ship To block'))}
    return {X: tail(rep(d[X], 'If the asset page opens, no toast shows.', 'If the asset page opens, that toast does not show. A red message "Not found. Please try to resolve this." may show there for a few seconds although the address is saved: the Bill To list does the same, so it does not fail this test (QA lead, 24 Dec 2026).'))}
for i in ('10005678', '10005777', '10006555'):
    d = c('GET', f'/cases/{i}'); d = d.get('data', d); assert d['created_by'] != 2 and d['automation_status'] != 3
    b = new(i, d) if not (i == '10005678' and 'no address can be added' in d['title']) else {}
    if '--local' in sys.argv:
        L = lambda h: [html.unescape(re.sub(r'<[^>]+>', '', x)).strip() for x in re.findall(r'<li>(.*?)</li>', h, re.S)]; g = lambda k: b.get(k, d[k])
        for f in glob.glob(f'{H}/../e2e/cases/*.json'):
            J = json.load(open(f)); hit = [x for x in J if x['id'] == i]
            if hit: hit[0].update(title=g('title'), pre=L(g(P)), steps=L(g(S)), exp={n: L(z) for n, z in re.findall(r'Step (\d+):</strong></p>(.*?)(?=<p><strong>Step|\Z)', g(X), re.S)}); json.dump(J, open(f, 'w'), indent=1, ensure_ascii=False); print(i, 'local', os.path.basename(f))
    elif '--apply' in sys.argv:
        json.dump({k: d.get(k) for k in ('id', 'title', P, S, X, 'version_no')}, open(f'{H}/edits-1224b/{i}-before-w30.json', 'w'), indent=1)
        case_edit_guard.require(i, 'case text'); c('PATCH', f'/cases/{i}', b); u = c('POST', '/runs/70/items/update-version', {'case_ids': [int(i)]}); z = c('GET', f'/cases/{i}'); z = z.get('data', z); print(i, 'v', d['version_no'], '→', z['version_no'], 'read back', all(html.unescape(z[k]) == html.unescape(v) for k, v in b.items()), u)
    else: print(i, json.dumps(b, ensure_ascii=False)[:1500])
