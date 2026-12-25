#!/usr/bin/env python3
"""PO and Receiving - second list, 25 Dec 2026. Copy of tms-2026-12-22/write-all/write_all.py (same rules and refusals), plus: moves the 5 cases
whose no_manual flag was cleared from "Developer or automated checks" to their story folder; replaces the attached design picture where the draft
names another one; deletes PR-S2-18 (same check as PR-S4-22) only while it holds no result.
QA lead, 24 Dec 2026, verbatim: "Yes, write the second list for PO and Receiving".
Per-op log ops-write-all-2026-12-25.jsonl; result result-write-all-2026-12-25.json; dry-run output dryrun-2026-12-25.txt.
  TMS_API_KEY=dummy python3 write_all.py            dry run (reads TMS, writes nothing to TMS)
  TMS_API_KEY=dummy python3 write_all.py --apply    write"""
import sys, os, json, re, html, glob, time, subprocess, datetime, threading, collections
from concurrent.futures import ThreadPoolExecutor

H = os.path.dirname(os.path.abspath(__file__)); W = H; P = os.path.abspath(H + '/..'); REPO = os.path.abspath(P + '/../..')
T = REPO + '/build/testing-tools'; sys.path.insert(0, T); sys.path.insert(0, P + '/tms-2026-12-21'); sys.path.insert(0, P + '/tms-2026-12-22/case-fixes')
from tms_client import TMS, case_payload
import before_block as BB
APPLY = '--apply' in sys.argv
ME = 4; RUN = 99; PROJECT = 1
FIELDS = ('title', 'template', 'preconditions', 'steps', 'steps_separated', 'expected', 'priority', 'is_deferred', 'type', 'automation_status',
          'automation_type', 'test_layer', 'refs')
TEXT = ('title', 'preconditions', 'steps', 'expected', 'refs')
LOG = H + '/ops-write-all-2026-12-25.jsonl'; STATE = H + '/write-all-state-2026-12-25.json'
RESULT = H + '/result-write-all-2026-12-25.json'; OUTF = H + ('/apply-output-2026-12-25.txt' if APPLY else '/dryrun-2026-12-25.txt')
MANIFEST = P + '/staging-before-2026-12-22b/MANIFEST.json'
BEFORE_PICS = {}
DROP_BEFORE = {'PR-INV-087': 'question 40', 'PR-INV-041-4': 'question 112'}  # no longer before-and-after tests; pictures stay in staging-before-*/
KEEP_IF_SAME = ()
e = lambda s: html.escape(s or '', quote=False)
NOW = datetime.datetime.now(datetime.timezone.utc); FIVE_DAYS = NOW - datetime.timedelta(days=5)
lines = []


def out(*a):
    s = ' '.join(str(x) for x in a); print(s); lines.append(s)


def plain(h):
    h = re.sub(r'<img[^>]*src="([^"]*)"[^>]*>', r'[img \1]', h or ''); h = re.sub(r'<[^>]+>', ' ', h)
    return re.sub(r'\s+', ' ', html.unescape(h)).strip()


def render_body(c):
    steps = '<ol>' + ''.join('<li>%s</li>' % e(s) for s in c['steps']) + '</ol>'
    exp = ''.join('<p><strong>Step %s:</strong></p><ul>' % b['step'] + ''.join('<li>%s</li>' % e(r) for r in b['results']) + '</ul>'
                  for b in c['expected']) + '<p></p><p>%s</p>' % e(c['automation'])
    pre = '<ul>' + ''.join('<li>%s</li>' % e(p) for p in c['preconditions']) + '</ul>'
    return pre, steps, exp


def render_create(c, pics):
    pre, steps, exp = render_body(c)
    if pics:
        pre += '<p><strong>Attached pictures</strong></p>' + ''.join(
            '<p>%s</p><p><img src="/api/v1/attachments/%s" alt="%s" /></p>' % (e(os.path.basename(p)), aid, e(os.path.basename(p))) for p, aid in pics)
    return {'title': c['title'], 'preconditions': pre, 'steps': steps, 'expected': exp, 'refs': c.get('refs') or ''}


