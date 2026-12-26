"""fetch_run70.py — Ship To, TMS run 70: read the whole run live (items + case text, in parallel) and write items.json, one plain-text sheet per
section (sections/NN-name.txt) and PLAN.csv (which site / group each test runs in and what it needs). Reads only; safe to repeat. ~20 s.
Usage: python3 build/ship-to/run70/fetch_run70.py   (raw case bodies stay in /tmp/claude-0/shipto/bodies)"""
import csv, collections, time, concurrent.futures as cf, html, json, os, re, subprocess
os.chdir(os.path.dirname(os.path.abspath(__file__))); T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'
RAW = '/tmp/claude-0/shipto/bodies'; os.makedirs(RAW, exist_ok=True)
ST = {1: 'Passed', 2: 'Blocked', 3: 'Untested', 4: 'Retest', 5: 'Failed', 6: 'Skipped'}
def g(p):   # "too many requests" has no "data": wait and ask again (26 Dec 2026)
    for k in range(9):
        r = subprocess.run(['curl', '-s', '--max-time', '40', '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json', B + p], capture_output=True, text=True)
        try:
            d = json.loads(r.stdout)
            if 'data' in d or 'id' in d: return d
        except Exception: pass
        time.sleep(2 + 3 * k)
    raise SystemExit('TMS did not answer ' + p)
items, n = [], 1
while True:
    d = g(f'/runs/70/items?per_page=200&page={n}')['data']; items += d; n += 1
    if len(d) < 200: break
def body(i): d = g(f"/cases/{i['case_id']}"); d = d.get('data', d); json.dump(d, open(f"{RAW}/{i['case_id']}.json", 'w')); return d
with cf.ThreadPoolExecutor(8) as ex: C = dict(zip([i['case_id'] for i in items], ex.map(body, items)))
def f(s): return re.sub(r'\n\s*\n+', '\n', re.sub(r'[ \t]+', ' ', html.unescape(re.sub(r'<[^>]+>', '', re.sub(r'<img[^>]*>', '[img]', re.sub(r'<li[^>]*>', '\n - ', re.sub(r'</(p|ul|ol|h\d)>|<br ?/?>', '\n', s or ''))))))).strip()
SIXTEEN = {10005550, 10005551, 10005564, 10005596, 10005605, 10005635, 10005658, 10005676, 10005677, 10005678, 10005771, 10005779, 10007825, 10007826, 10007838, 10007839, 10007905, 10007906}
def plan(i):
    c = C[i['case_id']]; P = f(c['preconditions']); S = f(c['steps']); E = f(c['expected']); sec = i['section_id']; st = ST.get(i['current_status'])
    m = re.search(r'AUTOMATION:[^\n]*', E); mark = m.group(0)[12:] if m else ''; hold = not mark.startswith('READY')
    if st == 'Skipped': grp, site = 'Z retired', '-'
    elif i['case_id'] in SIXTEEN: grp, site = 'G2 in my test browser (his yes 23 Dec)', ('qb1' if i['case_id'] in (10005771, 10007838, 10007839, 10007905, 10007906) else 'sv13430')
    elif re.search(r'runs on staging against records', mark): grp, site = 'F after release', 'staging'
    elif 'Not available on Build' in mark or (st == 'Retest' and hold): grp, site = 'E waiting', 'sv13430'   # 23 Dec: a Retest whose marker is READY can run now
    elif sec == 10000183: grp, site = 'D QuickBooks', 'qb1'
    elif hold: grp, site = 'G cannot be done by hand', ('qb1' if re.search('QuickBooks', i['title']) else 'sv13430')   # QA lead 23 Dec: anything QuickBooks on qb1, all else on sv13430
    elif sec == 10000184: grp, site = 'C2 AccountingHub', 'sv13430'
    elif sec == 10000185: grp, site = 'C3 customer portal', 'sv13430'
    elif sec == 10000186: grp, site = 'C4 Public API', 'sv13430'
    elif sec == 10000188: grp, site = 'B design', 'sv13430'
    else: grp, site = 'A main', 'sv13430'
    need = [k for k, p in {'phone': r'\bphone\b|390 pixels', 'US address/location': r'United States', 'limited role': r"role (?:does not|doesn.t) have|without '|has no '", 'legacy invoice': r'legacy', 'printed document': r'PDF|print', 'second tab': r'second (?:browser|tab)'}.items() if re.search(p, P + ' ' + S, re.I)]
    return dict(run_test=i['id'], case=i['case_id'], section=i['section_name'], title=i['title'], status=st, group=grp, site=site, needs=' + '.join(need), marker=mark[:140], story=re.match(r'SV-\d+', c['refs'] or '').group(0) if re.match(r'SV-\d+', c['refs'] or '') else '')
rows = [plan(i) for i in items]
json.dump([{k: i[k] for k in ('id', 'case_id', 'section_id', 'section_name', 'title', 'current_status', 'version_no', 'display_order')} for i in items], open('items.json', 'w'), indent=0)
with open('PLAN.csv', 'w', newline='') as fh: w = csv.DictWriter(fh, rows[0].keys()); w.writeheader(); w.writerows(rows)
by = collections.OrderedDict()
for i in items: by.setdefault(i['section_name'], []).append(i)
for x in os.listdir('sections'): os.remove('sections/' + x)
for n, (s, L) in enumerate(by.items(), 1):
    open('sections/%02d-%s.txt' % (n, re.sub(r'[^A-Za-z0-9]+', '-', s)[:50]), 'w').write('\n'.join('### item %d · case %d · %s\nPRE:\n%s\nSTEPS:\n%s\nEXPECTED:\n%s\n' % (i['id'], i['case_id'], i['title'], f(C[i['case_id']]['preconditions']), f(C[i['case_id']]['steps']), f(C[i['case_id']]['expected'])) for i in L))
print(len(items), 'tests'); [print(f'  {k:28}{v}') for k, v in sorted(collections.Counter(r['group'] + ' @ ' + r['site'] for r in rows).items())]
print('needs', dict(collections.Counter(x for r in rows for x in r['needs'].split(' + ') if x)))
