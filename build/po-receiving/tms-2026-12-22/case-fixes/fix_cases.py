"""PO and Receiving, 22 Dec 2026 (QA lead: "yes fix the 8 cases and PR-S18-26"). Rewrites named cases top to bottom from corrected drafts
(drafts updated first: ALL-DRAFTS + the worker DRAFTS file), keeping each case's "Attached pictures" and "Before files" blocks. Phase A: the
four New PO cases get the missing 'Click "Add"' step (PRD v146 S3-R13 keeps today's New Purchase Order window; the design's New PO shows "Add"
above the parts table). Usage: python3 fix_cases.py KEY [KEY...]  (APPLY=1 writes). Rule 142 photo of run 99 before and after."""
import sys, os, json, re, html
H = os.path.dirname(os.path.abspath(__file__)); P = os.path.abspath(H + '/../..'); REPO = os.path.abspath(P + '/../..')
sys.path.insert(0, REPO + '/build/testing-tools'); sys.path.insert(0, P + '/tms-2026-12-21'); sys.path.insert(0, H)
from tms_client import TMS, case_payload
FIELDS = ('title','template','preconditions','steps','steps_separated','expected','priority','is_deferred','type','automation_status','automation_type','test_layer','refs')
e = lambda s: html.escape(s or '', quote=False)
ALL = json.load(open(P + '/drafts/ALL-DRAFTS-2026-12-21.json')); BY = {c['key']: c for c in ALL}
BM = os.environ.get('BEFORE_MANIFEST')
if BM:
    import before_block as BB
    BB.DATE = os.environ['BEFORE_DATE']; BB.VERSION = os.environ['BEFORE_VERSION']
    BMAN = json.load(open(BM))['cases']; BDIR = os.path.dirname(os.path.abspath(BM)) + '/'
EXTRA = json.load(open(H + '/extra-edits.json')) if os.path.exists(H + '/extra-edits.json') else {}
def render(c):
    pre = '<ul>' + ''.join('<li>%s</li>' % e(p) for p in c['preconditions']) + '</ul>'
    steps = '<ol>' + ''.join('<li>%s</li>' % e(s) for s in c['steps']) + '</ol>'
    exp = ''.join('<p><strong>Step %s:</strong></p><ul>' % b['step'] + ''.join('<li>%s</li>' % e(r) for r in b['results']) + '</ul>' for b in c['expected'])
    exp += '<p></p><p>%s</p>' % e(c['automation'])
    return pre, steps, exp
keys = [a for a in sys.argv[1:]]
t = TMS(log_path=H + '/ops-case-fixes-2026-12-22.jsonl')
run = lambda: {i['case_id']: (i.get('version_no'), i.get('latest_result'), i.get('assignee_id'), i.get('status_id')) for i in t.get_all('/runs/99/items')}
before = run(); plan = {}
for k in keys:
    c = BY[k]; cid = int(c['tms_id']) if c.get('tms_id') else None
    if not cid:
        cid = json.load(open(P + '/tms-2026-12-21/write-result-2026-12-21.json'))
        cid = cid.get(k) or cid.get('cases', {}).get(k); cid = int(cid if not isinstance(cid, dict) else cid.get('id'))
    live = t.case(cid); live = live.get('data', live)
    assert str(live['updated_by']) == '4', (k, 'edited by someone else')
    assert not (before.get(cid) or (0, None))[1], (k, 'has a run result')
    pre, steps, exp = render(c)
    lp = live['preconditions']; m = re.match(r'(?s)<ul>.*?</ul>', lp); assert m, k
    newpre = pre + lp[m.end():]
    if BM and k in BMAN:
        i = newpre.find('<p><strong>Before files</strong>')
        if i >= 0: newpre = newpre[:i]
        h, caps = BB.block(k, BMAN[k]); newpre += '@@BEFORE@@'
        for f, cap in caps: assert os.path.exists(BDIR + f), f
    for old, new in EXTRA.get(k, []):
        assert newpre.count(old) == 1, (k, old[:60]); newpre = newpre.replace(old, new)
    new = {x: live[x] for x in FIELDS if x in live}; new.update(title=c['title'], preconditions=newpre, steps=steps, expected=exp, refs=c.get('refs') or live['refs'])
    plan[k] = (cid, live, new)
    print(k, cid, 'title same' if live['title'] == c['title'] else 'TITLE CHANGES', '| steps', live['steps'].count('<li>'), '->', steps.count('<li>'),
          '| pre changed', live['preconditions'] != newpre)
json.dump({k: v[1] for k, v in plan.items()}, open(H + '/before-copy-%s.json' % '-'.join(keys)[:80], 'w'), indent=1)
if os.environ.get('APPLY') != '1': sys.exit('dry run ok')
res = {}
for k, (cid, live, new) in plan.items():
    if '@@BEFORE@@' in new['preconditions']:
        h, caps = BB.block(k, BMAN[k]); blk = h
        for f, cap in caps:
            with open(BDIR + f, 'rb') as fh:
                r = t.s.post(t.base + '/projects/1/case-images', files={'file': (os.path.basename(f).replace('.png', '') + '-' + k + '-1222.png', fh, 'image/png')}, timeout=180)
            dd = r.json() if r.content else {}; dd = dd.get('data', dd); t.log('upload_case_image', f, r.status_code, str(dd.get('id')))
            assert r.status_code < 300 and dd.get('id'), (f, r.status_code)
            blk += '<p>%s</p><p><img src="/api/v1/attachments/%s" alt="%s" /></p>' % (e(cap), dd['id'], e(os.path.basename(f)))
        new['preconditions'] = new['preconditions'].replace('@@BEFORE@@', blk)
    code, _ = t.update_case(cid, case_payload(**new))
    b = t.case(cid); b = b.get('data', b)
    ok = all(html.unescape(b.get(x) or '') == html.unescape(new.get(x) or '') for x in ('title', 'preconditions', 'steps', 'expected', 'refs')) and \
         all(b.get(x) == live.get(x) for x in FIELDS if x not in ('title', 'preconditions', 'steps', 'expected', 'refs'))
    t.log('verify', cid, code, 'OK' if ok else 'MISMATCH'); res[k] = {'id': cid, 'http': code, 'ok': ok, 'version': b['version_no']}
up = [v['id'] for v in res.values() if v['id'] in before and not before[v['id']][1]]
code, _ = t.call('POST', '/runs/99/items/update-version', {'case_ids': up}); t.log('update_run_item_versions', 99, code, json.dumps(up))
after = run()
changed_outside = {c: (before.get(c), after.get(c)) for c in set(before) | set(after) if before.get(c) != after.get(c) and c not in [v['id'] for v in res.values()]}
res['_rule142'] = {'run99': (len(before), len(after)), 'changed_outside': changed_outside, 'update_version_http': code}
json.dump(res, open(H + '/result-%s.json' % '-'.join(keys)[:80], 'w'), indent=1, default=str); print(json.dumps(res, indent=1, default=str))
