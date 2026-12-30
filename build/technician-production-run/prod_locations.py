#!/usr/bin/env python3
"""prod_locations.py [look|make N] — PRODUCTION, only my own throwaway organization ("ZZ CT PreRelease Org"): how many locations the app gives its administrator (list cut at 100). `make 102` adds locations named ZZAUTOTEST Location NNN up to that number. Secrets stay in /tmp/shopview."""
import json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
S = json.load(open('/tmp/shopview/prod-neworg.json')); JAR = '/tmp/shopview/prod-neworg.jar'; API = 'https://api.shopview.com'
def c(path, body=None):
    a = ['curl', '-s', '-m', '40', '-b', JAR, '-c', JAR, '-w', '\n%{http_code}', '-H', 'Accept: application/json', '-H', 'Content-Type: application/json']
    if body is not None: a += ['--data', json.dumps(body)]
    t, _, code = subprocess.run(a + [API + path], capture_output=True, text=True).stdout.rpartition('\n')
    try: return int(code), json.loads(t)
    except Exception: return int(code or 0), t[:200]
st, j = c('/api/login', {'username': S['email'], 'password': S['password']}); assert st == 200, (st, str(j)[:200])
def coll(j): d = j.get('data') if isinstance(j, dict) else j; return d if isinstance(d, list) else (d or {}).get('collection') or (d or {}).get('workplaces') or []
def everything():
    L = {}
    for i in range(1, 6):
        x = coll(c(f'/api/workplaces?pagination%5Bpage%5D={i}&pagination%5BrowsPerPage%5D=100')[1]); L.update({w['id']: w for w in x})
        if len(x) < 100: break
    return L
L = everything(); mine = coll(c('/api/staff/my-workplaces')[1]); print('organization', S['company'], '| all', len(L), '| list of the administrator', len(mine))
if len(sys.argv) > 2 and sys.argv[1] == 'make':
    N = int(sys.argv[2]); tax = coll(c('/api/taxes?pagination%5Bpage%5D=1&pagination%5BrowsPerPage%5D=20')[1]); tid = tax[0]['id'] if tax else None
    def one(k):
        n = f'{k:03d}'; b = {'name': f'ZZAUTOTEST Location {n}', 'address_1': '1 Test Street', 'stateOrProvince': 'British Columbia', 'state_or_province': 'British Columbia', 'postalCode': 'V1Y 9T1', 'postal_code': 'V1Y 9T1', 'city': 'Kelowna', 'telephone': '(250) 555 - 0100', 'color': '#2276DA', 'tax': {'id': tid, 'isEnabledLabor': False, 'isEnabledParts': False, 'isEnabledShopSupplies': False}, 'timezone': 'America/Los_Angeles', 'countryCode': 'CA', 'country_code': 'CA', 'shopId': 'Z' + n, 'shop_id': 'Z' + n, 'shopSuppliesCharge': '0', 'minShopSuppliesCharge': '0', 'remitToType': 1, 'salesTaxRoundingMode': 'line_by_line', 'logoSource': 'organization'}
        r = c('/api/workplaces/create', b); return n, r[0], '' if r[0] < 300 else str(r[1])[:300]
    first = one(len(L) + 1); print(first)
    if first[1] < 300:
        with ThreadPoolExecutor(4) as p: R = list(p.map(one, range(len(L) + 2, N + 1)))
        print('made', 1 + sum(r[1] < 300 for r in R), 'not made', [r for r in R if r[1] > 299][:3])
    L = everything(); mine = coll(c('/api/staff/my-workplaces')[1]); have = {w['id'] for w in mine}; print('all', len(L), '| list of the administrator', len(mine), '| missing', [(w['name'], i) for i, w in L.items() if i not in have])
