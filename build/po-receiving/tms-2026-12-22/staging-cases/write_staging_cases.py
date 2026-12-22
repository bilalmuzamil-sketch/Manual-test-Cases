#!/usr/bin/env python3
"""PO and Receiving (epic SV-13714, PRD Confluence 943128585 v146) - the "To be Run On Staging" named set, 22 Dec 2026.

Writes ONLY these cases, from the drafts (DRAFTS-W* -> merge_drafts.py), after edit_staging_cases.py put the staging seed
(staging-seed-2026-12-22/SEED-MANIFEST.json) and the QA lead's four choices of 22 Dec 2026 into them:
  PR-S14-48, PR-S15-S11, PR-S15-S12, PR-S15-S13, PR-S5-42, PR-S15-S19, PR-S15-S20, PR-S15-S21, PR-S15-S22, PR-S19-12
PR-S15-S18 ("Keep it as it is") is only READ and must be identical: no change.
PR-INV-097 (QA lead's approval 22 Dec 2026, "Yes, write both to TMS"): now in the write, rewritten as a before/after staging case (kept general:
no staging location or QuickBooks company name in tester text); it MOVES to "To be Run On Staging" (section 10000256, Rule 151) and gets its
"Before files" block (ShopView 04-09, 11-13 as PR-INV-97 Tester; QuickBooks 15, 16), version v26.50.4-9ad9e84.
Same rules as write-all/write_all.py (whose helpers it imports): gates first (merge problems 0, readiness exit 0, timing PASS); a case is REFUSED
when another person edited it (updated_by not 4, or another person's version in the last 5 days), it has a run-99 result or a status other than
Untested, TMS flags it Automated, or it is deleted; only fields that differ are written; "only ours" is proved again just before each write.
BEFORE PICTURES: PR-S14-48 gets the staging "before" pictures PR-S14-48b/01-04 (signed in as PR-S14-48b Tester, the case's new user); any older
"Before files" block is replaced, never duplicated. The PR-S14-48/01-03 pictures (the first user, "Access restricted") are not attached.
RUN 99 (union only): PR-S15-S20 (now held on PO question 118) leaves the run only if its item has no result and status Untested (canary-style,
checked); updated cases with no result move to their new version; nothing is added unless a named, not-held case is missing from the run.
Rule 142: photos of the section tree, every run's counts and run 99's items before and after, plus tms_results_snapshot.py; changed_outside == {}.
  TMS_API_KEY=dummy python3 write_staging_cases.py            dry run (reads TMS, writes nothing)
  TMS_API_KEY=dummy python3 write_staging_cases.py --apply    write"""
import sys, os, json, re, html, subprocess, datetime
from concurrent.futures import ThreadPoolExecutor

H = os.path.dirname(os.path.abspath(__file__)); W = os.path.dirname(H); P = os.path.abspath(W + '/..'); REPO = os.path.abspath(P + '/../..')
sys.path.insert(0, W + '/write-all')
import write_all as WA
from write_all import TMS, case_payload, BB, render_body, before_span, gates, read_case, plain, FIELDS, TEXT, ME, RUN, PROJECT, e
APPLY = '--apply' in sys.argv
D8 = '2026-12-22'
WA.LOG = LOG = H + '/ops-staging-cases-%s.jsonl' % D8
STATE = H + '/staging-cases-state-%s.json' % D8; RESULT = H + '/result-staging-cases-%s.json' % D8
OUTF = H + ('/apply-output-staging-cases-%s.txt' % D8 if APPLY else '/dryrun-staging-cases-%s.txt' % D8)
KEYS = ['PR-S14-48', 'PR-S15-S11', 'PR-S15-S12', 'PR-S15-S13', 'PR-S5-42', 'PR-S15-S19', 'PR-S15-S20', 'PR-S15-S21', 'PR-S15-S22', 'PR-S19-12',
        'PR-INV-097']
