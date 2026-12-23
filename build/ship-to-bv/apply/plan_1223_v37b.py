# QA lead, 23 Dec 2026, "Yes to all": lane part only (checked line, marker, two set-up gaps) for the tests the test-writing session brought to requirements version 37 at 14:14 UTC. Its wording and every expected result stay. Walks: w220-w225 on v26.52.0-4188232.
import sys, os, re, json, html; D = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE + '/../../bill-to-bv'); sys.path.insert(0, 'tms'); from tms_client import TMS
t = TMS(); C = {}; P = {}; B = 'v26.52.0-4188232 (QA site sv13430) on 12/23/2026'; q = lambda s: s.replace('"', '&#34;').replace("'", '&#039;')
def get(c):
    k = C.setdefault(c, t.case(c)); assert k['created_by'] == 4 and k['automation_status'] != 3, c; return k
def tail(c, new):
    e, n = re.subn(r'(?:<p>(?:Partly|Last) checked against build [^<]*</p>\s*)?<p>AUTOMATION: [^<]*</p>\s*$', lambda m: new, get(c)['expected']); assert n == 1, (c, get(c)['expected'][-300:]); P.setdefault(str(c), {})['expected'] = e
def sub(c, f, old, new):
    x = P.setdefault(str(c), {}).get(f) or get(c)[f]; o = next((o for o in (q(old), old) if x.count(o) == 1), None); assert o, (c, f, x[-900:]); P[str(c)][f] = x.replace(o, q(new))
READY = f'<p>Last checked against build {B}.</p><p>AUTOMATION: READY</p>'
for c in (10005674, 10005675, 10005699, 10007899, 10007901, 10007904): tail(c, READY)
# the Change Customer list offers only customers that have a contact (seen: "No results" until my customer had one)
sub(10005699, 'preconditions', '920 Harvey Avenue, Kelowna, British Columbia V1Y 8D2), its default Ship To.', '920 Harvey Avenue, Kelowna, British Columbia V1Y 8D2), its default Ship To, and with a contact (the "Change Customer" window lists only customers that have a contact).')
MSG, SUITE = 'the message "Invoice not created. The Ship To change is waiting for a connection."', 'Address 2 counting as part of the address, so that two suites in one building are two addresses'
HINT = 'the gray line "Used before in" for an address at the same street'
MISS = {10007827: MSG + ' from Create Invoice', 10007898: MSG + ' from Create Invoice on a part sale', 10007889: SUITE, 10007890: SUITE, 10007891: SUITE, 10007892: SUITE, 10007893: SUITE, 10007894: HINT + ' in Edit Address', 10007895: HINT + ' once another tax is picked', 10007896: HINT + ' when a tax is picked first'}
for c, m in MISS.items(): tail(c, q(f'<p>Partly checked against build {B}; not on that build yet: {m}.</p><p>AUTOMATION: Not available on Build to test Yet - Last checked 12/23/2026</p>'))
# the saved addresses load only while the internet is on (w222): the list is opened once before it goes off
for c, y in ((10007827, 'ST-V35-11 Yard'), (10007898, 'ST-V37-10 Yard')): sub(c, 'steps', 'Look at the Customer card at the left of the page (on a computer it is already open).', f'Look at the Customer card at the left of the page (on a computer it is already open) and click its "Ship To" field once, so that the list shows "{y}" (the saved addresses load only while the internet is on).')
e = get(10007838)['expected']; assert 'QuickBooks does not show the country' in html.unescape(e); tail(10007838, '<p>Last checked against build v26.50.4-8e20e02 (QA site sv13430) on 12/23/2026.</p><p>AUTOMATION: HOLD - not manually testable (developer/automated check only); run for the tester in the test browser on 12/23/2026</p>')
json.dump(P, open(D + '/plan.json', 'w')); json.dump({c: {'base_version': C[int(c)]['version_no'], 'updated_by': C[int(c)]['updated_by']} for c in P}, open(D + '/plan-info.json', 'w')); json.dump(MISS, open(D + '/miss.json', 'w')); print('planned', len(P))
for c in ('10007827', '10005699'): print(html.unescape(re.sub('<[^>]+>', ' ', P[c].get('steps') or P[c]['preconditions']))[-700:])
