"""s07_shapes.py — 7 Dec 2026, run 66 on STAGING (read-only): find the old-data shapes the 14 'before the release' tests need, in Staging Heavy Duty - 9919's
organization, through the app's own customer/vendor lists (the QA lead's session; cookies in /tmp only). Shapes: customer with a BLANK term; customer stored "NET 30";
vendor stored "NET 45" / blank; COD customer still holding a limit > 0; Credit Hold customer with a limit > 0; blank-term customer with a limit. Writes s07/shapes.json."""
import json, subprocess, os, collections
c = json.load(open('/tmp/qa-cookies/staging-full.json')); ck = '; '.join(f'{k}={v}' for k, v in c.items()); LOC = 'b3c8c820-f815-4cf1-8938-10956c5ee71a'
def g(u):
    h = ['-H', 'Accept: application/json', '-H', 'Cookie: ' + ck, '-H', 'Origin: https://app.staging.shopview.com', '-H', 'x-location-id: ' + LOC]
    s = subprocess.run(['curl', '-g', '-s', '--max-time', '90'] + h + ['https://api.staging.shopview.com' + u], capture_output=True, text=True).stdout
    try: return json.loads(s)
    except Exception: return {'raw': s[:200]}
out = {'customers': {}, 'vendors': {}}
for kind in ('customers', 'vendors'):
    rows = []; page = 1
    while page < 80:
        d = g(f'/api/{kind}?pagination[page]={page}&pagination[rowsPerPage]=200')
        data = d.get('data', {}); col = data.get(kind) or data.get('collection') or (data if isinstance(data, list) else [])
        if page == 1: out[kind]['keys'] = list(col[0].keys())[:60] if col else str(d)[:300]
        if not col: break
        rows += col; page += 1
        if len(col) < 200: break
    terms = collections.Counter(repr(r.get('credit_term')) for r in rows)
    out[kind]['n'] = len(rows); out[kind]['terms'] = dict(terms.most_common(40))
    def ex(f): return [{'id': r.get('id'), 'name': r.get('name') or r.get('company_name'), 'term': r.get('credit_term'), 'limit': r.get('credit_limit'), 'created': r.get('created_at')} for r in rows if f(r)][:8]
    out[kind]['blank'] = ex(lambda r: r.get('credit_term') in (None, ''))
    out[kind]['NET30caps'] = ex(lambda r: r.get('credit_term') == 'NET 30')
    out[kind]['NET45caps'] = ex(lambda r: r.get('credit_term') == 'NET 45')
    out[kind]['odd'] = ex(lambda r: r.get('credit_term') not in (None, '') and r.get('credit_term') not in ('COD', 'Due on Receipt', 'Net 7', 'Net 15', 'Net 20', 'Net 30', 'Net 45', 'Net 50', 'Net 60', 'Net 90', 'Net 120', 'Credit Hold'))
    out[kind]['cod_with_limit'] = ex(lambda r: r.get('credit_term') == 'COD' and (r.get('credit_limit') or 0) > 0)
    out[kind]['hold_with_limit'] = ex(lambda r: r.get('credit_term') == 'Credit Hold' and (r.get('credit_limit') or 0) > 0)
    out[kind]['blank_with_limit'] = ex(lambda r: r.get('credit_term') in (None, '') and (r.get('credit_limit') or 0) > 0)
os.makedirs('s07', exist_ok=True); json.dump(out, open('s07/shapes.json', 'w'), indent=1)
print(json.dumps({k: {kk: (vv if kk in ('n', 'keys') else (len(vv) if isinstance(vv, list) else vv)) for kk, vv in v.items()} for k, v in out.items()})[:3000])
