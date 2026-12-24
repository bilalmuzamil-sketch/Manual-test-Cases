#!/usr/bin/env python3
"""new_case_street.py — 24 Dec 2026, QA lead "add the same-street test": the same-street half of SV-14861 (PRD v41 S3-N3 + S3-N6). Usage: python3 new_case_street.py [--apply]"""
import html, json, subprocess, sys
T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'
def c(m, u, b=None):
    r = subprocess.run(['curl', '-s', '-m', '60', '-X', m, '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + (['-H', 'Content-Type: application/json', '--data', json.dumps(b)] if b is not None else []) + [B + u], capture_output=True, text=True); return json.loads(r.stdout)
q = lambda s: html.escape(s, quote=True).replace('&#x27;', '&#039;').replace('&quot;', '&#34;'); li = lambda a: ''.join(f'<li>{q(x)}</li>' for x in a)
M, O = '"ST-TS-1 Mine"', '"ST-TS-1 Theirs"'
add = lambda n: [('Click the "Ship To" field.', ['The list shows the customer row and "Add Address" only.']), ('Click "Add Address".', ['The Add Address window opens.']), (f'Type {n} in Name.', [f'Name shows {n}.']), ('Type "2309 Main Street" in Address 1.', ['Address 1 shows "2309 Main Street".']), ('Type "Vernon" in City.', ['City shows "Vernon".']), ('Pick "British Columbia" in State/Province.', ['State/Province shows "British Columbia".']), ('Type "V1T 3E9" in ZIP/Postal Code.', ['ZIP/Postal Code shows "V1T 3E9".']), ('Click "Save" in the Add Address window.', [f'The Add Address window closes; {n} is held in Edit Customer, not saved yet.'])]
st = [('Open the customer page of "ST-TS-1 Shop" (Customers in the top menu, then click the name; type it in Search if it is not listed).', ['The customer page opens.']), ('Click the edit icon at the top right of the customer card.', ['The Edit Customer window opens.'])] + add(M) \
 + [('In a second browser tab, open the customer page of "ST-TS-1 Shop".', ['The customer page opens in the second tab.']), ('In the second tab, click the edit icon at the top right of the customer card.', ['The Edit Customer window opens.'])] + add(O) \
 + [('In the second tab, click "Save" in the Edit Customer window.', [f'The Edit Customer window closes: {O} at 2309 Main Street is now a saved address.']),
    ('Back in the first tab, click "Save" in the Edit Customer window.', ['A red message "Already saved as ST-TS-1 Theirs" shows at the bottom right for a few seconds.', 'The Edit Customer window stays open.']),
    (f'In the first tab, click the "Ship To" field, then the edit icon on the {M} row.', ['The Edit Address window opens and Address 1 shows "2309 Main Street".']),
    ('Type "4409 Water Street" in Address 1, replacing the street there.', ['Address 1 shows "4409 Water Street".']), ('Click "Save" in the Edit Address window.', ['The Edit Address window closes.']),
    ('Click "Save" in the Edit Customer window.', ['No "Already saved as" message shows.', 'The Edit Customer window closes.']),
    ('Click the edit icon at the top right of the customer card, then click the "Ship To" field.', [f'The list shows both {M} and {O}.'])]
src = 'Based on Ship To PRD version 41, story SV-13629. S3-N3: "An address whose street (Address 1), Address 2, city and ZIP/Postal all match another saved address of this customer shows "Already saved as [name]" under Address 1 and is not saved." S3-N6: "renaming the address and saving again works" (written for the Name; the QA lead asked on 24 Dec 2026 to test the street the same way, SV-14861).'
body = {'project_id': 1, 'section_id': 10000177, 'title': 'After "Already saved as", correcting the street in Edit Customer and saving again works', 'template': 1, 'type': 7, 'priority': 2, 'automation_status': 1, 'automation_type': 2, 'test_layer': 1, 'refs': 'SV-13629 (S3-N3 S3-N6), SV-13627',
 'preconditions': '<ul>' + li(["Sign in as a user whose role has 'Customers → View' and 'Customers → Create & Edit'.", 'Have a customer created for this test, "ST-TS-1 Shop", in Canada, with no saved Ship To addresses.']) + '</ul>',
 'steps': '<ol>' + li([a for a, _ in st]) + '</ol>', 'expected': ''.join(f'<p><strong>Step {n}:</strong></p><ul>{li(e)}</ul>' for n, (_, e) in enumerate(st, 1)) + f'<p></p><p>{q(src)}</p><p>Last checked against build v26.52.2-9d4c7d0 (QA site sv13430) on 12/24/2026.</p><p>AUTOMATION: READY</p>'}
if '--apply' in sys.argv:
    r = c('POST', '/sections/10000177/cases', {k: v for k, v in body.items() if k not in ('project_id', 'section_id')}); d = r.get('data', r); print(json.dumps(r)[:300] if 'id' not in d else (d['id'], d['title'])); 
    if 'id' in d: z = c('GET', f"/cases/{d['id']}"); z = z.get('data', z); print('read back', all(html.unescape(z[k]) == html.unescape(body[k]) for k in ('title', 'preconditions', 'steps', 'expected')))
else: print(len(st), json.dumps(body, ensure_ascii=False)[:700])
