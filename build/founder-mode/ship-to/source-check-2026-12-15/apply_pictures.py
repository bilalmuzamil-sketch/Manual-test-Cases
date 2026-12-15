"""Ship To V1 source check, 15 Dec 2026: replace the outdated tax-this-customer design picture on 4 cases.
Design 1796968864-d309 redrew the board: picking "This customer" now shows "Tax changed back to your usual tax." (PRD v26 S9-R5).
Only the preconditions field changes: the picture swaps, and the note that the picture shows the earlier toast goes (10005707, 10005846).
Dry run by default; APPLY=1 writes (needs the QA lead's permission; Rule 142 snapshots before and after)."""
import json, os, sys, re, html
sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools')
from tms_client import TMS, case_payload
HERE = os.path.dirname(os.path.abspath(__file__))
APPLY = os.environ.get('APPLY') == '1'
NEWPIC = os.path.join(HERE, '..', 'design-2026-12-15', 'st-p05-tax-this-customer-1-new-2026-12-15.png')
NEWNAME = 'st-p05-tax-this-customer-1-new-2026-12-15.png'
OLDBLOCK = '<p>st-p05-tax-this-customer-1-new.png</p><p><img src="/api/v1/attachments/6284" alt="st-p05-tax-this-customer-1-new.png" /></p>'
EDITS = {
 10005707: [('<li>The attached picture st-p05-tax-this-customer-1-new.png still shows the earlier toast &#34;Tax changed to GST (5%).&#34;; this test expects the toast named in Step 3.</li>', '')],
 10005846: [('<li>Open the attached picture st-p05-tax-this-customer-1-new.png at 100% zoom beside the screen; it still shows the earlier toast words &#34;Tax changed to GST (5%).&#34;, so compare the toast&#039;s look with it and its words with Step 3.</li>',
             '<li>Open the attached picture ' + NEWNAME + ' at 100% zoom beside the screen and compare the toast with it.</li>')],
 10005647: [], 10005702: [],
}
live = {c['id']: c for c in json.load(open(os.path.join(HERE, 'tms-live-2026-12-15.json')))}
t = TMS(log_path=os.path.join(HERE, 'ops-2026-12-15.jsonl'))
def proposed(c, att_id):
    pre = c['preconditions']
    for a, b in EDITS[c['id']]:
        assert pre.count(a) == 1, (c['id'], 'edit text not found once'); pre = pre.replace(a, b)
    assert pre.count(OLDBLOCK) == 1, (c['id'], 'picture block not found once')
    return pre.replace(OLDBLOCK, f'<p>{NEWNAME}</p><p><img src="/api/v1/attachments/{att_id}" alt="{NEWNAME}" /></p>')
# 1. nothing changed since the 15 Dec read; ours; not automated
stop = []
for cid in EDITS:
    g = t.case(cid); g = g.get('data', g)
    if (g['version_no'], g['updated_by'], g['updated_at']) != (live[cid]['version_no'], live[cid]['updated_by'], live[cid]['updated_at']) or g['automation_status'] == 3 or g['created_by'] != 4:
        stop.append(cid)
if stop: sys.exit(f'STOP: changed since the 15 Dec read, automated or not ours: {stop}')
drafts = {}
for cid in EDITS:
    c = live[cid]; drafts[str(cid)] = {'fields': {'title': c['title'], 'preconditions': proposed(c, 'NEW'), 'steps': c['steps'], 'expected': c['expected']}}
json.dump(drafts, open(os.path.join(HERE, 'authoring', 'proposals.json'), 'w'), indent=1)
print('drafts written for', list(EDITS))
if not APPLY: sys.exit('dry run: nothing written')
with open(NEWPIC, 'rb') as fh:
    rr = t.s.post(t.base + '/projects/1/case-images', files={'file': (NEWNAME, fh, 'image/png')}, timeout=120)
d = rr.json() if rr.content else {}; d = d.get('data', d); t.log('upload_case_image', NEWNAME, rr.status_code, str(d.get('id')))
if rr.status_code >= 300 or not d.get('id'): sys.exit(f'upload failed {rr.status_code} {rr.text[:300]}')
att = d['id']; res = {'attachment': att, 'cases': {}}
for cid in EDITS:
    c = live[cid]; pre = proposed(c, att)
    pay = case_payload(**{k: c[k] for k in ('title','template','preconditions','steps','steps_separated','expected','priority','is_deferred','type','automation_status','automation_type','test_layer','refs')})
    pay['preconditions'] = pre
    code, _ = t.update_case(cid, pay)
    g = t.case(cid); g = g.get('data', g)
    diff = [f for f in ('title','steps','expected','refs') if (g.get(f) or '') != (c.get(f) or '')] + ([] if NEWNAME in g['preconditions'] and 'attachments/6284' not in g['preconditions'] else ['preconditions'])
    t.log('verify', cid, code, 'OK' if not diff else 'MISMATCH ' + ','.join(diff)); res['cases'][cid] = {'code': code, 'diff': diff, 'version': g['version_no']}
    print(cid, code, diff or 'OK', 'v', g['version_no'])
json.dump(res, open(os.path.join(HERE, 'apply-result-2026-12-15.json'), 'w'), indent=1)
