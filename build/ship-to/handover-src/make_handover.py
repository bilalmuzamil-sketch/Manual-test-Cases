#!/usr/bin/env python3
"""make_handover.py — builds build/ship-to/playwright/, the stand-alone Ship To Playwright suite handed to the automation engineer (28 Dec 2026).
Source of truth stays build/ship-to/e2e (steps) + build/bill-to/e2e/fixtures (sign-in, data, PDF); this copies them into one folder, takes out every path
of our machine, keeps only the tests in scope and writes one spec file per area. Never edit the output by hand: edit the source and run this again.
Scope = the kinds left out of the Bill To hand-over (Playwright playbook §A; QA lead 28 Dec 2026: "exclude similar test cases/folder as you excluded from bill to").
Usage: python3 make_handover.py   (reads ../report/staging-status.csv, ../e2e/cases/*.json)"""
import csv, glob, json, os, re, shutil, collections
H = os.path.dirname(os.path.abspath(__file__)); S = f'{H}/..'; E = f'{S}/e2e'; F = f'{S}/../bill-to/e2e'; O = os.environ.get('HANDOVER_OUT') or f'{S}/playwright'  # HANDOVER_OUT: build somewhere else while a proof pass uses the real folder
R = list(csv.DictReader(open(f'{S}/report/staging-status.csv'))); C = {}; SEC = {}
for f in sorted(glob.glob(f'{E}/cases/*.json')):
    for c in json.load(open(f)):
        if c['id'] not in C or os.path.basename(f) < '90': C.setdefault(c['id'], c); SEC.setdefault(c['id'], os.path.basename(f)[:2])
BEFORE = {k.split()[0] for k in json.load(open(f'{S}/stg/release-day-before.json'))}
# single tests with their own reason (each read, 28 Dec 2026)
ONE = {'10005698': ('developer', 'a paid work order that is reopened: ShopView itself does not offer it; it needs two actions at the same moment'),
       '10006539': ('developer', 'a paid work order that is reopened: ShopView itself does not offer it; it needs two actions at the same moment'),
       '10005594': ('developer', 'an address saved before the checks existed; the product cannot make one any more'),
       '10005659': ('manual', 'needs a second organization with its own sign-in'),
       '10005906': ('manual', 'needs a location that has no tax of its own, set up only for this test'),
       '10007900': ('manual', 'makes 505 work orders (about 25 minutes); cheaper by hand once per release'),
       '10005760': ('manual', 'needs an invoice made and paid on an earlier day; one run uses it up, and on the first day of a month the result differs'),
       '10005915': ('manual', 'needs an invoice and a credit of an earlier day; one run uses them up, and on the first day of a month the result differs'),
       '10005727': ('manual', 'a line about rounded corners and border colour is judged by eye'),
       '10005731': ('manual', 'compares the place of blocks on two printed invoices by eye'),
       '10007905': ('quickbooks', 'reads the credit memo in QuickBooks'), '10007906': ('quickbooks', 'reads the credit memo in QuickBooks'),
       '10005779': ('portal', 'reads the invoice data the customer portal uses')}
KIND = collections.OrderedDict([('design', 'Design — how it looks'), ('release', 'Release day (records made before the release)'), ('snapshot', 'Needed values saved before the release'), ('portal', 'Customer portal'), ('quickbooks', 'QuickBooks'),
        ('developer', 'Needed a developer, or a state the product cannot make'), ('manual', 'Better by hand (special set-up, very long, or judged by eye)'), ('connection', 'Special connection setting (offline, slowed, or a made-up server failure)'), ('timing', 'Depends on clicking within a split second')])
