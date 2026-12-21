"""PO and Receiving, 21 Dec 2026 (QA lead: "yes attach the pictures"): add the staging "before" pictures (taken 21 Dec 2026 on staging
v26.50.3-f7114a1, before the feature reached staging; build/po-receiving/staging-before-2026-12-21) at the END of the Preconditions of each
DONE case in "PO and Receiving > To be Run On Staging". BLOCKED cases and the picture-less note-only case are left alone (reported to the
QA lead). Nothing else in the cases changes. Rule 142: photo of run 99 + tree before and after. APPLY=1 writes."""
import sys, os, json, re, html
ROOT = '/home/user/Manual-test-Cases'
sys.path.insert(0, ROOT + '/build/testing-tools')
from tms_client import TMS, case_payload
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
PICS = ROOT + '/build/po-receiving/staging-before-2026-12-21/'
FIELDS = ('title','template','preconditions','steps','steps_separated','expected','priority','is_deferred','type','automation_status','automation_type','test_layer','refs')
e = lambda s: html.escape(str(s), quote=False)
UUID = re.compile(r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}')
def screen_po(n):
    mm = re.search(r'\(shown as ([^)]+)\)', n)
    if mm: return mm.group(1).strip()
    return re.sub(r'^([SI])-(\d+)$', r'\g<1>2-\2', n.strip())
def walk(o, out, ctx=None):
    ctx = dict(ctx or {})
    if isinstance(o, dict):
        if isinstance(o.get('workOrderNumber'), str): ctx['wo'] = o['workOrderNumber']
        if isinstance(o.get('wo'), str): ctx['wo'] = o['wo']
        if isinstance(o.get('poNumber'), str): ctx['po'] = screen_po(o['poNumber'])
        if isinstance(o.get('vendorInvoice'), str): ctx['vi'] = o['vendorInvoice']
        for k, v in o.items():
            if re.search(r'retired|firstattempt', k, re.I): continue
            if isinstance(v, str):
                kl = k.lower()
                if UUID.fullmatch(v):
                    if kl in ('workorderid',) and 'wo' in ctx: out['uuid'][v] = 'work order ' + ctx['wo']
                    elif kl in ('orderid', 'poid', 'purchaseorderid'):
                        if 'po' in ctx: out['uuid'][v] = 'PO ' + ctx['po']
                        elif 'wo' in ctx: out['uuid'][v] = 'the PO of work order ' + ctx['wo']
                        elif 'vi' in ctx: out['uuid'][v] = 'the PO received on vendor invoice ' + ctx['vi']
                    continue
                if 'workordernumber' in kl or kl == 'wo': out['Work orders'].add(v)
                elif 'ponumber' in kl or kl == 'po': out['Purchase orders'].add(screen_po(v))
                elif re.fullmatch(r'vendorinvoice(number)?(\d|[ab])?', kl) or kl == 'invoicenumber': out['Vendor invoices'].add(v)
                elif kl.startswith('customer'): out['Customers'].add(v)
                elif kl in ('vendor', 'vendorname'): out['Vendors'].add(v)
                elif kl in ('desc', 'partname', 'part') and not v.startswith('http'): out['Parts'].add(v)
            else:
                walk(v, out, ctx)
    elif isinstance(o, list):
        for v in o: walk(v, out, ctx)
def block(key, v):
    out = {'uuid': {}, 'Work orders': set(), 'Purchase orders': set(), 'Vendor invoices': set(), 'Customers': set(), 'Vendors': set(), 'Parts': set()}
    walk(v.get('records') or {}, out)
    tester = v.get('tester')
    who = ('%s (role %s)' % (tester['name'], tester['role'])) if isinstance(tester, dict) else 'an admin user'
    tz = v.get('appTimeZoneSetting') or 'America/Edmonton'; btz = v.get('browserTimeZone') or tz
    tzs = ('app time zone setting and browser time zone %s (Mountain Time)' % tz) if tz == btz else ('app time zone setting %s, browser time zone %s' % (tz, btz))
    h = ('<p><strong>Before files</strong> (taken on staging on 12/21/2026, before the PO and Receiving release reached staging; staging version '
         'v26.50.3-f7114a1; location %s; %s; signed in as %s):</p>' % (e(v.get('location') or 'Staging Heavy Duty - 9919'), e(tzs), e(who)))
    recs = ['%s: %s' % (lab, ', '.join(sorted(out[lab]))) for lab in ('Work orders', 'Purchase orders', 'Vendor invoices', 'Customers', 'Vendors', 'Parts') if out[lab]]
    if recs: h += '<p>Records made for this test on staging: %s.</p>' % e('; '.join(recs))
    if v.get('futureDate'): h += '<p>Date to note: %s</p>' % e(v['futureDate'].replace('(PO S-', '(PO S2-'))
    caps = []
    for s in v['screenshots']:
        cap = s['what']
        for u in UUID.findall(cap): cap = cap.replace(' of ' + u, ' of ' + out['uuid'][u]) if u in out['uuid'] else cap.replace(' of ' + u, '').replace(u, '')
        caps.append((s['file'], cap.strip()))
    return h, caps