NO_CHANGE = ['PR-S15-S18']
STAGING_FOLDER = 10000256   # "To be Run On Staging" (tms-2026-12-21/write-result-2026-12-21.json); PR-INV-097 moves here (Rule 151)
SEED = P + '/staging-seed-2026-12-22/SEED-MANIFEST.json'; SDIR = os.path.dirname(SEED) + '/'
BEFORE = {'PR-S14-48': lambda f: f.startswith('PR-S14-48b/'),
          'PR-INV-097': lambda f: f.split('/')[0] == 'PR-INV-097' and f.split('/')[1][:2] in ('04', '05', '06', '07', '08', '09', '11', '12', '13', '15', '16')}
# PR-INV-097 (QA lead, 22 Dec 2026): tester text stays GENERAL - no staging location name and no QuickBooks company name in the header,
# captions, upload names or alt texts. Pictures: ShopView 04-09, 11-13 taken as PR-INV-97 Tester; QuickBooks 15 (vendor page) and 16 (the
# bill). Not attached: 01-03 and 14 (Admin), 17-18 (other QuickBooks companies, not found there).
INV97 = {
    '04': ('PR-INV-097-before-04-purchase-orders-list.png', 'Parts → Purchase Orders as PR-INV-97 Tester: the PO for PR-INV-97 Vendor (number IGOKU-1 that day), Ordered, Total Cost $120.00, with its Receive button'),
    '05': ('PR-INV-097-before-05-receive-screen.png', 'After clicking Receive on that row: the receive screen for PR-INV-97 Vendor with PR-INV-97 Brake Pad (PRINV97-BRK), Cost $40.00, Qty ordered 3.00'),
    '06': ('PR-INV-097-before-06-vendor-invoice-number.png', 'Vendor Invoice # typed as PRINV97-1'),
    '07': ('PR-INV-097-before-07-qty-received-3.png', 'Qty received 3: line total and Subtotal $120.00'),
    '08': ('PR-INV-097-before-08-tax-box-clicked.png', 'The Tax box under Subtotal clicked'),
    '09': ('PR-INV-097-before-09-tax-6-00.png', 'Tax 6.00 typed: Subtotal $120.00, Total $126.00'),
    '11': ('PR-INV-097-before-11-after-receive-parts.png', 'After clicking Receive Parts (1): the green message "Parts received for I-1." on Purchase Orders'),
    '12': ('PR-INV-097-before-12-vendor-invoices-list.png', 'Parts → Vendor Invoices: the row for vendor invoice PRINV97-1, PR-INV-97 Vendor'),
    '13': ('PR-INV-097-before-13-vendor-invoice.png', 'Vendor invoice PRINV97-1 opened: PR-INV-97 Brake Pad, Quantity Delivered 3.00, Items cost $120.00, Tax $6.00, Total $126.00, Received by PR-INV-97 Tester'),
    '15': ('PR-INV-097-before-15-quickbooks-vendor-page.png', 'QuickBooks, Expenses & Bills → Vendors → PR-INV-97 Vendor: one Bill PRINV97-1, 12/22/2026, $120.00, open balance $120.00'),
    '16': ('PR-INV-097-before-16-quickbooks-bill-no-tax.png', 'QuickBooks, Bill PRINV97-1: one line PRINV97-BRK-PR-INV-97 Brake Pad, Inventory Asset, $120.00, TAX box not ticked; Total and Balance due $120.00 (ShopView had Tax $6.00, Total $126.00)')}
INV97_VERSION = 'v26.50.4-9ad9e84'   # SEED-MANIFEST PR-INV-097 pictures 04-14 (staging moved from v26.50.3-b388dda during the set-up)


