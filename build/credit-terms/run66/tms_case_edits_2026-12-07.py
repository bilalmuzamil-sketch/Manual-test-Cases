"""tms_case_edits_2026-12-07.py — QA lead's explicit go-ahead in chat on 7 Dec 2026 ("4. a", confirmed "1. a"), Rule 114(c): change the Expected of the six named
'Default' tag tests to the story's own sentences (SV-11674 S5-R2/S5-R3, SV-11680 S11-R5), and the steps of 333917/333862/333885 so a tester can follow them.
Only the named phrase is replaced (count must be exactly 1); every case is read back (new text present, other fields unchanged); run 66's copies refreshed.
Before-snapshots: recheck/tag-cases-before-2026-12-07.json, recheck/steps-cases-before-2026-12-07.json."""
import json, subprocess
T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'
def c(a):
    r = subprocess.run(['curl', '-s', '--max-time', '60', '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + a, capture_output=True, text=True)
    try: return json.loads(r.stdout)
    except Exception: return {'raw': r.stdout[:200]}
R3 = 'Story SV-11674 S5-R3: “The default carries a &#34;Default&#34; tag after its name.”'
R2 = 'Story SV-11674 S5-R2: “On New Customer, Credit Terms is prefilled with the shop&#039;s default.”'
tag = json.load(open('recheck/tag-cases-before-2026-12-07.json')); stp = json.load(open('recheck/steps-cases-before-2026-12-07.json'))
E = {
 '333880': ('Credit Terms already reads term A, with a &#34;Default&#34; tag after the name, and Credit Limit is editable.', f'Credit Terms already reads term A ({R2}) and Credit Limit is editable. In the opened Credit Terms list term A carries the tag ({R3}).'),
 '333886': ('with Credit Terms reading Net 30 (Default) and Credit Limit beside it.', f'with Credit Terms reading Net 30 ({R2}) and Credit Limit beside it. In the opened list Net 30 carries the tag ({R3}).'),
 '333887': ('with Credit Terms reading Due on Receipt (Default).', f'with Credit Terms reading Due on Receipt ({R2}). In the opened list Due on Receipt carries the tag ({R3}).'),
 '333899': ('Term A is preselected with its &#34;Default&#34; tag and the shop&#039;s own terms are offered', f'Term A is preselected ({R2}) and the shop&#039;s own terms are offered; in the opened list term A carries the tag ({R3})'),
 '333900': ('Credit Terms reads COD (Default).', f'Credit Terms reads COD ({R2}). In the opened list COD carries the tag ({R3}).'),
 '333968': ('Credit Terms is prefilled with Due on Receipt (Default).', f'Credit Terms is prefilled with Due on Receipt (Story SV-11680 S11-R5: “New Customer now shows Credit Terms (prefilled with the default, COD for existing shops) and Credit Limit”). In the opened list Due on Receipt carries the tag ({R3}).'),
}
S = {
 '333917': [('<li>Open invoice A again (the Finance tab of its work order).</li><li>In user B&#039;s browser, open invoice A.</li>', '<li>Open customer A&#039;s statement (Customers in the top menu, click the customer&#039;s name, Invoices tab, the print icon &#34;Print statement&#34;) and find invoice A&#039;s line. A work order and its Finance tab open only at the work order&#039;s own location.</li><li>In user B&#039;s browser, open the same statement the same way and find invoice A&#039;s line.</li>')],
 '333862': [('<li>Open customer A&#039;s customer page (Customers in the top menu, then click the name).</li>', '<li>Open customer A&#039;s customer page (Customers in the top menu, then click the name), click the pencil icon to open Edit Customer and read Credit Terms. The customer card shows its Credit term line only for a customer with an address, so read it in Edit Customer.</li>')],
 '333885': [('<li>Type the name of customer A in Customer Name.</li>', '<li>Type the name of customer A in Customer Name, and 1 Test Street in Address 1 (the customer card shows Credit term and Credit limit only for a customer with an address).</li>')],
}
out = {}
for k, (old, new) in E.items():
    d = tag[k]; e = d['expected']; assert e.count(old) == 1, (k, e.count(old))
    c(['-X', 'PATCH', '-H', 'Content-Type: application/json', '--data', json.dumps({'expected': e.replace(old, new)}), f"{B}/cases/{d['id']}"])
    bk = c([f"{B}/cases/{d['id']}"]); bk = bk.get('data', bk)
    out[k] = {'expected_ok': new in bk['expected'] and old not in bk['expected'], 'steps_same': bk['steps'] == d['steps'], 'pre_same': bk['preconditions'] == d['preconditions'], 'title_same': bk['title'] == d['title']}
for k, reps in S.items():
    d = stp[k]; v = d['steps']
    for old, new in reps: assert v.count(old) == 1, (k, old[:40]); v = v.replace(old, new)
    body = {'steps': v}
    if k == '333917':
        op = 'signed in at location B in a second browser.</li>'; assert d['preconditions'].count(op) == 1
        body['preconditions'] = d['preconditions'].replace(op, 'signed in at location B in a second browser, on a role that can open the Customers page.</li>')
    c(['-X', 'PATCH', '-H', 'Content-Type: application/json', '--data', json.dumps(body), f"{B}/cases/{d['id']}"])
    bk = c([f"{B}/cases/{d['id']}"]); bk = bk.get('data', bk)
    out[k] = {'steps_ok': bk['steps'] == v, 'expected_same': bk['expected'] == d['expected'], 'title_same': bk['title'] == d['title']}
ids = [tag[k]['id'] for k in E] + [stp[k]['id'] for k in S]
out['update_version'] = c(['-X', 'POST', '-H', 'Content-Type: application/json', '--data', json.dumps({'case_ids': ids}), f'{B}/runs/66/items/update-version'])
json.dump(out, open('recheck/case-edits-2026-12-07.json', 'w'), indent=1); print(json.dumps(out))
