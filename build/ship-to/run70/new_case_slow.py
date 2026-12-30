#!/usr/bin/env python3
"""new_case_slow.py — 30 Dec 2026, QA lead "Yes, and then run the tests again": creates the test for SV-15283 "On a slow computer the Ship To list still shows every saved address" (words of tickets/SV-15283-retest/NEW-TEST.md, shown to him). Usage: python3 new_case_slow.py [--apply]"""
import html, json, os, re, subprocess, sys
T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'; H = os.path.dirname(os.path.abspath(__file__))
def c(m, u, b=None):
    r = subprocess.run(['curl', '-s', '-m', '60', '-X', m, '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + (['-H', 'Content-Type: application/json', '--data', json.dumps(b)] if b is not None else []) + [B + u], capture_output=True, text=True); j = json.loads(r.stdout); return j.get('data', j) if isinstance(j, dict) else j
CODE = lambda t: re.sub(r'`(.+?)`', r'<code>\1</code>', t); q = lambda s: CODE(html.escape(s, quote=True).replace('&#x27;', '&#039;').replace('&quot;', '&#34;')); li = lambda a: ''.join(f'<li>{q(x)}</li>' for x in a)
md = open(f'{H}/tickets/SV-15283-retest/NEW-TEST.md').read(); title = re.search(r'\*\*Title:\*\* (.+)', md)[1].strip(); pre = [l[2:].strip() for l in md.split('**Set-up**')[1].split('**Steps')[0].splitlines() if l.startswith('- ')]
st = []
for l in md.splitlines():
    m = re.match(r'\d+\. (.+) → (.+)$', l)
    if m: st.append((m[1], [x.strip() for x in re.split(r'(?<=\.)\s+(?=[A-Z"])', m[2])]))
assert len(st) == 7
body = {'title': title, 'template': 1, 'type': 7, 'priority': 2, 'automation_status': 1, 'automation_type': 2, 'test_layer': 3, 'refs': 'SV-13632 (S6-R1), SV-15283', 'preconditions': '<ul>' + li(pre) + '</ul>', 'steps': '<ol>' + li([a for a, _ in st]) + '</ol>',
 'expected': ''.join(f'<p><strong>Step {n}:</strong></p><ul>{li(e)}</ul>' for n, (_, e) in enumerate(st, 1)) + '<p></p><p>Last checked against build v26.52.5-16c3ca9 (QA site sv15283) on 12/30/2026.</p><p>AUTOMATION: READY</p>'}
print(title, *pre, sep='\n'); [print(n, a, '=>', e) for n, (a, e) in enumerate(st, 1)]
if '--apply' in sys.argv:
    if any(x.get('title') == title for x in (c('GET', '/sections/10000176/cases?per_page=200') or []) if isinstance(x, dict)): sys.exit('is there already')
    d = c('POST', '/sections/10000176/cases', body); print(d.get('id'), str(d)[:200] if 'id' not in d else ''); z = c('GET', f"/cases/{d['id']}"); print('read back', all(html.unescape(z[k]) == html.unescape(body[k]) for k in ('title', 'preconditions', 'steps', 'expected')), z['id'])
