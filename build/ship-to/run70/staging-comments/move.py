#!/usr/bin/env python3
"""Move the 16 fixed Ship To tickets to Ready for Production (QA lead 28 Dec 2026: "yes, move all 16 Ship To tickets to Ready for Production"); steps by name, status read before and after."""
import json, subprocess
J = 'https://shopview.atlassian.net/rest/api/3/issue/'
K = [f'SV-{n}' for n in (14833, 14834, 14835, 14836, 14837, 14838, 14839, 14840, 14843, 14844, 14845, 14859, 14861, 14862, 14863, 15020)]
def c(m, p, d=None):
    a = ['curl', '-s', '-m', '40', '-X', m, '-H', 'Accept: application/json', '-H', 'Content-Type: application/json', J + p] + (['-d', json.dumps(d)] if d else [])
    o = subprocess.run(a, capture_output=True, text=True).stdout; return json.loads(o) if o.strip() else {}
st = lambda k: c('GET', k + '?fields=status')['fields']['status']['name']
def go(k, name):
    t = [x['id'] for x in c('GET', k + '/transitions')['transitions'] if x['name'] == name]
    return c('POST', k + '/transitions', {'transition': {'id': t[0]}}) if t else f'no step "{name}"'
for k in K:
    a = st(k); r = []
    if a == 'Merged to Staging': r.append(go(k, 'Testing in Staging'))
    if st(k) == 'TESTING STAGE': r.append(go(k, 'Ready for prod'))
    print(k, a, '->', st(k), [x for x in r if x] or '')
