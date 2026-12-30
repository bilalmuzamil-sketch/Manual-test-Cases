#!/usr/bin/env python3
"""new_case_long.py — 30 Dec 2026, QA lead "yes to all three": the test for SV-15355 "A long Ship To list is seen completely the first time it opens", words as shown to him. Usage: python3 new_case_long.py [--apply]"""
import html, json, subprocess, sys
T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'
def c(m, u, b=None):
    r = subprocess.run(['curl', '-s', '-m', '60', '-X', m, '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + (['-H', 'Content-Type: application/json', '--data', json.dumps(b)] if b is not None else []) + [B + u], capture_output=True, text=True); j = json.loads(r.stdout); return j.get('data', j) if isinstance(j, dict) else j
q = lambda s: html.escape(s, quote=True).replace('&#x27;', '&#039;').replace('&quot;', '&#34;'); li = lambda a: ''.join(f'<li>{q(x)}</li>' for x in a)
pre = ["Sign in as a user whose role has 'Customers → View' and 'Work orders → Create & Edit'.", 'Have a customer with eight saved Ship To addresses.', 'Have an Estimate work order for this customer whose Ship To is the last of them, A to Z.', 'Use a browser window about 1000 pixels high (a usual large screen).']
st = [('Open the work order and press F5. If a "New Line" window opens by itself, close it with its X.', ['The work order opens.', 'Ship To on the Customer card shows the last address.']), ('Click the "Ship To" field.', ['The whole list is inside the window.', 'The chosen address and "Add Address" can be seen without scrolling the page.'])]
body = {'title': 'A long Ship To list is seen completely the first time it opens', 'template': 1, 'type': 7, 'priority': 2, 'automation_status': 1, 'automation_type': 2, 'test_layer': 3, 'refs': 'SV-13632 (S6-R1), SV-15355', 'preconditions': '<ul>' + li(pre) + '</ul>', 'steps': '<ol>' + li([a for a, _ in st]) + '</ol>',
 'expected': ''.join(f'<p><strong>Step {n}:</strong></p><ul>{li(e)}</ul>' for n, (_, e) in enumerate(st, 1)) + '<p></p><p>Last checked against build v26.52.5-16c3ca9 (staging) on 12/30/2026.</p><p>AUTOMATION: READY</p>'}
if '--apply' in sys.argv:
    d = c('POST', '/sections/10000176/cases', body); print(d['id']); z = c('GET', f"/cases/{d['id']}"); print('read back', all(html.unescape(z[k]) == html.unescape(body[k]) for k in ('title', 'preconditions', 'steps', 'expected'))); print(c('POST', '/runs/70/items', {'selection': {'mode': 'ids', 'case_ids': [d['id']]}}))
else: print(json.dumps(body, ensure_ascii=False)[:900])
