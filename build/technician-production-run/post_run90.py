#!/usr/bin/env python3
"""post_run90.py — puts the Technician Production results of the QA site into TMS run 90 (Rules 122/130/148): one bullet per expected line with what was seen and its screenshot number, annotated pictures attached.
Passed only when EVERY expected line is "ok" (compared with the screen by the runner) or was looked at by hand and written in judged.json ({"<case>": {"<step>.<k>": "what was seen"}}). Failed / Blocked: post_hand.py.
Usage: python3 post_run90.py [--dry] [--only id,id] [--force]      (ledger results/posted.json stops double posting; hold.json = not to be posted yet, with the reason)"""
import glob, json, os, re, subprocess, sys, collections, fcntl
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor
H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(f'{H}/../..'); T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'; DRY = '--dry' in sys.argv; FORCE = '--force' in sys.argv
RD = os.environ.get('TP_ROUND', ''); K = f'{H}/final' if RD else H   # TP_ROUND=final1: the final round has its own words, judged.json, hold.json and ledger in final/, its results come from /tmp/claude-0/tp/final/<round>/out
ONLY = sys.argv[sys.argv.index('--only') + 1].split(',') if '--only' in sys.argv else None; RES = f'{K}/results'; os.makedirs(RES, exist_ok=True); PICS = f'/tmp/claude-0/tp/final/{RD}/pics' if RD else '/tmp/claude-0/tp-pics'; os.makedirs(PICS, exist_ok=True); LED = f'{RES}/posted.json'
KNOWN = {'--dry', '--force', '--only'}; BADARG = [a for i, a in enumerate(sys.argv[1:], 1) if a not in KNOWN and sys.argv[i - 1] != '--only']
if BADARG or not RD: sys.exit(__doc__ + '\nNothing posted: ' + (f'unknown option {BADARG}' if BADARG else 'TP_ROUND is not set (without it OLD results of before the final round would be written on top of the present ones: happened 30 Dec 2026 with "-h")'))
load = lambda f, d: json.load(open(f)) if os.path.exists(f) else d; posted = load(LED, {}); judged = load(f'{K}/judged.json', {}); HOLD = load(f'{K}/hold.json', {}); NOTES = load(f'{K}/extra_notes.json', {}); CASES = {c['id']: c for c in json.load(open(f'{K}/cases.json'))}
if RD:   # held: words changed after the scripts were made (hold_changed.json, start.sh), and first runs of new scripts until somebody looked at the pictures once (final/cleared.json)
    HOLD = {**load(f'/tmp/claude-0/tp/final/{RD}/hold_changed.json', {}), **{i: 'first run of a new script: look at its pictures once, then add the id to final/cleared.json' for i in load(f'{K}/firstrun.json', []) if i not in load(f'{K}/cleared.json', [])}, **HOLD}
    if RD.startswith('staging'): HOLD = {**{i: 'first run of a new Staging script: look at its pictures once, then add the id to final/cleared.json' for g in json.load(open(f'{H}/staging/queue.json')) if not g['name'].startswith('pages') for i in g['ids'] if i not in load(f'{K}/cleared.json', [])}, **HOLD}