def inv97_block(man):
    v = man['cases']['PR-INV-097']; qb = v['quickbooks_snapshot']
    files = sorted({p['file'] for p in v['pictures']} | set(qb['pictures']))
    files = [f for f in files if BEFORE['PR-INV-097'](f)]
    assert [f.split('/')[1][:2] for f in files] == sorted(INV97), files
    for p in v['pictures']:
        if p['file'] in files: assert p['user'].startswith('PR-INV-97 Tester') and p['version'] == INV97_VERSION, p   # Rule 141: one user
    h = ('<p><strong>Before files</strong> (taken on staging on 12/22/2026, before the PO and Receiving release reached staging; staging version '
         '%s; a US location connected to QuickBooks; app time zone setting and browser time zone America/Detroit (Eastern Time), the location\'s '
         'time zone; signed in as PR-INV-97 Tester (role PR-INV-97 Role). The two QuickBooks pictures were taken the same day in the QuickBooks '
         'company that location is connected to):</p>' % INV97_VERSION)
    h += '<p>Records made for this test on staging: Purchase order: IGOKU-1; Vendor invoice: PRINV97-1; Vendor: PR-INV-97 Vendor; Part: PR-INV-97 Brake Pad (PRINV97-BRK).</p>'
    return h, [(f, INV97[f.split('/')[1][:2]][1]) for f in files]


def block_for(k, man):
    if k == 'PR-INV-097': return inv97_block(man)
    return BB.block(k, before_entry(k, man))


def upload_name(k, f):
    if k == 'PR-INV-097': return INV97[f.split('/')[1][:2]][0]
    return f.replace('/', '-').replace('.png', '') + '-' + k + '-1222s.png'


def alt_name(k, f):
    return INV97[f.split('/')[1][:2]][0] if k == 'PR-INV-097' else os.path.basename(f)
NOW = datetime.datetime.now(datetime.timezone.utc); FIVE_DAYS = NOW - datetime.timedelta(days=5)
lines = []


def out(*a):
    s = ' '.join(str(x) for x in a); print(s); lines.append(s)


def before_entry(k, man):
    """The seed manifest entry in the shape before_block.block() reads."""
    v = man['cases'][k]; pics = [p for p in v['pictures'] if BEFORE[k](p['file'])]
    users = sorted({p['user'] for p in pics}); assert len(users) == 1, users          # Rule 141: one user for every before picture
    role = (v.get('diagnosticTester') or {}).get('role', {}).get('name') if users[0].endswith('b Tester') else v['userAndRole']['role']
    return {'records': {'partName': 'PR-S14-48-AB12 ("PR-S14-48 Seal")'} if k == 'PR-S14-48' else {},
            'tester': {'name': users[0], 'role': role}, 'location': v.get('location') or 'Staging Heavy Duty - 9919',
            'appTimeZoneSetting': 'America/Edmonton', 'browserTimeZone': 'America/Edmonton',
            'screenshots': [{'file': p['file'], 'what': p['caption']} for p in pics]}


def photo(t, name):
    tree = []
    def walk(ns, parent):
        for n in ns: tree.append([n['id'], n['name'], parent]); walk(n.get('children') or [], n['id'])
    walk(t.tree(PROJECT), None)
    runs = {str(r['id']): {'name': r.get('name'), 'counts': {k: r.get(k) for k in r if k.endswith('_count')}} for r in t.get_all('/projects/%d/runs' % PROJECT)}
    items = {str(i['case_id']): {k: i.get(k) for k in ('current_status', 'latest_result', 'version_no', 'case_version_id', 'assigned_to')}
             for i in t.get_all('/runs/%d/items' % RUN)}
    o = {'tree': tree, 'runs': runs, 'run99_items': items}; json.dump(o, open(H + '/' + name, 'w'), indent=1, default=str); return o