t = TMS(log_path=HERE + '/ops-before-pictures-2026-12-21.jsonl')
m = json.load(open(PICS + 'MANIFEST.json'))
todo = {k: v for k, v in m['cases'].items() if v['status'] == 'DONE' and v['screenshots']}
skip = {k: (v['status'], len(v['screenshots'])) for k, v in m['cases'].items() if k not in todo}
cur, plan = {}, {}
for k, v in todo.items():
    cid = v['tmsCaseId']; c = t.case(cid); c = c.get('data', c); cur[cid] = c
    assert 'Before files</strong>' not in (c['preconditions'] or ''), cid
    assert str(c.get('updated_by')) == '4' and str(c.get('section_id')) == '10000256', cid
    plan[cid] = (k,) + block(k, v)
for s in todo.values():
    for x in s['screenshots']: assert os.path.exists(PICS + x['file']), x['file']
json.dump(cur, open('before-copy-%d-cases-2026-12-21.json' % len(cur), 'w'), indent=1)
items = {i['case_id']: i for i in t.get_all('/runs/99/items')}
photo = lambda: {'tree': sorted((s['id'], s.get('name')) for s in t.tree(1) if isinstance(s, dict)) if isinstance(t.tree(1), list) else str(t.tree(1))[:0],
                 'run99': {i['case_id']: (i.get('version_no'), i.get('latest_result'), i.get('assignee_id'), i.get('status_id')) for i in t.get_all('/runs/99/items')}}
before = photo(); json.dump(before, open('photo-before.json', 'w'), indent=1, default=str)
with open('preview-blocks.html', 'w') as fh:
    for cid, (k, h, caps) in plan.items():
        fh.write('<h3>%s C%s</h3>%s%s\n' % (k, cid, h, ''.join('<p>%s</p><p>[picture %s]</p>' % (e(c), e(f)) for f, c in caps)))
print('to attach', len(plan), 'pictures', sum(len(p[2]) for p in plan.values()), 'skipped', skip)
print('run99 entries with a result among these:', [cid for cid in plan if items.get(cid, {}).get('latest_result')])
if os.environ.get('APPLY') != '1': sys.exit('dry run ok')
res = {'pics': {}, 'cases': {}}
for cid, (k, h, caps) in plan.items():
    blk = h
    for f, cap in caps:
        with open(PICS + f, 'rb') as fh:
            r = t.s.post(t.base + '/projects/1/case-images', files={'file': (os.path.basename(f).replace('.png', '') + '-' + k + '.png', fh, 'image/png')}, timeout=180)
        d = r.json() if r.content else {}; d = d.get('data', d); t.log('upload_case_image', f, r.status_code, str(d.get('id')))
        assert r.status_code < 300 and d.get('id'), (f, r.status_code, r.text[:200]); res['pics'][f] = d['id']
        blk += '<p>%s</p><p><img src="/api/v1/attachments/%s" alt="%s" /></p>' % (e(cap), d['id'], e(os.path.basename(f)))
    new = {x: cur[cid][x] for x in FIELDS if x in cur[cid]}
    new['preconditions'] = (cur[cid]['preconditions'] or '') + blk
    code, _ = t.update_case(cid, case_payload(**new))
    b = t.case(cid); b = b.get('data', b)
    same = all(b.get(x) == cur[cid].get(x) for x in FIELDS if x != 'preconditions')
    added = html.unescape(b['preconditions']).startswith(html.unescape(cur[cid]['preconditions'] or '')) and 'Before files' in b['preconditions'] \
        and b['preconditions'].count('<img') == (cur[cid]['preconditions'] or '').count('<img') + len(caps)
    t.log('verify', cid, code, 'OK' if same and added else 'MISMATCH')
    res['cases'][cid] = {'key': k, 'http': code, 'version': b['version_no'], 'others_unchanged': same, 'block_added': added}
    print(k, cid, code, same, added, flush=True)
up = [cid for cid in plan if cid in items and not items[cid].get('latest_result')]
code, _ = t.call('POST', '/runs/99/items/update-version', {'case_ids': up}); t.log('update_run_item_versions', 99, code, json.dumps(up))
after = photo(); json.dump(after, open('photo-after.json', 'w'), indent=1, default=str)
changed = {c: (before['run99'].get(c), after['run99'].get(c)) for c in set(before['run99']) | set(after['run99']) if before['run99'].get(c) != after['run99'].get(c)}
res['rule142'] = {'tree_same': before['tree'] == after['tree'], 'run99_count': (len(before['run99']), len(after['run99'])),
                  'run99_changed_outside_plan': {c: v for c, v in changed.items() if c not in plan}, 'run99_changed_in_plan': len([c for c in changed if c in plan]),
                  'update_version_http': code, 'results_lost': [c for c in before['run99'] if before['run99'][c][1] and before['run99'].get(c) != after['run99'].get(c)]}
res['bad'] = [c for c, r in res['cases'].items() if not (r['others_unchanged'] and r['block_added'])]
json.dump(res, open('attach-result-2026-12-21.json', 'w'), indent=1); print(json.dumps({x: res[x] for x in ('rule142', 'bad')}, indent=1, default=str))
