#!/usr/bin/env python3
"""Ship To (FM) - write the 22 Dec 2026 source check to TMS. DRY RUN by default; --apply writes. Approved by the QA lead 22 Dec 2026.

Modelled on build/po-receiving/tms-2026-12-22/write-all/write_all.py. Nothing else is touched.
  0. GATES (refuse on failure): tester_readiness_check (Rule 138, R.require on source-check-2026-12-22); timing_coverage_check PASS (Rule 147,
     PRD v33 + tech plan 9 Dec + live cases + drafts).
  1. UPDATES: the 16 CHANGE drafts in source-check-2026-12-22/DRAFTS-2026-12-22.json - title, preconditions, steps, expected (refs kept).
     REFUSED (listed, never written) when: created_by is not us (user 4); last updated_by is not us; another person made a version in the
     last 5 days; TMS flags it Automated (Rule 71); deleted; it has a result or a status other than Untested in ANY run (Rule 142); or it names
     a staging "before" picture that does not exist yet (pictures_pending; the case would name a picture a tester cannot see).
     "Only ours" is proved again right before each write (updated_at unchanged since the plan).
  2. BEFORE PICTURES: each staging case's block "pictures: staging-before-2026-12-22" gets its pictures uploaded from
     ../staging-before-2026-12-22/<case>/ under the name st-<case>-<file>, each with a caption (taken when, staging version, user, location,
     app time zone, browser time zone) from that folder's shots.json.
  1b. MERGED 22 Dec (QA lead approved the write, "Yes, write both to TMS and add the questions"): the tech plan rev 8-10 check's drafts
     techplan-2026-12-22/DRAFTS-TECHPLAN-2026-12-22.json - CHANGE C10005613 (refs take the draft's), C10005936; NEW TP22-N1..N15 each into
     the folder named in its draft (N12 Public API 10000186; N13 is created held on PO question 37, as the held 18 Dec cases were). Both
     readiness gates and the timing gate cover both sets. Refused if the two sets overlap.
  3. CREATES: N1, N2 into section 10000179 "Ship To and the document's tax"; design pictures st-p05-tax-on-1/2-new.png reuse the attachment
     ids already on C10006534 (no upload). Refused if a case with the same title is already there.
  4. FOLDER: "To be Run On Staging" under Ship To (10000170) - created only if missing; the staging cases written in step 1 are moved there.
  5. RUN 70 "Ship To - Execution" (union only): adds the 2 new cases (ids mode). Items of written cases in run 70 with no result and status
     Untested move to the new version (update-version, those ids only). Every other run (102, the nightly runs, ...) keeps its pinned
     versions and is not touched.
  6. CURRENCY NOTE (Rule 140) on 10000170's description: "Test cases are current as of 12/22/2026. ..."
  7. Rule 142: tms_results_snapshot.py snap of 10000170 (every run holding a Ship To case: 70, 71-85, 93-98, 102, 104, 105) + a photo of the
     tree, every run's counts and run 70's items, before and after; compare; any unintended difference -> STOP (restore, tell the QA lead).
  TMS_API_KEY=dummy python3 write_all.py            dry run (reads TMS, writes nothing to TMS)
  ... --plan-snapshot <file>                         dry run reusing a Rule 142 snapshot taken earlier today
  TMS_API_KEY=dummy python3 write_all.py --apply    write (only with the QA lead's explicit go-ahead)"""
import sys, os, json, re, html, subprocess, datetime, collections
H = os.path.dirname(os.path.abspath(__file__)); SUITE = os.path.dirname(H); SC = SUITE + '/source-check-2026-12-22'
TP = SUITE + '/techplan-2026-12-22'   # tech plan rev 8-10 check (commit 64bb1b085): C10005613, C10005936, TP22-N1..N15, merged 22 Dec
STG = SUITE + '/staging-before-2026-12-22'; REPO = os.path.abspath(SUITE + '/../../..'); T = REPO + '/build/testing-tools'
sys.path.insert(0, T)
from tms_client import TMS, case_payload
APPLY = '--apply' in sys.argv
ME, PROJECT, TOP, RUN, NEW_SECTION = 4, 1, 10000170, 70, 10000179
STG_NAME = 'To be Run On Staging'; MARK = 'pictures: staging-before-2026-12-22'
CURRENCY = ('Test cases are current as of 12/22/2026. Before you start testing, check whether the PRD, design or any other source has changed '
            'since then; if it has, update the test cases first.')