TRY = set(filter(None, os.environ.get('HANDOVER_TRY', '').split(',')))
def why(r):
    i = r['case']; c = C[i]; t = json.dumps(c, ensure_ascii=False); T = c['title']
    if TRY: return None if i in TRY else ('manual', 'not in this trial')  # HANDOVER_TRY=<ids>: a package with only these tests, to see whether an excluded test can be automated (Rule 183)
    if i in ONE: return ONE[i]
    if r['area'] == 'Design': return 'design', ''
    if r['area'] == 'Customer portal': return 'portal', ''
    if r['area'] == 'QuickBooks sync' or 'QuickBooks' in T or re.search('In QuickBooks,|QuickBooks company', t): return 'quickbooks', ''
    if re.search('On release day|made before the release', T): return 'release', ''
    if i in BEFORE or re.search('as (it did )?before Ship To|stay as before', T): return 'snapshot', ''
    if re.search('internet connection|no internet|no-connection', t) or re.search(r'fails|cannot load|did not save|not-created', T): return 'connection', ''
    if re.search("quick hands|before the Ship To change finishes|before that change finishes|still saving|has saved|Save clicked right after|Save right after|when Save follows|made right as it opens|using the Ship To just picked|uses the Ship To just picked|the Ship To just picked|right after a Ship To change|while a pick saves", t): return 'timing', ''
    return None
rows = []; keep = []
for r in R:
    w = why(r); rows.append({'case': r['case'], 'area': r['area'], 'title': re.sub(r'^SV-\d+ - ', '', C[r['case']]['title']), 'handover': 'no' if w else 'yes', 'kind': KIND[w[0]] if w else '', 'reason': (w[1] or KIND[w[0]]) if w else ''})
    if not w: keep.append(r['case'])
def solo(c):
    p = ' '.join(c['pre']); s = ' '.join(c['steps'])
    return bool(re.search(r'Legacy invoice layout"? is on', p) or 'Legacy invoice layout' in s or re.search('Require Review', p) or 'Internal Work Orders' in p or 'organization-wide default tax is set to' in p)
# ---- copy
keepdirs = {'node_modules', 'test-results', 'playwright-report', 'work', 'results', '.env'}
if os.path.isdir(O):
    for n in os.listdir(O):
        if n not in keepdirs: (shutil.rmtree if os.path.isdir(f'{O}/{n}') else os.remove)(f'{O}/{n}')
for d in ('fixtures', 'steps', 'tests', 'cases', 'ci'): os.makedirs(f'{O}/{d}', exist_ok=True)
for f in glob.glob(f'{F}/fixtures/*.ts'): shutil.copy(f, f'{O}/fixtures/')
shutil.copy(f'{H}/portable.ts', f'{O}/fixtures/portable.ts')
SKIP = {'reg.ts'}
def rewrite(n, t):
    t = t.replace("'../../bill-to/e2e/fixtures/", "'../fixtures/")
    t = re.sub(r"execFileSync\('pdftoppm', (\[.*?\])\)", r'pdftoppm(\1)', t); t = t.replace("x.vars.shot = f + '.png'", 'x.vars.shot = shotOf(f)')
    t = re.sub(r"execFileSync\('/usr/bin/python3', \[.*?\.\.\.L\.slice\(0, 4\)\]\);", '', t)
    t = re.sub(r"JSON\.parse\(execFileSync\('python3', \[.*?sheet_rows\.py`, (x\.vars\.file), (Object\.values\(x\.jobs\)\[0\]\.number)\], \{ maxBuffer: 1e8 \}\)\.toString\(\)\)", r'sheetRows(\1, \2)', t)
    t = t.replace("'/tmp/claude-0/shipto/design.lock'", 'LOCKFILE').replace("/staging/.test(APP) ? '/tmp/svapi/staging-key' : '/tmp/claude-0/shipto/api-key.txt'", '`${WORK}/public-api-key.txt`')
    t = t.replace('`/tmp/claude-0/shipto/', '`${WORK}/').replace("'/tmp/claude-0/shipto/' +", "WORK + '/' +").replace("'/tmp/claude-0/shipto'", 'WORK').replace("'/tmp/claude-0/shipto/x5604-b.png'", 'WORK + "/x5604-b.png"').replace("'/tmp/claude-0/shipto/x5604-a.png'", 'WORK + "/x5604-a.png"').replace("'/tmp/claude-0/shipto/us-location-tax.json'", 'WORK + "/us-location-tax.json"')
    t = re.sub(r"/staging/\.test\(process\.env\.BT_APP \|\| ''\) \? '/home/user/\S+' : '/home/user/[^']+'", '`${WORK}/quickbooks-records.json`', t); t = t.replace("`/tmp/qa-cookies/${/staging/.test(H.APP) ? 'stg-' : ''}st-orgb-state.json`", '`${WORK}/second-organization.json`').replace('sign-in state in /tmp/qa-cookies/st-orgb-state.json, never committed', 'its sign-in state is not part of this suite')
    t = re.sub(r"import \{ execFileSync \} from ['\"]child_process['\"];", '', t)
    if re.search(r'pdftoppm\(|shotOf\(|sheetRows\(|LOCKFILE|\bWORK\b', t): t = "import { WORK, LOCKFILE, pdftoppm, shotOf, sheetRows } from '../fixtures/portable.js';\n" + t
    return t