def folder_of(c):
    return 'Developer or automated checks' if c.get('no_manual') else c['folder_path'].split(' > ', 1)[1]


def before_span(pre):
    """(start, end) of the 'Before files' block in a Preconditions HTML, or None. The block is <p>..</p> paragraphs up to the next
    <p><strong> heading or the end."""
    i = pre.find('<p><strong>Before files</strong>')
    if i < 0: return None
    j = pre.find('<p><strong>', i + 10)
    return i, (j if j >= 0 else len(pre))


# ---------------------------------------------------------------- gates
def gates():
    res = {}
    r = subprocess.run([sys.executable, P + '/drafts/merge_drafts.py'], capture_output=True, text=True)
    m = re.search(r'^problems (\d+)', r.stdout, re.M); res['merge'] = 'problems %s' % (m.group(1) if m else '?')
    ok = bool(m) and m.group(1) == '0' and r.returncode == 0
    r = subprocess.run([sys.executable, T + '/tester_readiness_check.py', P, '--sample', '0'], capture_output=True, text=True)
    res['readiness'] = 'exit %d' % r.returncode; ok &= r.returncode == 0
    r = subprocess.run([sys.executable, T + '/timing_coverage_check.py', P, '--prd', P + '/sources/CONFLUENCE-943128585-v146-read-2026-12-21.md',
                        '--proposals'], capture_output=True, text=True)
    res['timing'] = ('PASS' if 'RESULT: PASS' in r.stdout and r.returncode == 0 else 'FAIL') + ' (exit %d)' % r.returncode
    ok &= res['timing'].startswith('PASS')
    return ok, res


# ---------------------------------------------------------------- TMS reads (parallel, one client per thread)
_tl = threading.local()
def tms():
    if not hasattr(_tl, 't'): _tl.t = TMS(log_path=LOG)
    return _tl.t