def main():
    D = json.load(open(P + '/drafts/ALL-DRAFTS-2026-12-21.json')); BY = {c['key']: c for c in D}
    st = json.load(open(STATE)) if os.path.exists(STATE) else {'updated': {}, 'before_pics': {}, 'run_removed': [], 'reversioned': [], 'run_added': []}
    save = lambda: json.dump(st, open(STATE, 'w'), indent=1)
    out('PO and Receiving - "To be Run On Staging" named set (%s) - %s' % ('APPLY' if APPLY else 'DRY RUN, nothing written to TMS', NOW.isoformat(timespec='seconds')))
    ok, g = gates(); out('GATES:', json.dumps(g), '->', 'PASS' if ok else 'FAIL')
    if not ok: out('REFUSED: gates failed'); open(OUTF, 'w').write('\n'.join(lines) + '\n'); sys.exit(1)
    MAN = json.load(open(SEED)); BB.DATE = '12/22/2026'; BB.VERSION = MAN['_about']['appVersion']
    t = TMS(log_path=LOG)
    items = {i['case_id']: i for i in t.get_all('/runs/%d/items' % RUN)}
    ids = {k: int(BY[k]['tms_id']) for k in KEYS + NO_CHANGE}
    with ThreadPoolExecutor(6) as ex: LIVE = {cid: (code, live, vers) for cid, code, live, vers in ex.map(read_case, ids.values())}
    plan, refused, identical, before_plan, nochange = {}, [], [], {}, {}
    for k in KEYS + NO_CHANGE:
        c = BY[k]; cid = ids[k]; code, live, vers = LIVE[cid]
        if not live: refused.append((k, cid, 'cannot read (HTTP %s)' % code)); continue
        why = []
        if live.get('deleted_at'): why.append('deleted in TMS')
        if str(live.get('updated_by')) != str(ME): why.append('last edited by user %s on %s' % (live.get('updated_by'), live.get('updated_at')))
        for v in vers:
            ts = v.get('created_at')
            if str(v.get('created_by')) != str(ME) and ts and datetime.datetime.fromisoformat(ts) >= FIVE_DAYS:
                why.append('version %s by user %s on %s (last 5 days)' % (v.get('version_no'), v.get('created_by'), ts))
        it = items.get(cid)
        if it and (it.get('latest_result') or it.get('current_status') not in (None, 3)):
            why.append('run 99 status %s, latest result %s' % (it.get('current_status'), json.dumps(it.get('latest_result'), default=str)[:160]))
        if live.get('automation_status') == 3: why.append('TMS flags it Automated (Rule 71: QA lead and Vlad first)')
        pre, steps, exp = render_body(c)
        lp = live['preconditions'] or ''; m = re.match(r'(?s)<ul>.*?</ul>', lp)
        if not m: refused.append((k, cid, 'live Preconditions do not start with a list')); continue
        rest = lp[m.end():]
        if k in BEFORE:
            sp = before_span(rest); h, caps = block_for(k, MAN)
            for f, _ in caps: assert os.path.exists(SDIR + f), f
            existing = rest[sp[0]:sp[1]].count('<img') if sp else 0
            rest = (rest[:sp[0]] + '@@BEFORE@@' + rest[sp[1]:]) if sp else rest + '@@BEFORE@@'
            before_plan[k] = {'id': cid, 'replaces_existing_block': bool(sp), 'existing_pictures': existing, 'pictures': [f for f, _ in caps],
                              'captions': [cap for _, cap in caps], 'header': plain(h), 'date': BB.DATE, 'version': BB.VERSION}
        new = {x: live[x] for x in FIELDS if x in live}
        new.update(title=c['title'], preconditions=pre + rest, steps=steps, expected=exp, refs=c.get('refs') or live.get('refs') or '')
        diff = [f for f in TEXT if plain(live.get(f)) != plain(new[f])] + (['before pictures'] if '@@BEFORE@@' in new['preconditions'] else [])
        if c['folder_path'].endswith('> To be Run On Staging') and live.get('section_id') != STAGING_FOLDER:
            diff.append('move to "To be Run On Staging" (from section %s)' % live.get('section_id'))
        if k in NO_CHANGE:
            nochange[k] = {'id': cid, 'differs_from_draft': diff, 'refusal_checks': why or 'none'}; continue
        if why: refused.append((k, cid, '; '.join(why))); continue
        if not diff: identical.append((k, cid)); continue
        plan[k] = (cid, live, new, diff)
    json.dump({k: v[1] for k, v in plan.items()}, open(H + '/before-copy-staging-cases-%s.json' % D8, 'w'), indent=1, ensure_ascii=False)
    # run 99
    held_in_run = [(k, ids[k]) for k in KEYS if BY[k].get('held') and ids[k] in items]
    remove = [(k, cid) for k, cid in held_in_run if not items[cid].get('latest_result') and items[cid].get('current_status') in (None, 3)]
    keep_held = [(k, cid) for k, cid in held_in_run if (k, cid) not in remove]
    add = [(k, ids[k]) for k in KEYS if not BY[k].get('held') and ids[k] not in items]
    reversion = [cid for k, (cid, *_r) in plan.items() if cid in items and not BY[k].get('held') and not items[cid].get('latest_result')
                 and items[cid].get('current_status') in (None, 3)]
    out('\nCOUNTS: update %d (of %d named) | skip identical %d | refused %d' % (len(plan), len(KEYS), len(identical), len(refused)))
    out('\nREFUSED (listed, not written):'); [out('  %-11s C%s %s' % x) for x in refused] or out('  none')
    out('\nUPDATES (key, TMS id, fields that change):')
    for k, (cid, live, new, diff) in plan.items():
        out('  %-11s C%s v%s -> v%s  %s%s' % (k, cid, live.get('version_no'), (live.get('version_no') or 0) + 1, ','.join(diff), '  [held on question 118]' if BY[k].get('held') else ''))
    out('\nSKIP IDENTICAL:', ' '.join('%s(C%s)' % x for x in identical) or 'none')
    out('\nNO CHANGE (read only; must be identical):')
    for k, v in nochange.items(): out('  %-11s C%s differs from draft: %s | refusal checks: %s' % (k, v['id'], v['differs_from_draft'] or 'no (identical)', v['refusal_checks']))
    out('\nBEFORE PICTURES:')
    for k, v in before_plan.items():
        out('  %s C%s: replaces an existing "Before files" block: %s (%d pictures there now); attaches %d:' % (k, v['id'], v['replaces_existing_block'], v['existing_pictures'], len(v['pictures'])))
        out('    header: ' + v['header'])
        for f, cap in zip(v['pictures'], v['captions']): out('    %s - %s' % (f, cap))
    out('\nRUN 99 (currently %d items):' % len(items))
    out('  remove (held, no result, Untested) (%d): %s' % (len(remove), ' '.join('%s(C%s status %s latest_result %s)' % (k, c, items[c].get('current_status'), items[c].get('latest_result')) for k, c in remove) or 'none'))
    out('  held but KEPT because the item has a result or a status (%d): %s' % (len(keep_held), ' '.join('%s(C%s)' % x for x in keep_held) or 'none'))
    out('  add (named, not held, missing from the run) (%d): %s' % (len(add), ' '.join('%s(C%s)' % x for x in add) or 'none'))
    out('  updated cases moved to their new version (no result) (%d): %s' % (len(reversion), ' '.join('C%s' % c for c in reversion)))
    res = {'mode': 'apply' if APPLY else 'dry-run', 'gates': g, 'updates': {k: {'id': v[0], 'fields': v[3]} for k, v in plan.items()},
           'identical': identical, 'refused': refused, 'no_change': nochange, 'before_pictures': before_plan,
           'run99': {'items_before': len(items), 'remove': remove, 'kept_held': keep_held, 'add': add, 'reversion': reversion}}
    if not APPLY:
        out('\nDRY RUN: nothing written to TMS.'); open(OUTF, 'w').write('\n'.join(lines) + '\n')
        json.dump(res, open(H + '/dryrun-plan-staging-cases-%s.json' % D8, 'w'), indent=1, default=str); return
    # ================================================================ APPLY
    TOP = json.load(open(P + '/tms-2026-12-21/write-result-2026-12-21.json'))['top']
    if not os.path.exists(H + '/photo-before-staging-cases-%s.json' % D8):
        photo(t, 'photo-before-staging-cases-%s.json' % D8)
        subprocess.run([sys.executable, WA.T + '/tms_results_snapshot.py', 'snap', '--tms-section', str(TOP), '--out', H + '/results-snapshot-before-staging-cases.json'])
    before = json.load(open(H + '/photo-before-staging-cases-%s.json' % D8)); problems = []
    def upload(path, name):
        with open(path, 'rb') as fh:
            r = t.s.post(t.base + '/projects/%d/case-images' % PROJECT, files={'file': (name, fh, 'image/png')}, timeout=180)
        d = r.json() if r.content else {}; d = d.get('data', d) or {}; t.log('upload_case_image', path.replace(REPO + '/', ''), r.status_code, str(d.get('id')))
        if r.status_code >= 300 or not d.get('id'): raise SystemExit('upload failed %s %s' % (path, r.status_code))
        return d['id']
    for k, (cid, live, new, diff) in plan.items():
        if k in st['updated']: continue
        now = t.case(cid); now = now.get('data', now)
        if now.get('updated_at') != live.get('updated_at') or str(now.get('updated_by')) != str(ME):
            problems.append((k, cid, 'changed since the plan: not written')); continue
        if '@@BEFORE@@' in new['preconditions']:
            h, caps = block_for(k, MAN); blk = h; bp = st['before_pics'].setdefault(k, {})
            for f, cap in caps:
                if f not in bp: bp[f] = upload(SDIR + f, upload_name(k, f)); save()
                blk += '<p>%s</p><p><img src="/api/v1/attachments/%s" alt="%s" /></p>' % (e(cap), bp[f], e(alt_name(k, f)))
            new['preconditions'] = new['preconditions'].replace('@@BEFORE@@', blk)
        code, _ = t.update_case(cid, case_payload(**new))
        b = t.case(cid); b = b.get('data', b)
        okv = code < 300 and all(html.unescape(b.get(x) or '') == html.unescape(new.get(x) or '') for x in TEXT) and \
              all(b.get(x) == live.get(x) for x in FIELDS if x not in TEXT)
        if k in BEFORE:
            sp = before_span(b['preconditions'] or ''); nb = (b['preconditions'] or '').count('<strong>Before files</strong>')
            ni = b['preconditions'][sp[0]:sp[1]].count('<img') if sp else 0; okv &= nb == 1 and ni == len(before_plan[k]['pictures'])
            t.log('verify_before_block', cid, 200, '%s blocks %d pictures %d' % (k, nb, ni))
        t.log('verify_update', cid, code, '%s OK v%s' % (k, b.get('version_no')) if okv else '%s MISMATCH' % k)
        if not okv: problems.append((k, cid, 'read-back mismatch')); continue
        if any(d.startswith('move to') for d in diff):
            code, _ = t.move_case(cid, STAGING_FOLDER); b = t.case(cid); b = b.get('data', b)
            okm = code < 300 and b.get('section_id') == STAGING_FOLDER
            t.log('verify_move', cid, code, '%s now in section %s' % (k, b.get('section_id')))
            if not okm: problems.append((k, cid, 'move to "To be Run On Staging" failed (HTTP %s)' % code)); continue
            st.setdefault('moved', {})[k] = cid
        st['updated'][k] = cid; save()
    items_now = {i['case_id']: i for i in t.get_all('/runs/%d/items' % RUN)}
    ad = [cid for k, cid in add if cid not in items_now]
    if ad:
        code, d = t.call('POST', '/runs/%d/items' % RUN, {'selection': {'mode': 'ids', 'case_ids': ad}}); t.log('run_add_items', RUN, code, json.dumps(ad))
        if code >= 300: raise SystemExit('run add failed %s' % code)
        st['run_added'] += ad; save()
    rv = [ids[k] for k in st['updated'] if ids[k] in items_now and not BY[k].get('held') and not items_now[ids[k]].get('latest_result')
          and items_now[ids[k]].get('current_status') in (None, 3) and ids[k] not in st['reversioned']]
    if rv:
        code, d = t.call('POST', '/runs/%d/items/update-version' % RUN, {'case_ids': rv}); t.log('update_run_item_versions', RUN, code, json.dumps(rv))
        if code < 300: st['reversioned'] += rv; save()
    items_now = {i['case_id']: i for i in t.get_all('/runs/%d/items' % RUN)}
    rem = [cid for k, cid in remove if cid in items_now and not items_now[cid].get('latest_result') and items_now[cid].get('current_status') in (None, 3)]
    for cid in rem:
        pre_ids = set(items_now)
        code, d = t.call('DELETE', '/runs/%d/items' % RUN, {'case_ids': [cid]}); t.log('remove_run_items', RUN, code, json.dumps([cid]))
        items_now = {i['case_id']: i for i in t.get_all('/runs/%d/items' % RUN)}; gone = pre_ids - set(items_now)
        if code >= 300 or gone != {cid}: raise SystemExit('STOP: run item removal removed %s, wanted %s (HTTP %s) - restore and tell the QA lead' % (sorted(gone), cid, code))
        st['run_removed'].append(cid); save()
    after = photo(t, 'photo-after-staging-cases-%s.json' % D8)
    subprocess.run([sys.executable, WA.T + '/tms_results_snapshot.py', 'snap', '--tms-section', str(TOP), '--out', H + '/results-snapshot-after-staging-cases.json'])
    cmp_ = subprocess.run([sys.executable, WA.T + '/tms_results_snapshot.py', 'compare', H + '/results-snapshot-before-staging-cases.json',
                           H + '/results-snapshot-after-staging-cases.json'], capture_output=True, text=True)
    touched = {str(c) for c in list(st['updated'].values()) + st['run_added'] + st['run_removed']}
    bi, ai = before['run99_items'], after['run99_items']
    changed_outside = {c: (bi.get(c), ai.get(c)) for c in set(bi) | set(ai) if bi.get(c) != ai.get(c) and c not in touched}
    runs_changed = [r for r, v in before['runs'].items() if r != str(RUN) and after['runs'].get(r) != v]
    results_lost = [c for c, v in bi.items() if v.get('latest_result') and (ai.get(c) or {}).get('latest_result') != v.get('latest_result')]
    bt, at = {tuple(x) for x in before['tree']}, {tuple(x) for x in after['tree']}
    res['applied'] = dict(st, problems=problems)
    res['rule142'] = {'run99_items': [len(bi), len(ai)], 'changed_outside': changed_outside, 'other_runs_changed': runs_changed, 'results_lost': results_lost,
                      'tree_lost': sorted(bt - at), 'tree_added': sorted(at - bt), 'snapshot_compare_exit': cmp_.returncode, 'snapshot_compare_tail': cmp_.stdout[-1500:]}
    out('\nAPPLIED:', json.dumps({k: len(v) for k, v in st.items()})); out('problems:', problems or 'none')
    out('Rule 142:', json.dumps({k: v for k, v in res['rule142'].items() if k != 'snapshot_compare_tail'}, default=str)[:3000])
    json.dump(res, open(RESULT, 'w'), indent=1, default=str); open(OUTF, 'w').write('\n'.join(lines) + '\n')
    if problems or changed_outside or results_lost or runs_changed: sys.exit('STOP: see problems / Rule 142 above')


if __name__ == '__main__':
    main()
