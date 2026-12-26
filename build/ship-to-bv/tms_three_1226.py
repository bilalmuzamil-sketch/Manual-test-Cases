#!/usr/bin/env python3
"""26 Dec 2026, QA lead: "Yes, make the three corrections and mark them ready" (C10008131, C10008141, C10008142), the words shown to him, plus the ending.
Left out: "Two red messages may show" in C10008142, because staging's newer version v26.52.3-6122ad8 no longer shows them (joined twice).
Run with SHIPTO_WRONG naming the three tests. --apply writes, else shows."""
import sys, json, html; sys.path.insert(0, 'build/bill-to-bv/tms')
from tms_client import TMS, no_ending
Q = '&#34;'
END = '<p></p><p>Last checked against build v26.52.3-6122ad8 (staging) on 12/26/2026.</p><p>AUTOMATION: READY</p>'
E = {10008131: [('preconditions', f'Have two taxes created for this test: {Q}ST-SM-5 HST{Q}', f'Have two taxes created for this test, each with Tax Labor, Tax Parts and Tax Shop Supplies all on: {Q}ST-SM-5 HST{Q}')],
     10008141: [('preconditions', f'(on the QA site sv13430 it is listed as {Q}Bowline Energy Services{Q})', f'(on staging it is listed as {Q}Gennadiy&#039;s Mobile Truck Repair{Q}, on the QA site sv13430 as {Q}Bowline Energy Services{Q}; a customer simply named {Q}Counter Sale{Q} is not it)')],
     10008142: [('steps', f'from the customer page of {Q}ST-SM-16 Shop{Q} (Assets tab, then the asset&#039;s row)', f'from the customer page of {Q}ST-SM-16 Shop{Q} (reload the page, Assets tab, then the asset&#039;s row)')]}
t = TMS(); keep = {}; bad = 0
for i, L in E.items():
    c = t.case(i); assert c['created_by'] == 4 and c['automation_status'] != 3; p = {}
    for f, old, new in L:
        v = p.get(f, c[f]); n = v.count(old)
        if n != 1: print(i, f, 'found', n, [v[max(0, k - 60):k + 160] for k in [v.find(old.split(Q)[1])]]); bad = 1; continue
        p[f] = v.replace(old, new)
    p['expected'] = no_ending(c['expected']) + END; keep[i] = {'old': c, 'new': p}; print(i, 'version', c['version_no'], 'changed', c['updated_at'], 'fields', list(p))
if bad or '--apply' not in sys.argv: sys.exit(bad)
json.dump(keep, open(sys.argv[1], 'w'))
for i, k in keep.items():
    t.update_case(i, k['new']); z = t.case(i); u = html.unescape
    ok = all(u(z[f]) == u(k['new'].get(f, k['old'][f])) for f in ('title', 'preconditions', 'steps', 'expected')); print(i, 'written and read back' if ok else 'READ BACK DIFFERS', z['version_no'])
print('run 70', t.call('POST', '/runs/70/items/update-version', {'case_ids': list(E)})[0])
