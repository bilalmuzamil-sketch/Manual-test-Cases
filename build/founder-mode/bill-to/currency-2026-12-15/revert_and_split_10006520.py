"""Bill To 15 Dec 2026 (QA lead): 10006520 was Passed by the other session (run 62, result 99531, case version 4), so my v35 change is reverted to
v4 exactly and the change goes into a separate new case. Dry run by default (writes authoring/proposals.json); APPLY=1 writes. Rule 142 snapshots outside."""
import json, os, sys
sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools')
from tms_client import TMS, case_payload
FIELDS = ('title','template','preconditions','steps','steps_separated','expected','priority','is_deferred','type','automation_status','automation_type','test_layer','refs')
v4 = {str(c['id']): c for c in json.load(open('tms-live-2026-12-15.json'))}['10006520']   # read 16:50Z, version 4, before my write
assert str(v4['version_no']) == '4', v4['version_no']
t = TMS(log_path='ops-v35-2026-12-15.jsonl')
cur = t.case(10006520); cur = cur.get('data', cur)   # version 5 (my change)
assert str(cur['version_no']) == '5', cur['version_no']
# the separate case = my v5 content with its own records, title, check line and automation line
new = {k: cur[k] for k in FIELDS}
for a, b in (('BT-S16-12', 'BT-S16-15'),):
    for k in ('preconditions', 'steps', 'expected'): new[k] = new[k].replace(a, b)
new['title'] = 'A card reader deposit refunded after the Bill To changed emails only the shop'
old_tail = '<p>Last checked against build v26.50.1-896bd82 (customer portal branch SV-12318, 6b96c21) on 12/15/2026.</p><p>AUTOMATION: HOLD - step 6 needs a real mailbox; steps 1 to 5 are automated in 15-customer-portal.spec.ts</p>'
assert new['expected'].count(old_tail) == 1
new['expected'] = new['expected'].replace(old_tail, '<p>Not yet checked against a build.</p><p>AUTOMATION: HOLD - step 6 needs a real mailbox</p>')
new['refs'] = 'SV-12318 (S16-E1 S16-E2)'
P = json.load(open('../authoring/proposals.json'))
P.pop('10006520', None); P['NEW-S16-E1-card-reader'] = {'fields': {k: new[k] for k in ('title','preconditions','steps','expected')}}
json.dump(P, open('../authoring/proposals.json', 'w'), indent=1)
res = {}
if os.environ.get('APPLY') == '1':
    code, _ = t.update_case(10006520, case_payload(**{k: v4[k] for k in FIELDS})); back = t.case(10006520); back = back.get('data', back)
    res['revert'] = {'http': code, 'version_after': back['version_no'], 'same_as_v4': {k: back.get(k) == v4.get(k) for k in FIELDS}}
    code, d = t.create_case(10000040, case_payload(**new)); cid = (d.get('data', d) or {}).get('id')
    res['create'] = {'http': code, 'id': cid, 'verify_bad': t.verify_case(cid, {k: new[k] for k in ('title','preconditions','steps','expected','refs')})}
    items = {i['case_id'] for i in t.get_all('/runs/62/items')}
    if cid not in items:
        code, _ = t.call('POST', '/runs/62/items', {'selection': {'mode': 'ids', 'case_ids': [cid]}}); t.log('add_run_items', 62, code, json.dumps([cid])); res['run_add'] = code
    res['in_run'] = cid in {i['case_id'] for i in t.get_all('/runs/62/items')}
    json.dump(res, open('revert-split-result-2026-12-15.json', 'w'), indent=1, default=str)
print(json.dumps(res, indent=1, default=str) if res else 'dry run ok: ' + str(list(P)))
