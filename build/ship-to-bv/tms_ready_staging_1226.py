#!/usr/bin/env python3
"""26 Dec 2026, QA lead's order: the new Ship To tests of folder 10000265 checked on staging. Writes ONLY the ending (last-checked line and mark)
of the eleven that were walked as written; tms_client.py refuses any other change there. --apply writes, else shows."""
import sys, re, json, html; sys.path.insert(0, 'build/bill-to-bv/tms')
from tms_client import TMS, no_ending
IDS = [10008132, 10008133, 10008134, 10008135, 10008136, 10008137, 10008138, 10008140, 10008143, 10008144, 10008145]
if '--qb' in sys.argv: IDS = [10008129] if '--129' in sys.argv else [10008127, 10008128, 10008130]  # QuickBooks step read on the running session's pictures of the same day and build
END = '<p></p><p>Last checked against build v26.52.3-96e24f7 (staging) on 12/26/2026.</p><p>AUTOMATION: READY</p>'
t = TMS(); keep = {}; out = sys.argv[1]
for i in IDS:
    c = t.case(i); assert c['created_by'] == 4 and c['automation_status'] != 3 and c['section_id'] == 10000265, i
    new = no_ending(c['expected']) + END; keep[i] = {'old': c, 'new': new}
    if '--apply' not in sys.argv: print(i, repr(c['expected'][-130:]), '->', repr(new[-150:])); continue
    json.dump(keep, open(out, 'w')); t.update_case(i, {'expected': new}); z = t.case(i)
    ok = html.unescape(z['expected']) == html.unescape(new) and all(z[k] == c[k] for k in ('title', 'preconditions', 'steps', 'refs', 'section_id'))
    print(i, 'written and read back' if ok else 'READ BACK DIFFERS', z['version_no'])
if '--apply' in sys.argv: print('run 70', t.call('POST', '/runs/70/items/update-version', {'case_ids': IDS})[0])
