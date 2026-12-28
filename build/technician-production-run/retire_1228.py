#!/usr/bin/env python3
"""retire_1228.py — 28 Dec 2026, QA lead "2. A ... 4. A" (W86): 10008402, 10008151 and 10008152 retired the way 10005708 (run 70) and 10008098 (run 90) were: a Skipped result with the reason in run 90, so nothing already recorded is lost, and "AUTOMATION: HOLD - retired ..." in the test. 10008151 and 10008152 were already taken out of the library on 28 Dec 16:42 UTC (deleted, can be restored), so only their run rows are set.
  python3 retire_1228.py | --apply"""
import html, json, os, re, sys
from edit_1228 import c, case, esc, H, O; import case_edit_guard; sys.path.insert(0, H + '/../testing-tools'); import tms_prefix_sweep as t
GO = '--apply' in sys.argv; SW = 'the report no longer has an on/off switch; it goes live for every shop with the release'; Y = {'10008402': 'ShopView does not allow to delete a technician who has clocked hours, so this set-up cannot be made', '10008151': SW, '10008152': SW}
IT = {str(x['case_id']): x for x in t.items(90)}
for i, why in Y.items():
    d, it = case(i), IT[i]; assert d['created_by'] not in (1, 2) and d['automation_status'] != 3; txt = f"Retired (Skipped) on the QA lead's decision, 28 Dec 2026: {why}."; print(i, 'row', it['id'], 'status', it['current_status'], 'taken out of the library' if d['deleted_at'] else 'in the library', '|', txt)
    if not d['deleted_at']: new = re.sub(r'<p>AUTOMATION: [^<]*</p>\s*$', lambda m: f'<p>AUTOMATION: HOLD - retired on 12/28/2026 (QA lead): {esc(why)}</p>', d['expected']); assert new != d['expected'] and new.count('AUTOMATION:') == 1; print('   last line:', new[-190:])
    if not GO: continue
    if not d['deleted_at'] and 'retired on' not in d['expected']:
        case_edit_guard.require(i, 'retire'); json.dump({k: d.get(k) for k in ('id', 'title', 'section_id', 'preconditions', 'steps', 'expected', 'version_no')}, open(f'{O}/{i}-before.json', 'w'), indent=1)
        c('PATCH', f'/cases/{i}', {'expected': new}); c('POST', '/runs/90/items/update-version', {'case_ids': [int(i)]}); z = case(i); print('   read back', html.unescape(z['expected']) == html.unescape(new) and z['steps'] == d['steps'] and z['title'] == d['title'], 'v', d['version_no'], '->', z['version_no'])
    if it['current_status'] != 6: r = c('POST', f"/run-items/{it['id']}/results", {'status': 6, 'comment': txt}); r = r.get('data', r); print('   Skipped result', r.get('id'), json.dumps(r)[:160] if not r.get('id') else '')