FIELDS = ('title', 'template', 'preconditions', 'steps', 'steps_separated', 'expected', 'priority', 'is_deferred', 'type', 'automation_status',
          'automation_type', 'test_layer', 'refs')
TEXT = ('title', 'preconditions', 'steps', 'expected')
TAG = '2026-12-22'; LOG = H + f'/ops-{TAG}.jsonl'; STATE = H + f'/write-state-{TAG}.json'
OUTF = H + (f'/apply-output-{TAG}.txt' if APPLY else f'/dryrun-{TAG}.txt')
NOW = datetime.datetime.now(datetime.timezone.utc); FIVE_DAYS = NOW - datetime.timedelta(days=5)
e = lambda s: html.escape(s or '', quote=False)
lines = []
def out(*a):
    s = ' '.join(str(x) for x in a); print(s); lines.append(s)
def plain(h):
    h = re.sub(r'<img[^>]*src="([^"]*)"[^>]*>', r'[img \1]', h or ''); h = re.sub(r'<[^>]+>', ' ', h)
    return re.sub(r'\s+', ' ', html.unescape(h)).strip()

def gates():
    res, ok = {}, True
    for nm, d in (('readiness', SC), ('readiness_techplan', TP)):
        r = subprocess.run([sys.executable, T + '/tester_readiness_check.py', d, '--sample', '0'], capture_output=True, text=True, cwd=SUITE)
        res[nm] = 'exit %d' % r.returncode; ok &= r.returncode == 0
    r = subprocess.run([sys.executable, T + '/timing_coverage_check.py', SUITE, '--prd', SUITE + '/sources/CONFLUENCE-1044676610-v33-read-2026-12-22.md',
                        '--tech-plan', SUITE + '/sources/TECH-PLAN-Ship-To-2026-12-22.md', '--cases', SC + '/tms-live-2026-12-22.json',
                        '--cases', SC + '/drafts-as-cases.json', '--cases', TP + '/drafts-as-cases.json'], capture_output=True, text=True)
    res['timing'] = ('PASS' if 'PASS' in r.stdout[-400:] and r.returncode == 0 else 'FAIL') + ' (exit %d)' % r.returncode; ok &= res['timing'].startswith('PASS')
    if APPLY:
        import tester_readiness_check as R
        R.require(SC); R.require(TP)
    return ok, res

OFFLINE = '--offline' in sys.argv
class OfflineTMS:
    """Dry run only, when this container has no TMS key: answers the plan's reads from TMS reads already taken on 22 Dec
    (cases: source-check-2026-12-22/tms-live-2026-12-22.json; run items: the --plan-snapshot file). Never used with --apply."""
    def __init__(self, snap):
        self.cases = {c['id']: c for c in json.load(open(SC + '/tms-live-2026-12-22.json'))}; self.snap = snap
    def call(self, m, path, *a, **k):
        cid = int(path.rstrip('/').split('/')[-1]); c = self.cases.get(cid); return (200, {'data': c}) if c else (404, None)
    def case(self, cid): return {'data': self.cases[cid]}
    def versions(self, cid): return []   # not in the morning read; the 12:00 tech-plan check found no other person's version on any of the 423 cases in the last 5 days
    def tree(self, project):
        secs = {}
        for c in self.cases.values(): secs.setdefault(c['section_id'], (c.get('_path') or '').split(' / ')[-1])
        return [{'id': TOP, 'name': 'Ship To', 'description': None, 'children': [{'id': i, 'name': n, 'children': []} for i, n in secs.items() if i != TOP]}]
    def get_all(self, path, params=None):
        if path.startswith('/runs/%d/items' % RUN):
            return [{'case_id': i['case'], 'latest_result': i.get('latest'), 'current_status': i.get('status')} for i in self.snap['items'].values() if i['run'] == RUN]
        if path.endswith('/cases'): return [c for c in self.cases.values() if c['section_id'] == (params or {}).get('section_id')]
        return []

