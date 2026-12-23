# QA lead, 23 Dec 2026: "Yes to all, go with your recommendations". The on-hold tests run in the test browser (walks w137-w168), three corrections, one retirement, one wait. Expected results never change except the approved "200" -> "201 Created", the checked line and the marker; C10005595 gets its approved hand route (its result line is kept word for word).
# Usage: plan_sixteen.py <plan dir>
import json, sys, re, os; D = os.path.abspath(sys.argv[1]); sys.path.insert(0, os.path.abspath('../../bill-to-bv/tms')); os.chdir('../../bill-to-bv'); from tms_client import TMS
q = lambda s: s.replace('&', '&amp;').replace('"', '&#34;').replace("'", '&#039;')
B = 'v26.50.4-8e20e02 (QA site sv13430)'; LAST = f'Last checked against build {B} on 12/23/2026.'; NM = 'AUTOMATION: HOLD - not manually testable (developer/automated check only)'
def tail(e, checked, marker):
    x, n = re.subn(r'(<p>(?:Last|Partly) checked against build [^<]*</p>\s*)?<p>AUTOMATION: [^<]*</p>\s*$', lambda m: f'<p>{q(checked)}</p><p>{q(marker)}</p>', e); assert n == 1; return x
t = TMS(); C = {}; P = {}
def get(i): C[i] = t.case(i); return C[i]
PASSED = [10005550, 10005596, 10005605, 10005678, 10005551, 10005564, 10005635, 10005676, 10005658, 10007825, 10007826, 10005677, 10005771, 10005779]
for i in PASSED: P[i] = {'expected': tail(get(i)['expected'], LAST, NM + '; run for the tester in the test browser on 12/23/2026')}
for i in (10007838, 10007839): P[i] = {'expected': tail(get(i)['expected'], f'Partly checked against build {B} on 12/23/2026; not seen yet: the shipping address QuickBooks stores on the two credit memos.', NM + '; released by a new QuickBooks sign-in (asked the QA lead 12/23/2026)')}
for i in (10005783, 10005784):
    e = get(i)['expected']; assert e.count('The response is 200;') == 1; P[i] = {'expected': tail(e.replace('The response is 200;', 'The response is 201 Created;'), LAST, 'AUTOMATION: READY')}
P[10007815] = {'expected': tail(get(10007815)['expected'], f'Partly checked against build {B} on 12/23/2026; not on that build yet: the gray hint when a document already used the tax on the same street too.', 'AUTOMATION: Not available on Build to test Yet - Last checked 12/23/2026')}
c = get(10005595); OLD = q('Country reads "Canada", the country its postal code shape shows.'); assert c['expected'].count(OLD) == 1
KEY = re.search(r'<li>(You have a Public API key for the organization.*?)</li>', C[10005783]['preconditions'], re.S).group(1); KEY = re.sub(q(' The id of a customer, asset or work order is the long code in the browser\'s address bar while its page is open.'), '', KEY)
li = lambda *a: ''.join(f'<li>{x}</li>' for x in a); n = 'ST-S3-31'
P[10005595] = {'preconditions': '<ul>' + li(q("Sign in as a user whose role has 'Customers → View' and 'Customers → Create & Edit'."), KEY, q(f'Have a customer created for this test, "{n} Shop", with Country "United States".'), q(f'Have a second customer created for this test, "{n} Blank", that has no country. New Customer always fills one in, so create it in API Documentation: open Customers → "Create customer", replace the text in the Body box with {{ "name": "{n} Blank", "address_1": "4595 Water Street", "city": "Kelowna", "postal_code": "V1Y 9T6" }} and click "Send API Request".')) + '</ul>',
  'steps': '<ol>' + li(q(f'Open the customer page of "{n} Shop" (Customers in the top menu, then click the name; type it in Search if it is not listed).'), q('Click the edit icon at the top right of the customer card (the "Edit Customer" window opens).'), q('Click the "Ship To" field.'), q('Click "Add Address".'), q(f'In Name, type "{n} Bl" and wait for the list "From other customers".'), q(f'Click "{n} Blank" in the list.')) + '</ol>'}
S = lambda k, x: f'<p><strong>Step {k}:</strong></p><ul><li>{x}</li></ul>'
P[10005595]['expected'] = S(1, 'The customer page opens.') + S(2, 'The Edit Customer window opens.') + S(3, 'The Ship To list opens.') + S(4, q('The Add Address window opens with Country on "United States".')) + S(5, q(f'The list shows "{n} Blank" with "4595 Water Street, Kelowna".')) + S(6, OLD) + f'<p></p><p>{q(LAST)}</p><p>AUTOMATION: READY</p>'
os.makedirs(D, exist_ok=True); json.dump({str(k): v for k, v in P.items()}, open(D + '/plan.json', 'w'), indent=1, ensure_ascii=False); json.dump({str(k): {'base_version': C[k]['version_no'], 'updated_by': C[k]['updated_by']} for k in P}, open(D + '/plan-info.json', 'w'), indent=1)
json.dump({str(k): C[k] for k in P}, open(D + '/before.json', 'w'), ensure_ascii=False); print(len(P), {k: list(v) for k, v in P.items()}); print(re.sub('<[^>]+>', ' ', P[10005595]['preconditions'])[:1500])
