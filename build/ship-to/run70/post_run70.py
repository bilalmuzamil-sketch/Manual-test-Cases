"""post_run70.py — 23 Dec 2026: put the engine's verified Ship To results into TMS run 70 (Rules 122/130/148): one bullet per expected line with its verdict and screenshot number, annotated pictures attached.
A test is posted as Passed only when EVERY expected line is "ok" (checked by a rule on the screen) or is in judged.json (looked at by hand: {"<case>": {"<step>.<k>": "what was seen"}}).
Failed / Blocked are written by hand with post_hand.py. Ledger results/posted.json stops double posting. Usage: python3 post_run70.py <section> [--dry] [--only id,id] [--force]"""
import csv, glob, json, os, re, subprocess, sys
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor
H = os.path.dirname(os.path.abspath(__file__)); STG = os.environ.get('ST_SITE') == 'staging'; HOST = 'app.staging.shopview.com' if STG else 'sv13430.qa.shopview.com'   # ST_SITE=staging: results of the Staging run (folders st-g…, own ledger)
BUILD = os.environ.get('ST_BUILD') or subprocess.run(f"curl -s -m 20 https://{HOST} | grep -oE 'v[0-9]+\\.[0-9.]+-[0-9a-f]+' | head -1", shell=True, capture_output=True, text=True).stdout.strip() or sys.exit('no build read from the site'); ROOT = os.path.abspath(f'{H}/../../..'); T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'
sec = sys.argv[1]; DRY = '--dry' in sys.argv; ONLY = sys.argv[sys.argv.index('--only') + 1].split(',') if '--only' in sys.argv else None
RES = f'{H}/results'; os.makedirs(RES, exist_ok=True); PICS = '/tmp/claude-0/st-pics'; os.makedirs(PICS, exist_ok=True); RND = os.environ.get('ST_ROUND', ''); RES = f'/tmp/claude-0/shipto/{RND}-results' if RND else RES; os.makedirs(RES, exist_ok=True); LED = f'{RES}/posted{"-" + RND if RND else "-staging" if STG else ""}.json'; SINCE = float(open(f'/tmp/claude-0/shipto/{RND}.start').read()) if RND else 0   # ST_ROUND=r29: a whole new run: own ledger, own judged-<round>.json, only results made after /tmp/claude-0/shipto/<round>.start
posted = json.load(open(LED)) if os.path.exists(LED) else {}; JF = f'{H}/judged{"-" + RND if RND else "-staging" if STG else ""}.json'; judged = json.load(open(JF)) if os.path.exists(JF) else {}   # what was seen on one site never counts for the other
plan = {r['case']: r for r in csv.DictReader(open(f'{H}/PLAN.csv'))}
def c(a):
    r = subprocess.run(['curl', '-s', '--max-time', '90', '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + a, capture_output=True, text=True)
    try: return json.loads(r.stdout)
    except Exception: return {'raw': r.stdout[:300]}
def cut(t, n): return t if len(t) <= n else t[:n].rsplit(' ', 1)[0] + ' …'
TYPED = re.compile(r'^(Name|Address 1|Address 2|City|ZIP/Postal Code|State/Province|Country|Contact Phone) (shows|reads) ')
HOLD = json.load(open(f'{H}/hold.json'))
ABS = re.compile(r'\b(shows? no|no longer|is not|are not|not listed|not shown|does not|is gone|hidden|nowhere|has no|have no|with no|opens no|no list|No )\b')
def one(d):
    j = json.load(open(f'{d}/result.json')); cid = j['id']
    if ONLY and cid not in ONLY: return
    if cid in HOLD: return ('held', cid, [HOLD[cid]])
    if j.get('stopped') or cid in posted and '--force' not in sys.argv: return
    if STG and any('a New Line window opened by itself' in n for n in j.get('notes', [])) and not os.path.exists(f'{H}/newline-ok-staging.json'): return ('waits for his word on the New Line window', cid, [])   # Rules 171, 176: the text does not say to close it; his answer is asked once for all
    BX = json.load(open(f'{H}/boxes-{sec}.json')).get(cid, {}) if os.path.exists(f'{H}/boxes-{sec}.json') else {}   # places marked by hand (shares of the picture's width): what the line speaks of, where the runner found no text to point at
    for l in j['lines']:
        if (b := BX.get(f"{l['step']}.{l['k']}")): W = int(subprocess.run(['identify', '-format', '%w', f"{d}/step-{l['step']}.png"], capture_output=True, text=True).stdout or 3200); l['box'] = [round(v * W) for v in b]; l['mark'] = True
    J = judged.get(cid, {}); L = j['lines']; bad = [f"{l['step']}.{l['k']}" for l in L if l['st'] != 'ok' and f"{l['step']}.{l['k']}" not in J]
    if bad: return ('open', cid, bad)
    case = json.load(open(glob.glob(f'{ROOT}/build/ship-to/e2e/cases/{sec}.json')[0])); cs = next(k for k in case if k['id'] == cid); want = sum(len(v) for v in cs['exp'].values())
    if want != len(L): return ('incomplete', cid, [want, len(L)])
    steps = sorted({l['step'] for l in L}); pic = {}; share = {}
    for i, n in enumerate(steps):  # typed fields: one picture of the filled window for the whole run of typing steps
        m = n
        for later in steps[i:]:
            if later != m and later != m + 1: break
            if all(TYPED.match(l['was']) for l in L if l['step'] == later): m = later
            else: break
        share[n] = m if all(TYPED.match(l['was']) for l in L if l['step'] == n) else n
    k = 0; jobs = []
    for n in steps:
        s = share[n]
        if s in pic: continue
        f = f'{d}/step-{s}.png'
        if not os.path.exists(f):
            alt = sorted(glob.glob(f'{d}/step-*.png'), key=lambda p: int(re.search(r'step-(\d+)', p).group(1))); alt = [p for p in alt if int(re.search(r'step-(\d+)', p).group(1)) >= s]
            if not alt: return ('no picture', cid, [s])
            f = alt[0]
        after = sorted(glob.glob(f'{d}/step-{s}[b-z].png'))   # 24 Dec 2026: "it is deleted / saved" is shown by the picture AFTER the confirm window, not by the window itself
        if after and any(re.search(r'is deleted|are deleted|no longer listed|change is saved and|become one|moves to|back to Complete', l['was']) for l in L if l['step'] == s): f = after[-1]
        k += 1; pic[s] = k; ls = [l for l in L if share[l['step']] == s]; marks = []
        for l in ls:
            if ABS.search(l['was'].replace('No Tax Agency', '')) and not l.get('mark'): continue   # nothing to point at: the line says something is NOT there
            if l.get('box') and l['step'] == s or (l.get('box') and TYPED.match(l['was'])): b = l['box']; marks += ['--mark', f"{b[0]},{b[1]},{b[2]},{b[3]}:good:Step {l['step']}: {cut(l['was'], 260 if cid >= '10008370' else 170)}"]
        ttl = f"Screenshot {k} · Step {ls[0]['step'] if ls[0]['step'] == s else str(ls[0]['step']) + '–' + str(s)} · " + ('Staging' if STG else 'Ship To test site') + ': ' + cut(' '.join(l['was'] for l in (ls[:2] if ls[0]['step'] == s else ls[-1:])), 150)
        out = f'{PICS}/{cid}-Screenshot-{k}.png'; jobs.append((f, out, ttl, marks[:12]))
    for f, out, ttl, marks in jobs:
        if os.path.exists(out): os.remove(out)
        r = subprocess.run(['/usr/bin/python3', f'{ROOT}/build/testing-tools/annotate_v2.py', f, out, '--title', ttl, '--scale', '2'] + marks, capture_output=True, text=True)
        if not os.path.exists(out): return ('annotate failed', cid, [r.stderr[-200:]])
    lg = '/tmp/claude-0/' + d.split('/')[4] + '.log'; vs = re.findall(r'app-version=(v[0-9.]+-[0-9a-f]+)', open(lg, errors='replace').read()) if STG and os.path.exists(lg) else []; bld = vs[-1] if vs else BUILD   # 26 Dec 2026: Staging got a new build in the middle of the run: each result names the build its own run opened
    when = datetime.fromtimestamp(os.path.getmtime(f'{d}/result.json'), timezone.utc).strftime('%d %b %Y, %H:%M UTC'); title = re.sub(r'^SV-\d+ - ', '', cs['title'])
    site = 'sv13430' if cid == '10005769' else plan.get(cid, {}).get('site', 'sv13430'); body = [f'Passed - {"Staging (app.staging.shopview.com)" if STG else f"Ship To test site ({site}.qa.shopview.com)"}, build {bld}, {when}. The steps were followed on the screen and every expected result was checked.', f'- What the test checks holds: {title}. → Passed']
    for l in L:
        o = J.get(f"{l['step']}.{l['k']}") or l.get('seen'); body.append(f"- Step {l['step']}: {l['exp'].rstrip('.')}. {('Seen: ' + o + ' ') if o else ''}→ Verified (Screenshot {pic[share[l['step']]]})")
    sx = 'x' + j['stamp']; body.append(f'- Names on the screenshots carry "{sx}" after the number, because every run makes its own records.')
    for n in j.get('notes', []):
        if 'slowed by ' in n and ' seconds' in n: body.append('- To see the short moment while the change is saving, the save was slowed by a few seconds in the test browser only.')
    for n in j.get('notes', []):
        if n.startswith('billed to another customer'): body.append('- Note: the work order was billed to another customer. For a user who cannot edit work orders, the Bill To line shows only when somebody else pays (that is how Bill To already works), so without this the first half of the line could not be seen.')
        if n.startswith('a part sale shows Create Invoice'): body.append('- Note: a part sale shows "Create Invoice" on its Finance tab, so that tab was opened first (the steps do not say it).')
        if n.startswith('merge question answered'): body.append('- Note: after Save the app asks "Would you like to merge with the already existing asset?"; Yes was clicked (the steps do not say it).')
        if n.startswith('picking a customer that has no asset'): body.append('- Note: picking a customer that has no asset opens the "New Asset" window by itself; it was closed with its X (existing behaviour).')
        if n.startswith('Require Review'): body.append('- Note: "Require Review Before Completion" was switched off for this test and switched on again right after it.')
        if n.startswith('Legacy invoice layout'): body.append('- Note: "Legacy invoice layout" was switched on for this test and off again right after it.')
        if n.startswith('paid: Sales Tax'): NOTE = '- Note: the invoices were also paid, because this report lists only paid and partially paid invoices.'; body.append(NOTE) if NOTE not in body else None
    EXTRA = {'the sync was made to fail': 'the sending was made to fail with a tax that is matched to nothing in QuickBooks. The report shows the invoice in its first row with the reason "Tax configuration is missing. Please ensure tax rates are properly mapped in QuickBooks."', 'mileage asked after the move': 'the other unit has no mileage yet, so the "Missing Details" window then asks for it; a number was typed and "Finish Work Order" clicked again (the steps do not say it).', 'the item is not greyed out while saving': 'while the Ship To is saving, "Create invoice" in the menu is not greyed out ("Print Work Order" beside it is), but clicking it does nothing: no window opens and no invoice is made.', 'after Add To Customer': 'right after the change is saved, two red messages show for a few seconds ("Not found" and "Failed to load vehicle data. Please try again."), although everything was saved. Staging, which has no Ship To, shows the same two messages, so this comes from the app as it is today and not from Ship To.', 'Print Work Order printed to a Letter page': 'the screenshot shows the printout itself, saved as a Letter page.', 'NOTE: made behind the screen: the New Work Order': 'the New Work Order window refuses a work order without an asset ("Asset is a required field"), so this one was made outside that window; everything after it was checked on the screen.', 'NOTE: the work order made by the API has no contact': 'a work order made by the Public API has no contact, and without a contact its Finance tab is greyed out, so the contact was picked first.', 'NOTE: seen in a window 700': 'seen in a window 700 pixels high (a small laptop). In a taller window all 25 lines fit, so nothing needs to scroll.', 'NOTE: the answer gives the customer by its id': 'the work order answer gives the customer by its id, not by its name (that is how the Public API already works); the id is the customer made for this test.', 'the street was made longer': 'the other customer was given a longer street than the test names, because the street in the test fits on one line and nothing would wrap.', '"Delete" first asks': '"Delete" first asks "Are you sure you want to delete this tax?"; its "Delete" was clicked (the steps do not say it).', "the first tab's Ship To list": "the first tab's Ship To list was opened just before the address was deleted in the second tab: the list is read again each time it opens, so a deleted address can be picked only from a list that was already open.", 'found with the "All" tab': 'the views open on Estimates with hundreds of cards, so the work order was found with the "All" tab and the search.', 'the list shows one page at a time': 'the list shows one page at a time, so the work order was found with the list search.'}
    for k0, v0 in EXTRA.items():
        if any(n.startswith(k0) for n in j.get('notes', [])): body.append('- Note: ' + v0)
    PREP = {'10005698': 'the work order a developer prepared for this test was used: S13430-20950 of "Test-SV-13430 Shop A". The new work order is S13430-25954; its Ship To is "Test-SV-13430 Hint", as on the paid one, and not the customer\'s default "Test-SV-13430 Yard".', '10006539': 'the work order a developer prepared for this test was used: S13430-21557 of "Test-SV-13430 S27 Shop", with the Ship To "Test-SV-13430 S27 Job Site" and the deleted tax "Test-SV-13430 S27 Gone". The new work order is S13430-25955. Its tax line reads "GST (5%)"; the new line costs nothing, so the amount is $0.00.'}
    if cid in PREP and not STG: body = [b for b in body if not b.startswith('- Names on the screenshots')] + ['- Note: ' + PREP[cid]]
    XN = f'{H}/extra_notes{"-staging" if STG else ""}.json'; body += ['- Note: ' + n for n in json.load(open(XN)).get(cid, [])] if os.path.exists(XN) else []  # notes true for one test only
    txt = '\n'.join(body); open(f'{RES}/{cid}.txt', 'w').write(txt + '\n')
    sys.path.insert(0, f'{ROOT}/build/testing-tools'); import new_qa_gate; why = new_qa_gate.check(cid, txt, j.get('notes', []))  # Rule 171: a new tester must pass it too
    if why: return ('ask the QA lead first (Rule 171)', cid, why)
    if DRY: return ('DRY', cid, [k])
    if '--retext' in sys.argv:
        r = c(['-X', 'PATCH', '-H', 'Content-Type: application/json', '--data', json.dumps({'comment': txt}), f"{B}/results/{posted[cid]['result']}"]); return ('retext', cid, [str(r)[:160]])
    r = c(['-X', 'POST', '-H', 'Content-Type: application/json', '--data', json.dumps({'status': 1, 'comment': txt, 'version': bld}), f"{B}/run-items/{j['item']}/results"])
    if 'id' not in r: return ('POST FAILED', cid, [str(r)[:200]])
    att = [c(['-X', 'POST', '-F', f'file=@{o};type=image/png', f"{B}/results/{r['id']}/attachments"]).get('id') for _, o, _, _ in jobs]
    posted[cid] = {'item': j['item'], 'result': r['id'], 'pictures': len(att), 'missing_att': sum(1 for a in att if not a), 'at': when}
    import fcntl  # two posting jobs at once lost nine lines of this record on 26 Dec: lock, read again, add, write
    with open(LED + '.lock', 'w') as lk: fcntl.flock(lk, fcntl.LOCK_EX); now = json.load(open(LED)) if os.path.exists(LED) else {}; now[cid] = posted[cid]; posted.update(now); json.dump(now, open(LED, 'w'), indent=1)
    return ('posted', cid, [len(att), posted[cid]['missing_att']])
SECT_IDS = {str(k['id']) for k in json.load(open(f'{ROOT}/build/ship-to/e2e/cases/{sec}.json'))}; ds = [os.path.dirname(f) for f in glob.glob(f'/tmp/claude-0/out/st-{os.environ.get("ST_GLOB", "g*") if STG else "s" + sec + "*"}/*/result.json') if not STG or (lambda m: m and m.group(1) in SECT_IDS)(re.search(r'/run-(\d+)-', f))]; ds = [d for d in ds if os.path.getmtime(f'{d}/result.json') > SINCE and not re.search(r'/st-g9[12][-/_a-z]', d)]; best = {}   # Staging: every run folder counts (ST_GLOB=v43* for runs with other names) (reruns are not named after the section)
for d in ds:
    i = json.load(open(f'{d}/result.json'))['id']; best[i] = max([best.get(i, d), d], key=lambda q: os.path.getmtime(f'{q}/result.json'))
with ThreadPoolExecutor(3) as ex: out = [o for o in ex.map(one, best.values()) if o]
import collections; print(collections.Counter(o[0] for o in out)); [print(*o) for o in out if o[0] not in ('posted', 'DRY')]
