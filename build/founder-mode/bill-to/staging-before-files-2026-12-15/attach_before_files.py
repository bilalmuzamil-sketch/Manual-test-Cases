"""Bill To, 15 Dec 2026 (QA lead: "Attach to the 3"): add the before files (taken on staging 9 Dec 2026, before the Bill To release
reached staging; copied from branch claude/build-verification-setup-aieu36, build/bill-to-bv/staging-before, commit 10c66c008) at the
END of the Preconditions of C10005354, C10000860, C10005193. Nothing else in the cases changes. APPLY=1 writes."""
import sys, os, json, csv, html
sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools')
from tms_client import TMS, case_payload
FIELDS = ('title','template','preconditions','steps','steps_separated','expected','priority','is_deferred','type','automation_status','automation_type','test_layer','refs')
e = lambda s: html.escape(s, quote=False)
t = TMS(log_path='ops-before-files-2026-12-15.jsonl')
PICS = {10005354: ['BT-REG-13-purchase-order-email-window-before.png', 'BT-REG-13-statement-email-window-before.png', 'BT-REG-13-reminder-email-window-before.png']}
CSVF = 'BT-S19-2-before-03-03-2022.csv'
rows = list(csv.reader(open(CSVF, newline='')))
table = '<table><tbody>' + ''.join('<tr>' + ''.join(('<th>%s</th>' if i == 0 else '<td>%s</td>') % e(c) for c in r) + '</tr>' for i, r in enumerate(rows)) + '</tbody></table>'
HEAD = '<p><strong>Before files</strong> (taken on staging on 12/9/2026, before the Bill To release reached staging):</p>'
cur = {}
for cid in (10005354, 10000860, 10005193):
    c = t.case(cid); c = c.get('data', c); cur[cid] = c
    assert 'Before files</strong>' not in c['preconditions'] and '<img' not in c['preconditions'], cid
json.dump(cur, open('before-copy-3-cases-2026-12-15.json', 'w'), indent=1)
items = {i['case_id']: i for i in t.get_all('/runs/62/items')}
print({cid: (cur[cid]['version_no'], items.get(cid, {}).get('latest_result')) for cid in cur})
if os.environ.get('APPLY') != '1': sys.exit('dry run ok')
res = {'pics': {}, 'cases': {}}
for p in PICS[10005354]:
    with open(p, 'rb') as fh:
        r = t.s.post(t.base + '/projects/1/case-images', files={'file': (p, fh, 'image/png')}, timeout=120)
    d = r.json() if r.content else {}; d = d.get('data', d); t.log('upload_case_image', p, r.status_code, str(d.get('id')))
    assert r.status_code < 300 and d.get('id'), (p, r.status_code, r.text[:200]); res['pics'][p] = d['id']
blocks = {10005354: HEAD + ''.join('<p>%s</p><p><img src="/api/v1/attachments/%s" alt="%s" /></p>' % (e(p), res['pics'][p], e(p)) for p in PICS[10005354]),
          10000860: HEAD + '<p>%s (the before file):</p>' % e(CSVF) + table,
          10005193: HEAD + '<p>%s (the before file; compare only its heading row, the first row below):</p>' % e(CSVF) + table}
for cid, blk in blocks.items():
    new = {k: cur[cid][k] for k in FIELDS if k in cur[cid]}
    new['preconditions'] = cur[cid]['preconditions'] + blk
    code, _ = t.update_case(cid, case_payload(**new))
    b = t.case(cid); b = b.get('data', b)
    same = {k: b.get(k) == cur[cid].get(k) for k in FIELDS if k != 'preconditions'}
    added = html.unescape(b['preconditions']).startswith(html.unescape(cur[cid]['preconditions'])) and 'Before files' in b['preconditions']
    t.log('verify', cid, code, 'OK' if all(same.values()) and added else 'MISMATCH')
    res['cases'][cid] = {'http': code, 'version': b['version_no'], 'others_unchanged': all(same.values()), 'block_added': added, 'imgs': b['preconditions'].count('<img')}
up = [cid for cid in blocks if not items[cid].get('latest_result')]
code, _ = t.call('POST', '/runs/62/items/update-version', {'case_ids': up}); t.log('update_run_item_versions', 62, code, json.dumps(up))
after = {i['case_id']: i['version_no'] for i in t.get_all('/runs/62/items') if i['case_id'] in blocks}
res['run62'] = {'update_version_http': code, 'versions': after}
json.dump(res, open('attach-result-2026-12-15.json', 'w'), indent=1); print(json.dumps(res, indent=1))
