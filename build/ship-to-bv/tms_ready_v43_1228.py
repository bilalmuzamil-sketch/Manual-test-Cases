#!/usr/bin/env python3
"""28 Dec 2026: the 24 new Ship To tests (requirements v43) walked on the QA site. Writes ONLY the ending (last-checked line and mark).
Without --apply it shows. --apply needs the QA lead's yes (README item 21) AND the ids in SHIP_TO_ENDING_APPROVED (tms_client.py), added after that yes."""
import sys, json, html; sys.path.insert(0, 'build/bill-to-bv/tms')
from tms_client import TMS, no_ending
LATE = [10005727, 10005729, 10005730, 10005731, 10005732, 10005733, 10005735, 10005746, 10005858, 10005859, 10005860, 10005861, 10005866, 10005867, 10005870, 10005936]  # set-up reworded 28 Dec, looked at again on 86f0bef
IDS = list(range(10008370, 10008394)) + LATE
end = lambda i: '<p></p><p>Last checked against build v26.52.3-%s (QA site sv13755) on 12/28/2026.</p><p>AUTOMATION: READY</p>' % ('86f0bef' if i in LATE + [10008391] else 'bf6f0e9')
t = TMS(); keep = {}; out = sys.argv[1]; apply = '--apply' in sys.argv
for i in IDS:
    c = t.case(i); assert c['created_by'] == 4 and c['automation_status'] != 3, i
    new = no_ending(c['expected']) + end(i); keep[i] = {'old': c, 'new': new}
    if not apply: print(i, 'version', c['version_no'], html.unescape(c['expected'])[-78:]); continue
    json.dump(keep, open(out, 'w')); t.update_case(i, {'expected': new}); z = t.case(i)
    ok = html.unescape(z['expected']) == html.unescape(new) and all(z[k] == c[k] for k in ('title', 'preconditions', 'steps', 'refs', 'section_id'))
    print(i, 'written and read back' if ok else 'READ BACK DIFFERS', z['version_no'])
if apply: print('run 70', t.call('POST', '/runs/70/items/update-version', {'case_ids': IDS})[0])