def flat(t):
    acc = []
    def walk(ns, parent):
        for n in ns: acc.append((n['id'], n['name'], parent, n.get('description'))); walk(n.get('children') or [], n['id'])
    walk(t.tree(PROJECT), None); return acc

def photo(t, name):
    runs = {str(r['id']): {'name': r.get('name'), 'counts': {k: r.get(k) for k in r if k.endswith('_count')}} for r in t.get_all('/projects/%d/runs' % PROJECT)}
    items = {str(i['case_id']): {k: i.get(k) for k in ('current_status', 'latest_result', 'version_no', 'case_version_id', 'assigned_to')} for i in t.get_all('/runs/%d/items' % RUN)}
    o = {'tree': flat(t), 'runs': runs, 'run70_items': items}; json.dump(o, open(H + '/' + name, 'w'), indent=1, default=str); return o

def snapshot(name):
    r = subprocess.run([sys.executable, T + '/tms_results_snapshot.py', 'snap', '--tms-section', str(TOP), '--out', H + '/' + name], capture_output=True, text=True)
    if r.returncode: raise SystemExit('snapshot failed: ' + r.stderr[-400:])
    return json.load(open(H + '/' + name))

def captions():
    s = json.load(open(STG + '/shots.json')); cap = {}
    for k, v in s.items():
        for x in v:
            if x.get('file'):
                cap[x['file']] = ('%s - taken %s on staging %s, signed in as %s, location %s, app time zone %s, browser time zone %s.'
                                  % (x['what'], x['takenAt'], x.get('version'), x['user'], x['location'], x['appTimeZone'], x['browserTimeZone']))
    return cap

