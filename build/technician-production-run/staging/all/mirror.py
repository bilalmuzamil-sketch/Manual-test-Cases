#!/usr/bin/env python3
"""mirror.py [staging2 | staging2-dry] — makes the Staging copy of the test-site machinery, so that the files of the test-site round stay exactly as they are and every repair made there is taken over: e2e-stg/ (scripts) and staging/all/gen/ (words, plan, queue, posting). Both are made again at every start and are never committed. What is exchanged: the two real shops, the sign-in and set-up files, the folder of the round, and (when <round>/people.json is there, written by 111-people on Staging) the names of the shop's own technicians. The round staging2-dry is the offline proof (standin.py, check_all.py): it has folders of its own (e2e-stg-dry/, gen-dry/) and never touches a round that runs. Every exchange must be found, else it stops: then the test-site file was changed and the line here needs a look."""
import json, os, re, shutil, sys
H = os.path.dirname(os.path.abspath(__file__)); T = os.path.abspath(H + '/../..'); RD = sys.argv[1] if len(sys.argv) > 1 else 'staging2'; R = f'/tmp/claude-0/tp/final/{RD}'; DR = '-dry' if RD.endswith('-dry') else ''; G = H + '/gen' + DR; X = T + '/e2e-stg' + DR; os.makedirs(R, exist_ok=True)
SHOP = {'South Dallas Service Center': 'Staging Heavy Duty - 9919', 'Fort Worth Fleet Center': 'Staging Lethbridge - 4310'}; P = json.load(open(R + '/people.json')) if os.path.exists(R + '/people.json') else {}; W0 = {c['id']: ' '.join(c['pre']) for c in json.load(open(T + '/final/cases.json')) if c['id'] in ('10008160', '10006351', '10006229')}; name = lambda i, r: re.search(r, W0[i]).group(1); WHO = {name('10008160', r'Pick the technician (\w+ \w+)'): P.get('big'), name('10006351', r'the technician (\w+ \w+) has finished'): P.get('sort'), name('10006229', r'is (\w+ \w+)\.'): P.get('oldline')}   # the names the tests use for the test site's technicians -> the ones on Staging
bad = []
def swap(t, name, pairs):
    for a, b in pairs:
        if a not in t: bad.append(f'{name}: not found: {a[:90]}')
        t = t.replace(a, b)
    return t
def world(t, ts):
    for a, b in SHOP.items(): t = t.replace(a, b)
    for a, b in WHO.items():
        if b: t = t.replace(a, re.sub(r"[^A-Za-z0-9 .-]", lambda m: '\\u%04x' % ord(m.group()) if ts else m.group(), b) if ts else json.dumps(b, ensure_ascii=False)[1:-1])
    return t
for d in (X, G): shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
os.makedirs(X + '/tests'); SET, USR = '/tmp/claude-0/tp/setup.json', '/tmp/claude-0/tp/users.json'; S1, U1 = R + '/setup.json', R + '/users.json'
OWN = {'data.ts': [(SET, S1)], 'users.ts': [(USR, U1)], 'special3.ts': [('/tmp/claude-0/tp/prep-', R + '/prep-')], 'place.ts': [('/../final/locs.json', f'/../staging/all/gen{DR}/locs.json'), ('|South|Fort)', '|Staging)')], 'final-run.ts': [('tpns-f${k}-state', 'tpns-s${k}-state')],
       'round.ts': [("import { staging } from '../staging/e2e/special-stg.js';", "import { stagingAll } from './special-all.js';"), ('...staging })', '...stagingAll })'), ('/../final/cases.json', f'/../staging/all/gen{DR}/cases.json')],
       'rules3.ts': [('|Test-SV-13755 [\\w ]*Tech|', '|Test-SV-13755 [\\w ]*Tech|' + ''.join(re.sub(r'[^A-Za-z0-9 -]', '.', n) + '|' for n in P.get('all', [])))], 'tests/04-roles.spec.ts': [(SET, S1), (USR, U1)], 'tests/101-setup.spec.ts': [(SET, S1), (USR, U1)], 'tests/95-flow.spec.ts': [(USR, U1), ('/tmp/claude-0/tp/final/flow', R + '/flow')], 'tests/94-plan.spec.ts': [("F + '../cases.json'", "F + 'old-cases.json'")], 'fakeapi.ts': [("if (u === '/api/work-orders/lines/create') {", "if (u === '/api/work-orders/canned-lines/create-from-line') return { data: { canned_line_id: id() } }; if ((r = u.match(/^\\/api\\/work-orders\\/([^/]+)\\/lines\\/create-from-canned-line$/))) { const l = { ID: id(), assigned_techs: [] }; wos[r[1]].lines.push(l); return { data: { line_id: l.ID } }; } if (u === '/api/work-orders/lines/create') {")], 'tests/90-dry.spec.ts': [("'/tmp/claude-0/tp/final/dry'", f"'{R}/dry'")]}
