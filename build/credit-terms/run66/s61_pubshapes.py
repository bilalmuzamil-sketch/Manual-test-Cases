"""s61_pubshapes.py — 7 Dec 2026 (QA lead: "If we can test those 8 tests on staging somehow then please do that on staging too"): Public API routes to the pre-release
shapes on STAGING that the screen/imports refuse: (1) Net 30 customer with limit $1,000 then PATCH term only -> COD / Credit Hold (does the limit stay?); (2) COD
customer PATCH limit only; (3) a vendor PATCH credit_term "NET 45" (stored as sent?). Every write read back from the Public API (limits are in cents). Key in /tmp only."""
import json, subprocess, time
K = open('/tmp/stg-openapi/key').read().strip(); B = 'https://api.staging.shopview.com/api/v1'
def api(m, p, body=None):
    a = ['curl', '-s', '-m', '60', '-X', m, '-H', 'Authorization: Bearer ' + K, '-H', 'Accept: application/json', '-H', 'Idempotency-Key: zz-%f' % time.time(), '-w', '\n%{http_code}']
    if body is not None: a += ['-H', 'Content-Type: application/json', '--data', json.dumps(body)]
    r = subprocess.run(a + [B + p], capture_output=True, text=True).stdout; t, _, st = r.rpartition('\n')
    try: j = json.loads(t)
    except Exception: j = t[:300]
    return int(st or 0), j
def rd(kind, i): st, j = api('GET', f'/{kind}/{i}'); d = j.get('data', j) if isinstance(j, dict) else {}; return {'term': d.get('credit_term'), 'limit': d.get('credit_limit'), 'name': d.get('name')}
o = {}; T = str(int(time.time()) % 10000)
for tag, target in (('cod', 'COD'), ('hold', 'Credit Hold')):
    st, j = api('POST', '/customers', {'name': f'ZZ CT Pre {tag} {T}', 'credit_term': 'Net 30', 'credit_limit': 100000}); i = (j.get('data') or {}).get('id') if isinstance(j, dict) else None
    r = {'create': st, 'id': i, 'start': rd('customers', i) if i else str(j)[:200]}
    if i:
        st2, j2 = api('PATCH', f'/customers/{i}', {'credit_term': target}); r['patchTermOnly'] = [st2, str(j2)[:200] if st2 >= 300 else ''] ; r['after'] = rd('customers', i)
    o[tag] = r
st, j = api('POST', '/customers', {'name': f'ZZ CT Pre codlim {T}', 'credit_term': 'COD'}); i = (j.get('data') or {}).get('id') if isinstance(j, dict) else None
st2, j2 = api('PATCH', f'/customers/{i}', {'credit_limit': 100000}); o['codLimitOnly'] = {'id': i, 'patch': [st2, str(j2)[:200]], 'after': rd('customers', i)}
st, j = api('GET', '/vendors?page=1&per_page=5'); v = ((j.get('data') or [None])[0] if isinstance(j, dict) else None) or {}
o['vendorSample'] = {k: v.get(k) for k in ('id', 'name', 'credit_term', 'tax_id')}
st, j = api('POST', '/vendors', {'name': f'ZZ CT Pre VendNET45 {T}', 'credit_term': 'NET 45', 'tax_id': v.get('tax_id'), 'location_id': 'b3c8c820-f815-4cf1-8938-10956c5ee71a'}); vi = (j.get('data') or {}).get('id') if isinstance(j, dict) else None
o['vendorCreate'] = {'st': st, 'id': vi, 'err': str(j)[:200] if not vi else '', 'stored': rd('vendors', vi) if vi else None}
if vi:
    st2, j2 = api('PATCH', f'/vendors/{vi}', {'credit_term': 'NET 45'}); o['vendorPatch'] = {'st': st2, 'stored': rd('vendors', vi)}
print(json.dumps(o, indent=1)); import os; os.makedirs('s61', exist_ok=True); json.dump(o, open('s61/out.json', 'w'), indent=1)
