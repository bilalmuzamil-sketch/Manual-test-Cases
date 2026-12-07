"""s54_ibs.py — 7 Dec 2026 (334094, QA lead: "There maybe some customer in Staging with IBS"): find Staging customers flagged IBS, and the IBS state (read-only).
organization, through the app's own customer/vendor lists (the QA lead's session; cookies in /tmp only). Shapes: customer with a BLANK term; customer stored "NET 30";
vendor stored "NET 45" / blank; COD customer still holding a limit > 0; Credit Hold customer with a limit > 0; blank-term customer with a limit. Writes s07/shapes.json."""
import json, subprocess, os, collections
c = json.load(open('/tmp/qa-cookies/staging-full.json')); ck = '; '.join(f'{k}={v}' for k, v in c.items()); LOC = 'b3c8c820-f815-4cf1-8938-10956c5ee71a'
def g(u):
    h = ['-H', 'Accept: application/json', '-H', 'Cookie: ' + ck, '-H', 'Origin: https://app.staging.shopview.com', '-H', 'x-location-id: ' + LOC]
    s = subprocess.run(['curl', '-g', '-s', '--max-time', '90'] + h + ['https://api.staging.shopview.com' + u], capture_output=True, text=True).stdout
    try: return json.loads(s)
    except Exception: return {'raw': s[:200]}
rows = []; page = 1
while page < 80:
    d = g(f'/api/customers?pagination[page]={page}&pagination[rowsPerPage]=200')
    data = d.get('data', {}); col = data.get('customers') or data.get('collection') or (data if isinstance(data, list) else [])
    if not col: break
    rows += col; page += 1
    if len(col) < 200: break
ib = [r for r in rows if r.get('ibs') not in (None, False, 0, '', '0')]
out = {'n': len(rows), 'ibsValues': dict(collections.Counter(repr(r.get('ibs')) for r in rows).most_common(8)), 'ibsCustomers': [{'id': r['id'], 'name': r.get('name'), 'ibs': r.get('ibs'), 'term': r.get('credit_term'), 'created': r.get('created_at')} for r in ib][:40], 'ibsCount': len(ib)}
out['ibsSettings'] = g('/api/ibs/settings'); out['ibsMappings'] = g('/api/ibs/settings/workplace-mappings'); out['ibsLocation'] = g('/api/ibs/settings/workplace-location')
import os; os.makedirs('s54', exist_ok=True); json.dump(out, open('s54/out.json', 'w'), indent=1)
print(json.dumps({k: v for k, v in out.items() if k != 'ibsCustomers'})[:1500]); print(json.dumps(out['ibsCustomers'][:15])[:2000])