for f in sorted(glob.glob(f'{E}/*.ts')):
    n = os.path.basename(f)
    if n in SKIP or n == 'playwright.config.ts': continue
    open(f'{O}/steps/{n}', 'w').write(rewrite(n, open(f).read()))
left = [(os.path.basename(f), m) for f in glob.glob(f'{O}/steps/*.ts') for m in re.findall(r"[^\n]{0,60}(?:/tmp/|/home/user|execFileSync)[^\n]{0,60}", open(f).read())]
# ---- tests: one file per area
slug = lambda a: re.sub(r'[^a-z0-9]+', '-', a.lower().replace("'s", '')).strip('-')
NAMES = {'Not runnable by a manual tester': 'Checks sent straight to the server', 'Release day and what must not change': 'Country fields and lists that must not change', "Stefan's check list": 'Keyboard in the Ship To list'}
areas = collections.OrderedDict()
for r in R:
    if r['case'] in keep: areas.setdefault(NAMES.get(r['area'], r['area']), []).append(r['case'])
n = 0; M = []
for a, ids in areas.items():
    n += 1; nm = f'{n:02d}-{slug(a)}'; json.dump([{k: C[i][k] for k in ('id', 'item', 'title', 'pre', 'steps', 'exp')} for i in ids], open(f'{O}/cases/{nm}.json', 'w'), indent=1, ensure_ascii=False)
    L = [f"// {a} — {len(ids)} tests. The written set-up, steps and expected results are in ../cases/{nm}.json; each sentence is carried out by its step definition in ../steps.", "import { test } from '../fixtures/test.js'; import { cases, tms, written } from '../steps/suite.js';", f"const C = cases('{nm}');", '']
    for i in ids:
        t = re.sub(r'^SV-\d+ - ', '', C[i]['title']).replace("'", "\\'"); M.append([i, a, f'tests/{nm}.spec.ts', t.replace("\\'", "'"), 'yes' if solo(C[i]) else ''])
        L.append(f"test('{i} · {t} @c{i}{' @alone' if solo(C[i]) else ''}', tms(C['{i}']), written(C['{i}']));")
    open(f'{O}/tests/{nm}.spec.ts', 'w').write('\n'.join(L) + '\n')
for f in glob.glob(f'{H}/template/*') + glob.glob(f'{H}/template/.*'):
    if os.path.isfile(f): shutil.copy(f, O)
shutil.copy(f'{H}/suite.ts', f'{O}/steps/suite.ts'); shutil.copy(f'{H}/github-actions-example.yml', f'{O}/ci/')
w = csv.writer(open(f'{O}/TMS-MAPPING.csv', 'w', newline='')); w.writerow(['case', 'area', 'spec', 'title', 'runs alone']); w.writerows(M)
d = csv.DictWriter(open(f'{O}/handover-scope.csv', 'w', newline=''), fieldnames=list(rows[0])); d.writeheader(); d.writerows(rows)
print(len(rows), 'tests:', len(keep), 'in the suite,', len(rows) - len(keep), 'left out;', sum(1 for m in M if m[4]), 'run alone')
for k, v in KIND.items(): print(f"  {sum(1 for r in rows if r['kind'] == v):3d}  {v}")
print('machine paths left:', left[:10])
N = len(M); t = open(f'{O}/README.md').read(); open(f'{O}/README.md', 'w').write(t.replace('{{N}}', str(N))); print('tests in the package:', N)
