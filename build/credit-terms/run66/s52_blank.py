"""s52_blank.py — 7 Dec 2026 (QA lead: "You make them blank, never stay blocked on anyone"): make blank-term customers/vendors on STAGING through the Public API.
1) count existing vendors whose credit_term is blank/null (Public API, all pages); 2) create customers/vendors with credit_term "", null, " ", and PATCH existing ones,
reading each back from the Public API. Key in /tmp/stg-openapi/key (never printed). Writes s52/out.json."""
import json, subprocess, time
K = open('/tmp/stg-openapi/key').read().strip(); B = 'https://api.staging.shopview.com/api/v1'
def api(m, p, body=None):
    a = ['curl', '-s', '-m', '60', '-X', m, '-H', 'Authorization: Bearer ' + K, '-H', 'Accept: application/json', '-w', '\n%{http_code}']
    if body is not None: a += ['-H', 'Content-Type: application/json', '--data', json.dumps(body)]
    r = subprocess.run(a + [B + p], capture_output=True, text=True).stdout; t, _, st = r.rpartition('\n')
    try: j = json.loads(t)
    except Exception: j = t[:300]
    return int(st or 0), j
o = {}; T = str(int(time.time()) % 10000)
# 1) vendors
vb, n, page = [], 0, 1
while page < 200:
    st, j = api('GET', f'/vendors?page={page}&per_page=100')
    rows = (j.get('data') if isinstance(j, dict) else None) or []
    if isinstance(rows, dict): rows = rows.get('items') or rows.get('data') or []
    if not rows: break
    for v in rows:
        n += 1
        if not (v.get('credit_term') or '').strip(): vb.append([v.get('id'), v.get('name'), repr(v.get('credit_term'))])
    page += 1
o['vendors'] = {'n': n, 'blank': len(vb), 'sample': vb[:8], 'firstKeys': list(rows[0].keys())[:30] if rows else None}
# 2) customers + vendors created/patched with blank-ish terms
def term(kind, i):
    st, j = api('GET', f'/{kind}/{i}'); d = j.get('data', j) if isinstance(j, dict) else {}
    return repr(d.get('credit_term')) if isinstance(d, dict) else str(j)[:120]
for kind, base in (('customers', {'name': f'ZZ CT Blank C {T}'}), ('vendors', {'name': f'ZZ CT Blank V {T}'})):
    for tag, val in (('empty', ''), ('null', None), ('space', ' ')):
        body = dict(base, name=base['name'] + ' ' + tag, credit_term=val)
        st, j = api('POST', f'/{kind}', body); d = j.get('data', j) if isinstance(j, dict) else {}; i = d.get('id') if isinstance(d, dict) else None
        r = {'create': st, 'id': i, 'stored': term(kind, i) if i else str(j)[:200]}
        if i:
            st2, j2 = api('PATCH', f'/{kind}/{i}', {'credit_term': 'Net 30'}); st3, j3 = api('PATCH', f'/{kind}/{i}', {'credit_term': val})
            r.update({'patchBack': [st2, st3], 'storedAfterPatch': term(kind, i), 'patchErr': str(j3)[:200] if st3 >= 300 else None})
        o[f'{kind}_{tag}'] = r
json.dump(o, open('s52/out.json', 'w'), indent=1); print(json.dumps(o)[:3500])