def main():
    D = json.load(open(SC + '/DRAFTS-2026-12-22.json')); D2 = json.load(open(TP + '/DRAFTS-TECHPLAN-2026-12-22.json'))
    clash = set(D) & set(D2) | ({v['id'] for v in D.values() if v.get('id')} & {v['id'] for v in D2.values() if v.get('id')})
    if clash: raise SystemExit('REFUSED: the two draft sets overlap: %s' % sorted(clash, key=str))
    for k, v in D2.items():
        v['_set'] = 'techplan'; v['section_id'] = int(re.search(r'\((\d+)\)', v['section']).group(1)) if v['kind'] == 'NEW' else None
    for k, v in D.items():
        v['_set'] = 'source-check'; v['section_id'] = NEW_SECTION if v['kind'] == 'NEW' else None
    D.update(D2)
    st = json.load(open(STATE)) if os.path.exists(STATE) else {'uploads': {}, 'created': {}, 'updated': {}, 'moved': [], 'folder': None, 'run_added': [], 'reversioned': [], 'currency': None}
    save = lambda: json.dump(st, open(STATE, 'w'), indent=1)
    out('Ship To (FM) - TMS write of the 22 Dec 2026 source check (%s) - %s' % ('APPLY' if APPLY else 'DRY RUN, nothing written to TMS', NOW.isoformat(timespec='seconds')))
    ok, g = gates(); out('GATES:', json.dumps(g), '->', 'PASS' if ok else 'FAIL')
    if not ok: out('REFUSED: gates failed'); open(OUTF, 'w').write('\n'.join(lines) + '\n'); sys.exit(1)
    if OFFLINE and APPLY: out('REFUSED: --offline is for a dry run only'); sys.exit(2)
    ps = sys.argv[sys.argv.index('--plan-snapshot') + 1] if '--plan-snapshot' in sys.argv else None
    if OFFLINE and not ps: out('REFUSED: --offline needs --plan-snapshot'); sys.exit(2)
    t = None if OFFLINE else TMS(log_path=LOG)
    if ps and not APPLY:   # dry run only: a snapshot already taken today (the full one takes 10+ minutes); --apply always takes a fresh one
        snap = json.load(open(ps)); out('plan-time Rule 142 snapshot reused (dry run only):', os.path.relpath(ps, REPO))
        if OFFLINE: t = OfflineTMS(snap); out('OFFLINE DRY RUN: no TMS key in this container; case, folder and run-70 reads come from the 22 Dec morning TMS reads (tms-live-2026-12-22.json and the snapshot above), not from TMS now. --apply reads TMS live and takes a fresh snapshot.')
    else:
        snap = snapshot(f'results-snapshot-plan-{TAG}.json')
    items_by_case = collections.defaultdict(list)
    for i in snap['items'].values(): items_by_case[i['case']].append(i)
    tree = flat(t); top = [n for n in tree if n[0] == TOP][0]
    stg_folder = [n for n in tree if n[2] == TOP and n[1] == STG_NAME]
    cap = captions()
    changes = {k: v for k, v in D.items() if v['kind'] == 'CHANGE'}; news = {k: v for k, v in D.items() if v['kind'] == 'NEW'}
    plan_upd, refused, identical, uploads, moves = {}, [], [], [], []
    for k, c in changes.items():
        cid = int(c['id']); code, d = t.call('GET', '/cases/%d' % cid); live = (d or {}).get('data', d) if code < 300 else None
        if not live: refused.append((k, 'cannot read (HTTP %s)' % code)); continue
        why = []
        if live.get('deleted_at'): why.append('deleted in TMS')
        if str(live.get('created_by')) != str(ME): why.append('created by user %s (not ours: Rule 123/143 - ask first)' % live.get('created_by'))
        if str(live.get('updated_by')) != str(ME): why.append('last edited by user %s on %s' % (live.get('updated_by'), live.get('updated_at')))
        for v in t.versions(cid):
            ts = v.get('created_at')
            if str(v.get('created_by')) != str(ME) and ts and datetime.datetime.fromisoformat(ts) >= FIVE_DAYS:
                why.append('version %s by user %s on %s' % (v.get('version_no'), v.get('created_by'), ts))
        if live.get('automation_status') == 3: why.append('TMS flags it Automated (Rule 71)')
        res_items = [i for i in items_by_case.get(cid, []) if i.get('latest') or i.get('results') or i.get('status') not in (None, 3)]
        if res_items: why.append('has a result or status in run(s) %s' % sorted({i['run'] for i in res_items}))
        if c.get('pictures_pending'): why.append('staging pictures not taken yet: %s' % ', '.join(c['pictures_pending']))
        for p in c.get('before_pictures', []):
            if not os.path.exists(STG + '/' + p['file']): why.append('picture file missing ' + p['file'])
        if why: refused.append((k, '; '.join(why))); continue
        new = {x: live[x] for x in FIELDS if x in live}
        new.update(title=c['title'], preconditions=c['preconditions'], steps=c['steps'], expected=c['expected'])
        if c.get('refs') and c['refs'] != (live.get('refs') or ''): new['refs'] = c['refs']   # Rule 134: refs change with the case
        pics = [p for p in c.get('before_pictures', []) if p['name'] not in st['uploads']]
        uploads += [(k, p['name'], p['file']) for p in pics]
        diff = [f for f in TEXT if plain(live.get(f)) != plain(new[f])] + (['refs'] if new.get('refs') != live.get('refs') else []) + (['before pictures (%d)' % len(c['before_pictures'])] if c.get('before_pictures') else [])
        if c.get('move_to') and (not stg_folder or live.get('section_id') != stg_folder[0][0]): moves.append((k, cid, live.get('section_id')))
        if not diff: identical.append((k, cid)); continue
        plan_upd[k] = (cid, live, new, diff)
    json.dump({k: v[1] for k, v in plan_upd.items()}, open(H + f'/before-copy-{TAG}.json', 'w'), indent=1, ensure_ascii=False)
    # creates: reuse the design pictures attached on C10006534
    ref = t.case(10006534); ref = ref.get('data', ref); ids = dict(re.findall(r'<img src="/api/v1/attachments/(\d+)" alt="([^"]+)"', ref['preconditions'] or ''))
    by_name = {v: k for k, v in ids.items()}
    plan_cre = {}
    existing_titles = {}
    for sid in sorted({c['section_id'] for c in news.values()}):
        existing_titles[sid] = {x.get('title') for x in t.get_all('/projects/%d/cases' % PROJECT, {'section_id': sid})}
    for k, c in news.items():
        if k in st['created']: continue
        if c['title'] in existing_titles[c['section_id']]: refused.append((k, 'a case with this title already exists in section %d' % c['section_id'])); continue
        if c['_set'] == 'techplan':   # no design pictures named in these drafts
            plan_cre[k] = dict(title=c['title'], preconditions=c['preconditions'], steps=c['steps'], expected=c['expected'], refs=c.get('refs') or '', _section=c['section_id'])
            continue
        want = ['st-p05-tax-on-1-new.png', 'st-p05-tax-on-2-new.png']; miss = [w for w in want if w not in by_name]
        if miss: refused.append((k, 'design picture not found on C10006534: %s' % miss)); continue
        pre = c['preconditions'] + '<p><strong>Attached pictures</strong></p>' + ''.join('<p>%s</p><p><img src="/api/v1/attachments/%s" alt="%s" /></p>' % (w, by_name[w], w) for w in want)
        plan_cre[k] = dict(title=c['title'], preconditions=pre, steps=c['steps'], expected=c['expected'], refs=c.get('refs') or '', _section=c['section_id'])
    run70 = {i['case_id']: i for i in t.get_all('/runs/%d/items' % RUN)}
    reversion = [v[0] for v in plan_upd.values() if v[0] in run70 and not run70[v[0]].get('latest_result') and run70[v[0]].get('current_status') in (None, 3)]
    pinned_elsewhere = sorted({i['run'] for k, v in plan_upd.items() for i in items_by_case.get(v[0], []) if i['run'] != RUN})
    desc = top[3] or ''
    new_desc = re.sub(r'Test cases are current as of \d\d/\d\d/\d{4}\.[^<]*?update the test cases first\.', CURRENCY, desc) if 'Test cases are current as of' in desc else (desc + ('\n\n' if desc else '') + CURRENCY)
    # ---------------- print the plan
    out('\nCOUNTS: update %d (of %d drafted) | create %d (of %d) | identical %d | refused %d | move to "%s" %d | uploads %d' % (
        len(plan_upd), len(changes), len(plan_cre), len(news), len(identical), len(refused), STG_NAME, len([m for m in moves if m[0] in plan_upd]), len(uploads)))
    out('\nREFUSED (listed, not written):'); [out('  %-9s %s' % r) for r in refused] or out('  none')
    out('\nUPDATES (case, fields that change):'); [out('  C%-9s %s' % (cid, ', '.join(diff))) for k, (cid, live, new, diff) in plan_upd.items()]
    out('\nSKIP IDENTICAL:', ' '.join('C%s' % c for _, c in identical) or 'none')
    out('\nCREATES (folder, draft, title, held?):'); [out('  %s %-9s "%s"%s' % (v['_section'], k, v['title'], '  [HELD: ' + re.search(r'AUTOMATION: HOLD - ([^<]*)', v['expected']).group(1)[:90] + ']' if 'AUTOMATION: HOLD' in v['expected'] else '')) for k, v in plan_cre.items()]
    out('\nFOLDER "%s" under %d: %s' % (STG_NAME, TOP, 'exists (id %s)' % stg_folder[0][0] if stg_folder else 'MISSING - will be created'))
    out('MOVES into it (only cases written in this run):'); [out('  C%s from section %s' % (cid, sec)) for k, cid, sec in moves if k in plan_upd] or out('  none')
    out('  staging cases refused this run (stay where they are until their pictures exist): %s' % (' '.join(k for k, _ in refused if D.get(k, {}).get('move_to')) or 'none'))
    out('\nBEFORE PICTURES to upload:'); [out('  C%s %s <- %s | %s' % (k, n, f, cap.get(f, 'NO CAPTION'))) for k, n, f in uploads] or out('  none')
    out('\nRUN 70 (currently %d items): add new cases after create %s; update-version (no result, Untested) %s' % (len(run70), list(plan_cre) or 'none', ['C%s' % c for c in reversion] or 'none'))
    out('  other runs holding written cases keep their pinned versions, untouched: %s' % (pinned_elsewhere or 'none'))
    out('\nCURRENCY NOTE on %d: %s' % (TOP, 'unchanged' if new_desc == desc else 'set to "%s"' % CURRENCY))
    out('\nRule 142 plan-time snapshot: %d cases, %d runs, %d items, items with a result: %d' % (len(snap['cases']), len(snap['runs']), len(snap['items']),
        sum(1 for i in snap['items'].values() if i.get('latest') or i.get('results'))))
    res = {'mode': 'apply' if APPLY else 'dry-run', 'gates': g, 'refused': refused, 'identical': identical,
           'updates': {k: {'id': v[0], 'fields': v[3]} for k, v in plan_upd.items()}, 'creates': list(plan_cre), 'uploads': uploads,
           'folder_exists': bool(stg_folder), 'moves': [m for m in moves if m[0] in plan_upd], 'run70': {'items': len(run70), 'reversion': reversion},
           'pinned_elsewhere': pinned_elsewhere, 'currency_note_changes': new_desc != desc}
    if not APPLY:
        out('\nDRY RUN: nothing written to TMS.'); open(OUTF, 'w').write('\n'.join(lines) + '\n')
        json.dump(res, open(H + f'/dryrun-plan-{TAG}.json', 'w'), indent=1, default=str); return
    # ================================================================ APPLY
    if not os.path.exists(H + f'/photo-before-{TAG}.json'):
        photo(t, f'photo-before-{TAG}.json'); snapshot(f'results-snapshot-before-{TAG}.json')
    before = json.load(open(H + f'/photo-before-{TAG}.json')); problems = []
    def upload(path, name):
        with open(path, 'rb') as fh:
            r = t.s.post(t.base + '/projects/%d/case-images' % PROJECT, files={'file': (name, fh, 'image/png')}, timeout=180)
        d = r.json() if r.content else {}; d = d.get('data', d) or {}; t.log('upload_case_image', name, r.status_code, str(d.get('id')))
        if r.status_code >= 300 or not d.get('id'): raise SystemExit('upload failed %s %s' % (name, r.status_code))
        return d['id']
    if not stg_folder and not st['folder'] and any(m[0] in plan_upd for m in moves):
        code, d = t.create_section(PROJECT, STG_NAME, parent_id=TOP, description='Cases that run on staging against records and "before" pictures made there before Ship To reached staging (Rule 151).')
        d = (d or {}).get('data', d) or {}
        if code >= 300 or not d.get('id'): raise SystemExit('folder create failed %s' % code)
        st['folder'] = d['id']; save()
    folder_id = stg_folder[0][0] if stg_folder else st['folder']
    for k, (cid, live, new, diff) in plan_upd.items():
        if k in st['updated']: continue
        now = t.case(cid); now = now.get('data', now)
        if now.get('updated_at') != live.get('updated_at') or str(now.get('updated_by')) != str(ME):
            problems.append((k, 'changed since the plan: not written')); continue
        pre = new['preconditions']
        for p in D[k].get('before_pictures', []):
            if p['name'] not in st['uploads']: st['uploads'][p['name']] = upload(STG + '/' + p['file'], p['name']); save()
            pre = pre.replace('<p>%s</p>' % p['name'], '<p>%s</p><p>%s</p><p><img src="/api/v1/attachments/%s" alt="%s" /></p>' % (p['name'], e(cap.get(p['file'], '')), st['uploads'][p['name']], p['name']), 1)
        new['preconditions'] = pre
        code, _ = t.update_case(cid, case_payload(**new)); b = t.case(cid); b = b.get('data', b)
        okv = code < 300 and all(plain(b.get(x)) == plain(new.get(x)) for x in TEXT) and all(b.get(x) == new.get(x) for x in FIELDS if x not in TEXT)
        okv &= (b.get('preconditions') or '').count('<img') == (new['preconditions']).count('<img')
        t.log('verify_update', cid, code, '%s OK v%s' % (k, b.get('version_no')) if okv else '%s MISMATCH' % k)
        if not okv: problems.append((k, 'read-back mismatch')); continue
        st['updated'][k] = cid; save()
        if D[k].get('move_to') and folder_id and b.get('section_id') != folder_id:
            code, _ = t.move_case(cid, folder_id); b2 = t.case(cid); b2 = b2.get('data', b2)
            if code >= 300 or b2.get('section_id') != folder_id: problems.append((k, 'move failed %s' % code))
            else: st['moved'].append(cid); save()
    for k, body in plan_cre.items():
        if k in st['created']: continue
        body = dict(body); sec = body.pop('_section')
        code, d = t.create_case(sec, case_payload(template=1, priority=2, type=7, test_layer=1, **body)); d = (d or {}).get('data', d) or {}
        if code >= 300 or not d.get('id'): problems.append((k, 'create %s' % code)); continue
        st['created'][k] = d['id']; save(); got = t.case(d['id']); got = got.get('data', got)
        miss = [x for x in TEXT if plain(got.get(x)) != plain(body[x])] + (['section'] if got.get('section_id') != sec else []); t.log('verify_create', d['id'], 200, 'OK' if not miss else 'MISMATCH %s' % miss)
        if miss: problems.append((k, d['id'], miss))
    items_now = {i['case_id']: i for i in t.get_all('/runs/%d/items' % RUN)}
    add = [c for c in st['created'].values() if c not in items_now and c not in st['run_added']]
    if add:
        code, d = t.call('POST', '/runs/%d/items' % RUN, {'selection': {'mode': 'ids', 'case_ids': add}}); t.log('run_add_items', RUN, code, json.dumps(add))
        if code >= 300: raise SystemExit('run add failed %s' % code)
        st['run_added'] += add; save()
    rv = [cid for cid in st['updated'].values() if cid in items_now and not items_now[cid].get('latest_result') and items_now[cid].get('current_status') in (None, 3) and cid not in st['reversioned']]
    if rv:
        code, d = t.call('POST', '/runs/%d/items/update-version' % RUN, {'case_ids': rv}); t.log('update_run_item_versions', RUN, code, json.dumps(rv))
        if code < 300: st['reversioned'] += rv; save()
    if new_desc != desc and not st['currency']:
        code, _ = t.update_section(TOP, description=new_desc); st['currency'] = code; save()
    after = photo(t, f'photo-after-{TAG}.json'); snapshot(f'results-snapshot-after-{TAG}.json')
    cmp_ = subprocess.run([sys.executable, T + '/tms_results_snapshot.py', 'compare', H + f'/results-snapshot-before-{TAG}.json', H + f'/results-snapshot-after-{TAG}.json'], capture_output=True, text=True)
    touched = {str(c) for c in list(st['updated'].values()) + st['run_added']}
    bi, ai = before['run70_items'], after['run70_items']
    changed_outside = {c: (bi.get(c), ai.get(c)) for c in set(bi) | set(ai) if bi.get(c) != ai.get(c) and c not in touched}
    runs_changed = [r for r, v in before['runs'].items() if r != str(RUN) and after['runs'].get(r) != v]
    results_lost = [c for c, v in bi.items() if v.get('latest_result') and (ai.get(c) or {}).get('latest_result') != v.get('latest_result')]
    tree_lost = sorted({tuple(x[:3]) for x in before['tree']} - {tuple(x[:3]) for x in after['tree']})
    res['applied'] = {k: st[k] for k in ('created', 'updated', 'moved', 'folder', 'run_added', 'reversioned', 'currency')}; res['problems'] = problems
    res['rule142'] = {'changed_outside': changed_outside, 'other_runs_changed': runs_changed, 'results_lost': results_lost, 'tree_lost': tree_lost,
                      'snapshot_compare_exit': cmp_.returncode, 'snapshot_compare_tail': cmp_.stdout[-1500:]}
    out('\nAPPLIED:', json.dumps(res['applied'], default=str)); out('problems:', problems or 'none'); out('Rule 142:', json.dumps(res['rule142'], default=str)[:3000])
    json.dump(res, open(H + f'/result-{TAG}.json', 'w'), indent=1, default=str); open(OUTF, 'w').write('\n'.join(lines) + '\n')
    if problems or changed_outside or results_lost or runs_changed or tree_lost: sys.exit('STOP: see problems / Rule 142 above - restore and tell the QA lead')

if __name__ == '__main__':
    main()