for f in sorted(x for x in os.listdir(T + '/e2e') if x.endswith('.ts')) + ['tests/' + f for f in ('04-roles', '100-final', '101-setup', '81-shop-make', '82-shop-accept', '83-shop-loc', '85-shop-clock', '90-dry', '94-plan', '95-flow') for f in [f + '.spec.ts']]:
    open(f'{X}/{f}', 'w').write(world(swap(open(f'{T}/e2e/{f}').read(), f, OWN.get(f, [])), True))
for f in ('pdfmarks.py',): shutil.copy(f'{T}/e2e/{f}', X)
for f in ('special-all.ts', 'tests/110-standing.spec.ts', 'tests/111-people.spec.ts'): open(f'{X}/{f}', 'w').write(open(f'{H}/{os.path.basename(f)}').read().replace('@ROUND@', R))
# words, places, times, holds
for f in ('cases.json', 'locs.json', 'dur.json', 'waitdev.json', 'items.json'): open(f'{G}/{f}', 'w').write(world(open(f'{T}/final/{f}').read(), False))
open(G + '/old-cases.json', 'w').write(world(open(T + '/cases.json').read(), False))
for f in ('judged.json', 'cleared.json', 'extra_notes.json'):   # written by hand while judging: they stay in this folder, the copy is a link
    if not os.path.exists(f'{H}/{f}'): open(f'{H}/{f}', 'w').write('[]\n' if f == 'cleared.json' else '{}\n')
    os.symlink(f'{H}/{f}', f'{G}/{f}')
if os.path.exists(R + '/START'): shutil.copy(R + '/START', G)
shutil.copy(T + '/final/tickets.csv', G)
O = json.load(open(H + '/not-on-staging.json')); hold = {i: w for i, w in json.load(open(T + '/final/hold.json')).items() if i not in O['no_longer_held']}; hold.update({i: 'the words of the test name records or a place of the test site: the QA lead decides how the result is written down' for i in O['words']}); json.dump(hold, open(G + '/hold.json', 'w'), indent=1)
# plan, queue, posting, reading the results: the same programs with another home
KF = ("K = f'{H}/final' if RD else H", f"K = '{G}'"); HD = "os.path.dirname(os.path.abspath(__file__))"
PY = {'final/plan.py': [(HD, f"'{G}'"), ('test-site tests', 'tests repeated on Staging')], 'final/sched.py': [('H = ' + HD, f"H = '{H}'"), ('min(3,', 'min(4,')], 'final/make_final_csv.py': [('H = ' + HD, f"H = '{G}'"), ('sys.path.insert(0, os.path.dirname(H))', f"sys.path.insert(0, '{T}')")], 'summary.py': [], 'looks.py': [("os.path.dirname(os.path.abspath(__file__)) + ('/final' if RD else '')", f"'{G}'")],
      'post_run90.py': [('H = ' + HD, f"H = '{T}'"), KF, ("RES = f'{K}/results'", f"RES = '{R}/results'"), ('app.staging.shopview.com, Staging Heavy Duty - 9919)', 'app.staging.shopview.com)'), ("if RD.startswith('staging')", 'if False')], 'post_failed90.py': [('H = ' + HD, f"H = '{T}'"), KF, ("f'{K}/results", f"f'{R}/results")]}
os.makedirs(R + '/results', exist_ok=True)   # outside git: the texts carry names of the shop's own people
for f, p in PY.items(): open(f'{G}/{os.path.basename(f)}', 'w').write(swap(open(f'{T}/{f}').read(), f, p))
print(f'mirror {RD}:', len(os.listdir(X)) - 1, 'scripts,', len(json.load(open(G + '/cases.json'))), 'tests, names of the shop:', 'from Staging' if P else 'not read yet'); [print('PROBLEM', b) for b in bad]; sys.exit(1 if bad else 0)