sys.path.insert(0, f'{ROOT}/build/testing-tools')
def c(a):
    for _ in range(5):
        r = subprocess.run(['curl', '-s', '--max-time', '90', '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + a, capture_output=True, text=True)
        try: j = json.loads(r.stdout)
        except Exception: j = {'raw': r.stdout[:300]}
        if 'many requests' in str(j).lower(): __import__('time').sleep(8); continue
        return j
    return j
OFF = []; XP = load(f'{K}/extra_pics.json', {})
XM = load(f'{K}/extra_marks.json', {})
ICON = re.compile(r'\b(?:w_drop_up|arrow_drop_(?:up|down)|expand_(?:less|more)|chevron_(?:left|right)|more_vert|priority_high|check_circle|keyboard_double_arrow_\w+|unfold_\w+|calendar_today|edit_note)\b\s*')
def clean(o, exp):
    """29 Dec 2026: page text as the browser hands it over (icon names, a whole page) is not what a reader should get in a result: say what was there in words."""
    if not o: return o
    if 'No record matches these filters' in o and re.search(r'drop_up|Clear all filters', o): return 'the table says "No record matches these filters"'
    m = re.match(r'the page (/\S+) reads ', o)
    if m: return 'the page ' + m[1].rsplit('/', 1)[-1].replace('-', ' ') + ' is open'
    if o == 'the address was copied' and re.search(r'address bar|new tab|opens', exp): return 'the copied link was put into the address bar'
    return re.sub(r'\s+', ' ', ICON.sub('', o)).strip()
def cut(t, n): return t if len(t) <= n else t[:n].rsplit(' ', 1)[0] + ' …'
def one(d):
    j = json.load(open(f'{d}/result.json')); cid = j['id']
    if ONLY and cid not in ONLY: return
    if cid not in CASES: return ('not in cases.json yet, run make_cases.py', cid, [])
    cs = CASES[cid]
    if cid in posted and not FORCE: return
    if cid in HOLD: return ('held', cid, [HOLD[cid]])
    if j.get('stopped'): return ('stopped', cid, [j['stopped'][:120]])
    for l in j['lines']: l['boxes'] = XM.get(cid, {}).get(f"{l['step']}.{l['k']}") or l.get('boxes')   # places measured on the picture where the runner gave none (extra_marks.json)
    J = judged.get(cid, {}); L = j['lines']; want = sum(len(v) for v in cs['exp'].values()); bad = [f"{l['step']}.{l['k']}" for l in L if l['st'] != 'ok' and f"{l['step']}.{l['k']}" not in J]
    if want != len(L): return ('incomplete', cid, [want, len(L)])
    if bad: return ('open', cid, bad)
    jobs = []; pic = {}; k = 0
    for n in sorted({l['step'] for l in L}):
        f = f'{d}/step-{n}.png'
        if not os.path.exists(f): return ('no picture', cid, [n])
        k += 1; pic[n] = k; ls = [l for l in L if l['step'] == n]; marks = []
        for l in ls:
            rows = {}
            for b in l.get('boxes') or []:   # the cells of one row become one box
                if b[2] > 0 and b[3] > 0 and 0 <= b[1] < 7100: k0 = next((r for r in rows if abs(r - b[1]) < 12), b[1]); q = rows.get(k0); rows[k0] = b if not q else [min(q[0], b[0]), min(q[1], b[1]), max(q[0] + q[2], b[0] + b[2]) - min(q[0], b[0]), max(q[1] + q[3], b[1] + b[3]) - min(q[1], b[1])]
            marks += [(b, f"Step {n}: {cut(l['exp'], 150)}") for b in list(rows.values())[:4]]
            if (l.get('boxes') or []) and not rows: OFF.append((cid, n))
        lab = set(); args = []
        for b, t in marks[:14]: args += ['--mark', f"{b[0]},{b[1]},{b[2]},{b[3]}:good" + ':' + ('' if t in lab else t)]; lab.add(t)
        jobs.append((f, f'{PICS}/{cid}-Screenshot-{k}.png', f"Screenshot {k} · Step {n} · {'Staging' if j.get('site') == 'staging' else 'QA site sv13755'}: " + cut(' '.join(l['exp'] for l in ls), 170), args))
    if any(o[0] == cid for o in OFF): return ('marked place outside the picture', cid, [o[1] for o in OFF if o[0] == cid])
    for f, out, ttl, marks in jobs:
        if os.path.exists(out): os.remove(out)
        r = subprocess.run(['/usr/bin/python3', f'{ROOT}/build/testing-tools/annotate_v2.py', f, out, '--title', ttl, '--scale', '2'] + marks, capture_output=True, text=True)
        if not os.path.exists(out): return ('annotate failed', cid, [r.stderr[-300:]])
    for x in XP.get(cid, []): k += 1; o = f'{PICS}/{cid}-Screenshot-{k}.png'; __import__('shutil').copy(os.path.join(os.path.dirname(os.path.abspath(__file__)), x), o); jobs.append((x, o, '', []))   # extra evidence pictures (extra_pics.json), named in extra_notes.json
    bld = j.get('build')
    if not bld: return ('incomplete', cid, ['the test was stopped before its end: no version in the result'])
    when = datetime.fromtimestamp(os.path.getmtime(f'{d}/result.json'), timezone.utc).strftime('%d %b %Y, %H:%M UTC'); title = re.sub(r'^SV-\d+ - ', '', cs['title'])
    body = [f'Passed - {"Staging (app.staging.shopview.com, Staging Heavy Duty - 9919)" if j.get("site") == "staging" else "Technician Production test site (sv13755.qa.shopview.com)"}, build {bld}, {when}. The steps were followed on the screen and every expected result was checked.', f'- What the test checks holds: {title}. → Passed']
    for l in L:
        o = J.get(f"{l['step']}.{l['k']}") or clean(l.get('seen'), l['exp']); body.append(f"- Step {l['step']}: {l['exp'].rstrip('.')}. {('Seen: ' + cut(o, 260).rstrip('.') + '. ') if o else ''}→ Verified (Screenshot {pic[l['step']]})")
    if j.get('tag') and j.get('data', {}).get('wos'): body.append(f'- The records of this run carry the letter "{j["tag"]}" after the number in their names (every run makes its own records). They are at the location "{j["loc"]}"' + (f', work order{"s" if len(j["data"]["wos"]) > 1 else ""} {", ".join(str(w["number"]) for w in j["data"]["wos"][:6])}.' if j['data']['wos'][0].get('number') else '.'))
    for n in NOTES.get(cid, []): body.append(('- ' if re.match(r'Step \d+: ', n) else '- Note: ') + n)   # "Step 5: …" = more evidence for a step the test itself has; everything else is a note and new_qa_gate asks about it
    txt = '\n'.join(body); open(f'{RES}/{cid}.txt', 'w').write(txt + '\n')
    import new_qa_gate; why = new_qa_gate.check(cid, txt, j.get('notes', []))
    if why: return ('ask the QA lead first (Rule 171)', cid, why)
    if DRY: return ('DRY', cid, [k])
    r = c(['-X', 'POST', '-H', 'Content-Type: application/json', '--data', json.dumps({'status': 1, 'comment': txt, 'version': bld}), f"{B}/run-items/{j['item']}/results"])
    if 'id' not in r: return ('POST FAILED', cid, [str(r)[:200]])
    att = [c(['-X', 'POST', '-F', f'file=@{o};type=image/png', f"{B}/results/{r['id']}/attachments"]).get('id') for _, o, _, _ in jobs]; rec = {'item': j['item'], 'status': 1, 'result': r['id'], 'pictures': len(att), 'missing_att': sum(1 for a in att if not a), 'at': when, 'build': bld}
    with open(LED + '.lock', 'w') as lk: fcntl.flock(lk, fcntl.LOCK_EX); now = load(LED, {}); now[cid] = rec; json.dump(now, open(LED, 'w'), indent=1)
    return ('posted', cid, [len(att), rec['missing_att']])
best = {}
for f in glob.glob(f'/tmp/claude-0/tp/final/{RD}/out/*/*/result.json' if RD else '/tmp/claude-0/out/tp-*/*/result.json'):
    try: i = json.load(open(f))
    except Exception: continue
    if not i.get('lines') and not i.get('stopped'): continue
    if i['id'] not in best or os.path.getmtime(f) > os.path.getmtime(best[i['id']] + '/result.json'): best[i['id']] = os.path.dirname(f)
with ThreadPoolExecutor(3) as ex: out = [o for o in ex.map(one, best.values()) if o]
print(collections.Counter(o[0] for o in out)); print('marked place outside the picture:', sorted(set(OFF))) if OFF else None; [print(*o) for o in sorted(out) if o[0] not in ('posted', 'DRY')]
