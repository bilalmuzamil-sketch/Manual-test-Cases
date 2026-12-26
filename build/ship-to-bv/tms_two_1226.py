#!/usr/bin/env python3
"""26 Dec 2026, QA lead: "Yes, save both and mark C10008139 ready": the words he approved in the running session, unchanged (its build/ship-to/run70/edit_two_1226.py).
C10006551 step 6 (its own ending stays) and C10008139 step 9 plus the ending. Run with SHIPTO_WRONG naming both. --apply writes, else shows."""
import sys, json, html; sys.path.insert(0, 'build/bill-to-bv/tms')
from tms_client import TMS, no_ending
END = '<p></p><p>Last checked against build v26.52.3-96e24f7 (staging) on 12/26/2026.</p><p>AUTOMATION: READY</p>'
E = {10006551: ('steps', 'pick &#34;Cash&#34; in Payment Method and click &#34;Make Payment&#34; (closing that window with its X removes the invoice).', 'close it with its X: this invoice is $0.00 and already Paid, so there is nothing to pay and the invoice stays.'),
     10008139: ('expected', 'A red error message shows, saying the address was not found or is already gone; the click is never answered with nothing.', 'A red error message shows (&#34;Error creating/updating customer&#34;); the click is never answered with nothing.')}
t = TMS(); keep = {}
for i, (f, old, new) in E.items():
    c = t.case(i); assert c['created_by'] == 4 and c['automation_status'] != 3 and c[f].count(old) == 1, i; v = c[f].replace(old, new)
    if i == 10008139: v = no_ending(v) + END
    keep[i] = {'old': c, 'new': {f: v}}; print(i, 'version', c['version_no'], 'found once')
if '--apply' not in sys.argv: sys.exit()
json.dump(keep, open(sys.argv[1], 'w'))
for i, k in keep.items():
    t.update_case(i, k['new']); z = t.case(i); u = html.unescape
    print(i, 'written and read back' if all(u(z[f]) == u(k['new'].get(f, k['old'][f])) for f in ('title', 'preconditions', 'steps', 'expected')) else 'READ BACK DIFFERS', z['version_no'])
print('run 70', t.call('POST', '/runs/70/items/update-version', {'case_ids': list(E)})[0])
