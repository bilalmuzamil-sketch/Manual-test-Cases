#!/usr/bin/env python3
"""new_case_rename.py — 24 Dec 2026: new library test for PRD v41 S3-N6 "renaming the address and saving again works" in Edit Customer (no test covered it). Usage: python3 new_case_rename.py [--apply]"""
import html, json, subprocess, sys
T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'
def c(m, u, b=None):
    r = subprocess.run(['curl', '-s', '-m', '60', '-X', m, '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + (['-H', 'Content-Type: application/json', '--data', json.dumps(b)] if b is not None else []) + [B + u], capture_output=True, text=True); return json.loads(r.stdout)
q = lambda s: html.escape(s, quote=True).replace('&#x27;', '&#039;').replace('&quot;', '&#34;'); li = lambda a: ''.join(f'<li>{q(x)}</li>' for x in a)
Y, Y2 = '"ST-TR-1 Yard"', '"ST-TR-1 Yard Two"'
add = lambda a1, pc: [('Click the "Ship To" field.', ['The list shows the customer row and "Add Address" only.']), ('Click "Add Address".', ['The Add Address window opens.']), (f'Type {Y} in Name.', [f'Name shows {Y}.']), (f'Type "{a1}" in Address 1.', [f'Address 1 shows "{a1}".']), ('Type "Vernon" in City.', ['City shows "Vernon".']), ('Pick "British Columbia" in State/Province.', ['State/Province shows "British Columbia".']), (f'Type "{pc}" in ZIP/Postal Code.', [f'ZIP/Postal Code shows "{pc}".']), ('Click "Save" in the Add Address window.', [f'The Add Address window closes; {Y} is held in Edit Customer, not saved yet.'])]
st = [('Open the customer page of "ST-TR-1 Shop" (Customers in the top menu, then click the name; type it in Search if it is not listed).', ['The customer page opens.']), ('Click the edit icon at the top right of the customer card.', ['The Edit Customer window opens.'])] + add('2309 Main Street', 'V1T 3E9') \
 + [('In a second browser tab, open the customer page of "ST-TR-1 Shop".', ['The customer page opens in the second tab.']), ('In the second tab, click the edit icon at the top right of the customer card.', ['The Edit Customer window opens.'])] + add('1309 Main Street', 'V1T 3D9') \
 + [('In the second tab, click "Save" in the Edit Customer window.', [f'The Edit Customer window closes: {Y} at 1309 Main Street is now a saved address.']),
    ('Back in the first tab, click "Save" in the Edit Customer window.', ['A red message "Name already used" shows at the bottom right for a few seconds.', 'The Edit Customer window stays open.']),
    (f'In the first tab, click the "Ship To" field, then the edit icon on the {Y} row.', ['The Edit Address window opens and Address 1 shows "2309 Main Street".']),
    (f'Type {Y2} in Name, replacing the name there.', [f'Name shows {Y2}.']), ('Click "Save" in the Edit Address window.', ['The Edit Address window closes.']),
    ('Click "Save" in the Edit Customer window.', ['No "Name already used" message shows.', 'The Edit Customer window closes.']),
    ('Click the edit icon at the top right of the customer card, then click the "Ship To" field.', [f'The list shows both {Y} and {Y2}.'])]
src = 'Based on Ship To PRD version 41, S3-N6 (story SV-13629): "If another user saves the same Name first, the later save is refused at the window\'s Save with the app\'s standard error toast "Name already used" and the window stays open; renaming the address and saving again works."'
body = {'project_id': 1, 'section_id': 10000177, 'title': 'After "Name already used", renaming the address in Edit Customer and saving again works', 'template': 1, 'type': 7, 'priority': 2, 'automation_status': 1, 'automation_type': 2, 'test_layer': 1, 'refs': 'SV-13629 (S3-N6), SV-13627',
 'preconditions': '<ul>' + li(["Sign in as a user whose role has 'Customers → View' and 'Customers → Create & Edit'.", 'Have a customer created for this test, "ST-TR-1 Shop", in Canada, with no saved Ship To addresses.']) + '</ul>',
 'steps': '<ol>' + li([a for a, _ in st]) + '</ol>', 'expected': ''.join(f'<p><strong>Step {n}:</strong></p><ul>{li(e)}</ul>' for n, (_, e) in enumerate(st, 1)) + f'<p></p><p>{q(src)}</p><p>Last checked against build v26.52.2-9d4c7d0 (QA site sv13430) on 12/24/2026.</p><p>AUTOMATION: READY</p>'}
if '--apply' in sys.argv:
    r = c('POST', '/sections/10000177/cases', {k: v for k, v in body.items() if k not in ('project_id', 'section_id')}); d = r.get('data', r); print(json.dumps(r)[:300] if 'id' not in d else (d['id'], d['title'])); 
    if 'id' in d: z = c('GET', f"/cases/{d['id']}"); z = z.get('data', z); print('read back', all(html.unescape(z[k]) == html.unescape(body[k]) for k in ('title', 'preconditions', 'steps', 'expected')))
else: print(len(st), json.dumps(body, ensure_ascii=False)[:700])