def read_case(cid):
    t = tms(); code, d = t.call('GET', '/cases/%d' % cid)
    live = (d or {}).get('data', d) if code < 300 else None
    vers = t.versions(cid) if live else []
    return cid, code, live, vers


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
    WL = json.load(open(W + '/NEXT-WRITE-LIST.json'))
    R = json.load(open(P + '/tms-2026-12-21/write-result-2026-12-21.json')); IDS, FOLD, PIC, TOP = R['cases'], R['folders'], R['pictures'], R['top']
    st = json.load(open(STATE)) if os.path.exists(STATE) else {'pictures': {}, 'created': {}, 'updated': {}, 'before_pics': {}, 'run_added': [], 'run_removed': [], 'reversioned': []}
    save = lambda: json.dump(st, open(STATE, 'w'), indent=1)
    out('PO and Receiving - write everything (%s) - %s' % ('APPLY' if APPLY else 'DRY RUN, nothing written to TMS', NOW.isoformat(timespec='seconds')))
    ok, g = gates(); out('GATES:', json.dumps(g), '->', 'PASS' if ok else 'FAIL')
    if not ok: out('REFUSED: gates failed'); open(OUTF, 'w').write('\n'.join(lines) + '\n'); sys.exit(1)
    # ---------------- the plan's own consistency
    bad = [x['key'] for x in WL['cases'] if x['key'] not in BY]
    if bad: sys.exit('REFUSED: write-list keys with no draft: %s' % bad[:20])
    held_mismatch = [x['key'] for x in WL['cases'] if bool(x['held']) != bool(BY[x['key']].get('held'))]
    out('write list:', WL['counts'], '| held flag differs from drafts (drafts win):', held_mismatch or 'none')
    def cid_of(k):
        c = BY[k]; v = c.get('tms_id') or IDS.get(k) or st['created'].get(k)
        return int(v) if v else None
    creates = [x['key'] for x in WL['cases'] if x['action'] == 'create']
    updates = [x['key'] for x in WL['cases'] if x['action'] == 'update']
    # ---------------- reads
    t = TMS(log_path=LOG)
    items = {i['case_id']: i for i in t.get_all('/runs/%d/items' % RUN)}
    upd_ids = {k: cid_of(k) for k in updates}
    with ThreadPoolExecutor(8) as ex: LIVE = {cid: (code, live, vers) for cid, code, live, vers in ex.map(read_case, [v for v in upd_ids.values() if v])}
    # ---------------- updates plan
    MAN = json.load(open(MANIFEST)); BMAN = MAN['cases']; BDIR = os.path.dirname(MANIFEST) + '/'
    BB.DATE = '12/22/2026'; BB.VERSION = MAN['_about']['appVersion']
    plan_upd, refused, identical, before_plan, moves, pic_changes = {}, [], [], {}, [], []
    for k in updates:
        c = BY[k]; cid = upd_ids[k]
        if not cid: refused.append((k, None, 'no TMS id')); continue
        code, live, vers = LIVE[cid]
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
            lr = it.get('latest_result') or {}
            who = lr.get('created_by') if isinstance(lr, dict) else None
            if str(who) != str(ME): why.append('run 99 status %s, latest result %s' % (it.get('current_status'), json.dumps(lr, default=str)[:160]))
        if live.get('automation_status') == 3: why.append('TMS flags it Automated (Rule 71: QA lead and Vlad first)')
        if why: refused.append((k, cid, '; '.join(why))); continue
        pre, steps, exp = render_body(c)
        lp = live['preconditions'] or ''; m = re.match(r'(?s)<ul>.*?</ul>', lp)
        if not m: refused.append((k, cid, 'live Preconditions do not start with a list')); continue
        rest = lp[m.end():]
        if k in BEFORE_PICS:
            sp = before_span(rest)
            v = dict(BMAN[k]); v['screenshots'] = [s for s in v['screenshots'] if BEFORE_PICS[k](s['file'])]
            h, caps = BB.block(k, v)
            for f, _ in caps: assert os.path.exists(BDIR + f), f
            existing = rest[sp[0]:sp[1]].count('<img') if sp else 0
            rest = (rest[:sp[0]] + '@@BEFORE@@' + rest[sp[1]:]) if sp else rest + '@@BEFORE@@'
            before_plan[k] = {'id': cid, 'replaces_existing_block': bool(sp), 'existing_pictures': existing,
                              'pictures': [f for f, _ in caps], 'date': BB.DATE, 'version': BB.VERSION, 'tester': (v.get('tester') or {}).get('name')}
        have = re.findall(r'<img[^>]*alt="([^"]+)"', (re.search(r'(?s)<p><strong>Attached pictures</strong>.*?(?=<p><strong>|$)', rest) or [''])[0])
        want_p = c.get('pictures') or []
        if k in DROP_BEFORE:
            sp = before_span(rest); assert sp, k; rest = rest[:sp[0]] + rest[sp[1]:]
        if have and not want_p:
            rest = re.sub(r'(?s)<p><strong>Attached pictures</strong>.*?(?=<p><strong>|$)', '', rest, count=1); pic_changes.append((k, cid, have, []))
        if want_p and sorted(os.path.basename(p) for p in want_p) != sorted(have):
            missing = [p for p in want_p if p not in PIC]
            if missing: refused.append((k, cid, 'picture not uploaded before: %s' % missing)); continue
            blk = '<p><strong>Attached pictures</strong></p>' + ''.join('<p>%s</p><p><img src="/api/v1/attachments/%s" alt="%s" /></p>' % (e(os.path.basename(p)), PIC[p], e(os.path.basename(p))) for p in want_p)
            rest = re.sub(r'(?s)<p><strong>Attached pictures</strong>.*?(?=<p><strong>|$)', lambda _m: blk, rest, count=1) if have else blk + rest
            pic_changes.append((k, cid, have, [os.path.basename(p) for p in want_p]))
        sec_want = FOLD.get(folder_of(c))
        if live.get('section_id') != sec_want: moves.append((k, cid, live.get('section_id'), sec_want, folder_of(c)))
        for k2 in KEEP_IF_SAME:
            if k == k2:
                sp = before_span(rest); have = re.findall(r'alt="([^"]+)"', rest[sp[0]:sp[1]]) if sp else []
                want = [os.path.basename(s['file']) for s in BMAN[k]['screenshots']]
                before_plan[k] = {'id': cid, 'attached': have, 'manifest': want,
                                  'decision': 'KEEP (same files already attached)' if sorted(have) == sorted(want) else 'DIFFERENT - not changed by this script; ask the QA lead'}
        new = {x: live[x] for x in FIELDS if x in live}
        new.update(title=c['title'], preconditions=pre + rest, steps=steps, expected=exp, refs=c.get('refs') or live.get('refs') or '')
        diff = [f for f in TEXT if plain(live.get(f)) != plain(new[f])] + (['before pictures'] if '@@BEFORE@@' in new['preconditions'] else [])
        if not diff: identical.append((k, cid)); continue
        plan_upd[k] = (cid, live, new, diff)
    json.dump({k: v[1] for k, v in plan_upd.items()}, open(H + '/before-copy-write-all-2026-12-25.json', 'w'), indent=1, ensure_ascii=False)
    # ---------------- creates plan
    tree_ids = set()
    def walk(ns):
        for n in ns: tree_ids.add(n['id']); walk(n.get('children') or [])
    walk(t.tree(PROJECT))
    plan_cre, uploads = {}, []
    for k in creates:
        c = BY[k]
        if k in st['created']: continue
        f = folder_of(c); sec = FOLD.get(f)
        if not sec or sec not in tree_ids: refused.append((k, None, 'folder "%s" does not exist in TMS (no folder is created)' % f)); continue
        if cid_of(k): refused.append((k, cid_of(k), 'marked create but already has a TMS id')); continue
        same = [x['id'] for x in t.get_all('/projects/%d/cases' % PROJECT, {'section_id': sec}) if (x.get('title') or '') == c['title']]
        if same: refused.append((k, same, 'a case with the same title already exists in "%s" and is not in the state file' % f)); continue
        for p in c.get('pictures', []):
            if p not in PIC and p not in st['pictures']:
                if not os.path.exists(REPO + '/' + p): refused.append((k, None, 'picture missing ' + p)); break
                uploads.append((k, p))
        else:
            plan_cre[k] = (sec, f)
    # ---------------- run 99 plan
    want = {}
    for c in D:
        if c.get('remove') or c.get('held') or c.get('no_manual'): continue
        cid = cid_of(c['key'])
        if cid: want[cid] = c['key']
    add_existing = sorted(cid for cid in want if cid not in items)
    add_new = [k for k in plan_cre if not BY[k].get('held') and not BY[k].get('no_manual')]
    held_in_run = [(c['key'], cid_of(c['key'])) for c in D if c.get('held') and not c.get('remove') and cid_of(c['key']) in items]
    remove = [(k, cid) for k, cid in held_in_run if not items[cid].get('latest_result') and items[cid].get('current_status') in (None, 3)]
    keep_held = [(k, cid) for k, cid in held_in_run if (k, cid) not in remove]
    strays = [(c['key'], cid_of(c['key']), 'developer-only' if c.get('no_manual') else 'removed draft') for c in D
              if (c.get('no_manual') or c.get('remove')) and cid_of(c['key']) in items]
    reversion = [cid for k, (cid, *_r) in plan_upd.items() if cid in items and not items[cid].get('latest_result') and items[cid].get('current_status') in (None, 3)]
    rm_ops = []
    for x in WL.get('remove', []):
        cid = int(x['tms_id']); lv = t.case(cid); lv = lv.get('data', lv); it = items.get(cid)
        sv = {'title': x['why']}
        bad_ = [] if str(lv.get('updated_by')) == str(ME) else ['edited by %s' % lv.get('updated_by')]
        if it and (it.get('latest_result') or it.get('current_status') not in (None, 3)): bad_.append('has a result')
        if lv.get('deleted_at'): bad_.append('already deleted')
        if sv.get('deleted_at'): bad_.append('survivor deleted')
        rm_ops.append((x['key'], cid, lv.get('title'), sv.get('title'), bad_))
    # ---------------- print the plan
    out('\nCOUNTS: update %d (of %d listed) | create %d (of %d listed) | skip identical %d | refused %d | already created (state) %d' % (
        len(plan_upd), len(updates), len(plan_cre), len(creates), len(identical), len(refused), len(st['created'])))
    rc = collections.Counter(re.sub(r' (by|on) .*|\d{4}-.*', '', r.split(';')[0]) for _, _, r in refused)
    out('refused by reason:', dict(rc))
    out('\nREFUSED (listed, not written):'); [out('  %-14s %-10s %s' % (k, cid, r)) for k, cid, r in refused] or out('  none')
    out('\nUPDATES (key, TMS id, fields that change):')
    for k, (cid, live, new, diff) in plan_upd.items():
        out('  %-14s C%s %s%s' % (k, cid, ','.join(diff), ' [held]' if BY[k].get('held') else ''))
    out('\nSKIP IDENTICAL (live already equals the draft):', ' '.join('%s(C%s)' % x for x in identical) or 'none')
    out('\nMOVES (key, id, from section, to section, folder):'); [out('  %s' % (m,)) for m in moves] or out('  none')
    out('PICTURE CHANGES:'); [out('  %s' % (m,)) for m in pic_changes] or out('  none')
    out('REMOVE:'); [out('  %s' % (m,)) for m in rm_ops] or out('  none')
    out('\nCREATES (key -> folder):'); [out('  %-14s -> %s (section %s)%s' % (k, f, sec, ' [held: not added to run 99]' if BY[k].get('held') else '')) for k, (sec, f) in plan_cre.items()]
    reuse = sum(1 for k in plan_cre for p in BY[k].get('pictures', []) if p in PIC)
    out('\nPICTURES: design pictures reused from 21 Dec uploads: %d; new uploads planned: %d' % (reuse, len(uploads)))
    [out('  upload', k, p) for k, p in uploads]
    out('BEFORE PICTURES:')
    for k, v in before_plan.items(): out('  %s: %s' % (k, json.dumps(v)))
    out('\nRUN 99 (currently %d items):' % len(items))
    out('  add existing cases not in the run (%d): %s' % (len(add_existing), ' '.join('%s(C%s)' % (want[c], c) for c in add_existing) or 'none'))
    out('  add new cases after create (%d): %s' % (len(add_new), ' '.join(add_new) or 'none'))
    out('  remove (now held, no result, Untested) (%d):' % len(remove))
    for k, cid in remove: out('    %-14s C%s status %s latest_result %s version %s' % (k, cid, items[cid].get('current_status'), items[cid].get('latest_result'), items[cid].get('version_no')))
    out('  held but KEPT in the run because the item has a result or a status (%d): %s' % (len(keep_held), ' '.join('%s(C%s status %s)' % (k, c, items[c].get('current_status')) for k, c in keep_held) or 'none'))
    out('  developer-only or removed cases found in the run, not touched (%d): %s' % (len(strays), strays or 'none'))
    out('  updated cases moved to their new version (no result) (%d)' % len(reversion))
    res = {'mode': 'apply' if APPLY else 'dry-run', 'gates': g, 'counts': {'update': len(plan_upd), 'create': len(plan_cre), 'identical': len(identical), 'refused': len(refused)},
           'refused': refused, 'identical': identical, 'updates': {k: {'id': v[0], 'fields': v[3]} for k, v in plan_upd.items()},
           'creates': {k: v[1] for k, v in plan_cre.items()}, 'uploads': uploads, 'before_pictures': before_plan,
           'run99': {'items_before': len(items), 'add_existing': add_existing, 'add_new_keys': add_new, 'remove': remove, 'kept_held': keep_held, 'strays': strays}}
    if not APPLY:
        out('\nDRY RUN: nothing written to TMS.'); open(OUTF, 'w').write('\n'.join(lines) + '\n')
        json.dump(res, open(H + '/dryrun-plan-2026-12-25.json', 'w'), indent=1, default=str); return
    # ================================================================ APPLY
    if not os.path.exists(H + '/photo-before-write-all-2026-12-25.json'):
        photo(t, 'photo-before-write-all-2026-12-25.json')
        subprocess.run([sys.executable, T + '/tms_results_snapshot.py', 'snap', '--tms-section', str(TOP), '--out', H + '/results-snapshot-before-2026-12-25.json'])
    before = json.load(open(H + '/photo-before-write-all-2026-12-25.json'))
    problems = []
    def upload(path, name):
        with open(path, 'rb') as fh:
            r = t.s.post(t.base + '/projects/%d/case-images' % PROJECT, files={'file': (name, fh, 'image/png')}, timeout=180)
        d = r.json() if r.content else {}; d = d.get('data', d) or {}; t.log('upload_case_image', path.replace(REPO + '/', ''), r.status_code, str(d.get('id')))
        if r.status_code >= 300 or not d.get('id'): raise SystemExit('upload failed %s %s' % (path, r.status_code))
        return d['id']
    # creates
    for k, (sec, f) in plan_cre.items():
        if k in st['created']: continue
        c = BY[k]; pics = []
        for p in c.get('pictures', []):
            if p not in PIC and p not in st['pictures']: st['pictures'][p] = upload(REPO + '/' + p, os.path.basename(p)); save()
            pics.append((p, PIC.get(p) or st['pictures'][p]))
        body = render_create(c, pics)
        code, d = t.create_case(sec, case_payload(template=1, priority=2, type=7, test_layer=1, **body)); d = (d or {}).get('data', d) or {}
        if code >= 300 or not d.get('id'): problems.append((k, 'create %s %s' % (code, json.dumps(d)[:200]))); continue
        cid = d['id']; st['created'][k] = cid; save()
        got = t.case(cid); got = got.get('data', got)
        miss = [x for x in TEXT if plain(got.get(x)) != plain(body[x])] + ([] if got.get('section_id') == sec else ['section'])
        t.log('verify_create', cid, 200, '%s OK' % k if not miss else '%s MISMATCH %s' % (k, miss))
        if miss: problems.append((k, cid, miss))
    # updates
    for k, (cid, live, new, diff) in plan_upd.items():
        if k in st['updated']: continue
        now = t.case(cid); now = now.get('data', now)
        if now.get('updated_at') != live.get('updated_at') or str(now.get('updated_by')) != str(ME):
            problems.append((k, cid, 'changed since the plan (updated_at %s by %s): not written' % (now.get('updated_at'), now.get('updated_by')))); continue
        if '@@BEFORE@@' in new['preconditions']:
            v = dict(BMAN[k]); v['screenshots'] = [s for s in v['screenshots'] if BEFORE_PICS[k](s['file'])]
            h, caps = BB.block(k, v); blk = h; ids = st['before_pics'].setdefault(k, {})
            for f, cap in caps:
                if f not in ids: ids[f] = upload(BDIR + f, os.path.basename(f).replace('.png', '') + '-' + k + '-1222b.png'); save()
                blk += '<p>%s</p><p><img src="/api/v1/attachments/%s" alt="%s" /></p>' % (e(cap), ids[f], e(os.path.basename(f)))
            new['preconditions'] = new['preconditions'].replace('@@BEFORE@@', blk)
        code, _ = t.update_case(cid, case_payload(**new))
        b = t.case(cid); b = b.get('data', b)
        okv = code < 300 and all(html.unescape(b.get(x) or '') == html.unescape(new.get(x) or '') for x in TEXT) and \
              all(b.get(x) == live.get(x) for x in FIELDS if x not in TEXT)
        if k in BEFORE_PICS or k in KEEP_IF_SAME:
            sp = before_span(b['preconditions'] or ''); n_blocks = (b['preconditions'] or '').count('<strong>Before files</strong>')
            n_img = (b['preconditions'][sp[0]:sp[1]].count('<img') if sp else 0)
            exp_n = len(before_plan[k].get('pictures') or before_plan[k].get('attached') or [])
            okv &= n_blocks == 1 and n_img == exp_n; t.log('verify_before_block', cid, 200, '%s blocks %d pictures %d (want 1, %d)' % (k, n_blocks, n_img, exp_n))
        t.log('verify_update', cid, code, '%s OK v%s' % (k, b.get('version_no')) if okv else '%s MISMATCH' % k)
        if not okv: problems.append((k, cid, 'read-back mismatch')); continue
        st['updated'][k] = cid; save()
    for k, cid, frm, to, fn in moves:
        if cid in st.setdefault('moved', []): continue
        code, d = t.move_case(cid, to); b = t.case(cid); b = b.get('data', b)
        if code >= 300 or b.get('section_id') != to: problems.append((k, cid, 'move failed %s' % code)); continue
        st['moved'].append(cid); save()
    for k, cid, ti, sv, bad_ in rm_ops:
        if bad_ or cid in st.setdefault('deleted', []): continue
        it = {i['case_id']: i for i in t.get_all('/runs/%d/items' % RUN)}.get(cid)
        if it and (it.get('latest_result') or it.get('current_status') not in (None, 3)): problems.append((k, cid, 'has a result now: not deleted')); continue
        code, d = t.delete_case(cid)
        if code >= 300: problems.append((k, cid, 'delete failed %s' % code)); continue
        st['deleted'].append(cid); save()
    # run 99: add
    items_now = {i['case_id']: i for i in t.get_all('/runs/%d/items' % RUN)}
    add = sorted({c for c in add_existing} | {st['created'][k] for k in add_new if k in st['created']})
    add = [c for c in add if c not in items_now]
    for i in range(0, len(add), 200):
        code, d = t.call('POST', '/runs/%d/items' % RUN, {'selection': {'mode': 'ids', 'case_ids': add[i:i + 200]}}); t.log('run_add_items', RUN, code, json.dumps(add[i:i + 200]))
        if code >= 300: raise SystemExit('run add failed %s %s' % (code, json.dumps(d)[:300]))
        st['run_added'] += add[i:i + 200]; save()
    # run 99: new versions for updated cases with no result
    rv = [cid for cid in st['updated'].values() if cid in items_now and not items_now[cid].get('latest_result') and items_now[cid].get('current_status') in (None, 3)
          and cid not in st['reversioned']]
    if rv:
        code, d = t.call('POST', '/runs/%d/items/update-version' % RUN, {'case_ids': rv}); t.log('update_run_item_versions', RUN, code, json.dumps(rv))
        if code < 300: st['reversioned'] += rv; save()
    # run 99: remove held cases with no result - canary first, then the rest, each checked
    items_now = {i['case_id']: i for i in t.get_all('/runs/%d/items' % RUN)}
    rem = [cid for k, cid in remove if cid in items_now and not items_now[cid].get('latest_result') and items_now[cid].get('current_status') in (None, 3)]
    for batch in ([rem[:1], rem[1:]] if rem else []):
        if not batch: continue
        pre_ids = set(items_now)
        code, d = t.call('DELETE', '/runs/%d/items' % RUN, {'case_ids': batch}); t.log('remove_run_items', RUN, code, json.dumps(batch))
        items_now = {i['case_id']: i for i in t.get_all('/runs/%d/items' % RUN)}
        gone = pre_ids - set(items_now)
        if code >= 300 or gone != set(batch):
            raise SystemExit('STOP: run item removal removed %s, wanted %s (HTTP %s) - restore and tell the QA lead' % (sorted(gone), batch, code))
        st['run_removed'] += batch; save()
    # Rule 142 after
    after = photo(t, 'photo-after-write-all-2026-12-25.json')
    subprocess.run([sys.executable, T + '/tms_results_snapshot.py', 'snap', '--tms-section', str(TOP), '--out', H + '/results-snapshot-after-2026-12-25.json'])
    cmp_ = subprocess.run([sys.executable, T + '/tms_results_snapshot.py', 'compare', H + '/results-snapshot-before-2026-12-25.json',
                           H + '/results-snapshot-after-2026-12-25.json'], capture_output=True, text=True)
    touched = {str(c) for c in list(st['updated'].values()) + st['run_added'] + st['run_removed'] + st.get('deleted', [])}
    bi, ai = before['run99_items'], after['run99_items']
    changed_outside = {c: (bi.get(c), ai.get(c)) for c in set(bi) | set(ai) if bi.get(c) != ai.get(c) and c not in touched}
    bt, at = {tuple(x) for x in before['tree']}, {tuple(x) for x in after['tree']}
    runs_changed = [r for r, v in before['runs'].items() if r != str(RUN) and after['runs'].get(r) != v]
    results_lost = [c for c, v in bi.items() if v.get('latest_result') and (ai.get(c) or {}).get('latest_result') != v.get('latest_result')]
    res['applied'] = {'created': st['created'], 'updated': st['updated'], 'run_added': st['run_added'], 'run_removed': st['run_removed'],
                      'reversioned': st['reversioned'], 'moved': st.get('moved', []), 'deleted': st.get('deleted', []), 'problems': problems}
    res['rule142'] = {'run99_items': [len(bi), len(ai)], 'changed_outside': changed_outside, 'tree_lost': sorted(bt - at), 'tree_added': sorted(at - bt),
                      'other_runs_changed': runs_changed, 'results_lost': results_lost, 'snapshot_compare_exit': cmp_.returncode,
                      'snapshot_compare_tail': cmp_.stdout[-1500:]}
    out('\nAPPLIED:', json.dumps({k: (len(v) if hasattr(v, '__len__') else v) for k, v in res['applied'].items()}))
    out('problems:', problems or 'none')
    out('Rule 142:', json.dumps({k: v for k, v in res['rule142'].items() if k != 'snapshot_compare_tail'}, default=str)[:3000])
    json.dump(res, open(RESULT, 'w'), indent=1, default=str)
    # write the new TMS ids back into the drafts (source files, then merge) and the write list
    if st['created']:
        for f in sorted(glob.glob(P + '/drafts/DRAFTS-W*-2026-12-21.json')):
            raw = open(f).read(); d = json.loads(raw); cs = d if isinstance(d, list) else d.get('drafts', d.get('cases')); n = 0
            for c in cs:
                if c['key'] in st['created'] and not c.get('tms_id'): c['tms_id'] = st['created'][c['key']]; n += 1
            if n: open(f, 'w').write(json.dumps(d, indent=1, ensure_ascii=False) + ('\n' if raw.endswith('\n') else ''))
        wl = json.load(open(W + '/NEXT-WRITE-LIST.json'))
        for x in wl['cases']:
            if x['key'] in st['created']: x['tms_id'] = st['created'][x['key']]
        json.dump(wl, open(W + '/NEXT-WRITE-LIST.json', 'w'), indent=1, ensure_ascii=False)
        r = subprocess.run([sys.executable, P + '/drafts/merge_drafts.py'], capture_output=True, text=True); out('merge after id write-back:', r.stdout.strip().splitlines()[-1])
    open(OUTF, 'w').write('\n'.join(lines) + '\n')
    if problems or changed_outside or results_lost or runs_changed: sys.exit('STOP: see problems / Rule 142 above')


if __name__ == '__main__':
    main()
