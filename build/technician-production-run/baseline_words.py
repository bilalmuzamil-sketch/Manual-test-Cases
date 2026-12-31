#!/usr/bin/env python3
"""baseline_words.py — which Technician Production tests did another session change since a moment? (order of the QA lead, 31 Dec 2026)
  baseline_words.py save            reads every test of run 90 and every test of its library sections now and writes baseline/words.json (texts of title, set-up, steps, expected; the raw text too) with the time
  baseline_words.py compare         reads again and lists: words changed (old and new line) · only the "Last checked" / "AUTOMATION" line or formatting changed · new tests in the sections that are not in the run · tests gone; writes baseline/changed.json (ids with changed words)"""
import concurrent.futures as cf, datetime, hashlib, html, json, os, re, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); D = H + '/baseline'; os.makedirs(D, exist_ok=True); F = D + '/words.json'; T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'
def g(u):
    for _ in range(4):
        r = subprocess.run(['curl', '-s', '-m', '60', '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json', B + u], capture_output=True, text=True).stdout
        try: return json.loads(r)
        except Exception: pass
    sys.exit('no answer: ' + u)
def pages(u):
    n, out = 1, []
    while True:
        d = g(f'{u}{"&" if "?" in u else "?"}per_page=200&page={n}'); x = d.get('data', d); out += x
        if len(x) < 200: return out
        n += 1
SKIP = re.compile(r'^(Last checked|Partly checked|Not yet checked|AUTOMATION)')
def lines(h): return [y for y in (re.sub(r'\s+', ' ', html.unescape(x)).strip() for x in re.split(r'\n+', re.sub(r'<[^>]+>', '\n', h or ''))) if y]
def read():
    items = pages('/runs/90/items'); ids = {i['case_id'] for i in items}
    with cf.ThreadPoolExecutor(6) as ex: C = {d['id']: d for d in ex.map(lambda i: (lambda j: j.get('data', j))(g(f'/cases/{i}')), sorted(ids))}
    secs = sorted({c['section_id'] for c in C.values() if c.get('section_id')}); out = {}; extra = []
    for c in C.values(): out[str(c['id'])] = {'title': re.sub(r'^SV-\d+(, SV-\d+)* - ', '', c['title']), 'updated_at': c.get('updated_at'), 'status': c.get('status'), **{k: lines(c.get(k)) for k in ('preconditions', 'steps', 'expected')}, 'raw': hashlib.sha256(json.dumps([c.get(k) or '' for k in ('preconditions', 'steps', 'expected')]).encode()).hexdigest()[:16]}
    with cf.ThreadPoolExecutor(6) as ex: L = [x for s in ex.map(lambda s: pages(f'/projects/1/cases?section_id={s}'), secs) for x in s]
    return out, {str(x['id']): x['title'] for x in L if x['id'] not in ids}
def newest(after):
    """tests made after number `after` in any section (a new section of the feature shows here)"""
    out = []
    for n in range(1, 20):
        x = g(f'/projects/1/cases?per_page=100&page={n}&sort=-id')['data']; out += [(c['id'], c.get('refs'), c['title'][:90]) for c in x if c['id'] > after]
        if not x or x[-1]['id'] <= after: break
    return out
cases, others = read(); now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M UTC')
if sys.argv[1:] == ['save']: json.dump({'at': now, 'cases': cases, 'not_in_run': others, 'last_id': max(q for q, *_ in newest(max(int(x) for x in list(cases) + list(others))) or [(max(int(x) for x in list(cases) + list(others)),)])}, open(F, 'w'), ensure_ascii=False, indent=0); print('saved', now, len(cases), 'tests of the run;', len(others), 'in the sections but not in the run')
elif sys.argv[1:] == ['compare']:
    o = json.load(open(F)); a = o['cases']; ch, small = [], []; print('since', o['at'], 'until', now, '|', len(cases), 'tests')
    for i, c in cases.items():
        if i not in a: print('NEW IN THE RUN', i, c['title']); ch.append(i); continue
        b = a[i]; w = [k for k in ('title', 'preconditions', 'steps', 'expected') if ([x for x in c[k] if not SKIP.match(x)] if k != 'title' else c[k]) != ([x for x in b[k] if not SKIP.match(x)] if k != 'title' else b[k])]
        if w:
            ch.append(i); print('WORDS CHANGED', i, c['title'], '|', ', '.join(w), '|', c['updated_at'])
            for k in w:
                x, y = ([b[k]], [c[k]]) if k == 'title' else (b[k], c[k]); [print('   was:', l) for l in x if l not in y]; [print('   now:', l) for l in y if l not in x]
        elif c['raw'] != b['raw'] or c['status'] != b['status']: small.append(i)
    print('ONLY THE "LAST CHECKED" LINE, FORMAT OR STATUS CHANGED', len(small), small); print('GONE FROM THE RUN', [i for i in a if i not in cases]); print('NEW IN THE SECTIONS, NOT IN THE RUN', {i: t for i, t in others.items() if i not in o['not_in_run']})
    print('MADE SINCE THEN ANYWHERE', newest(o['last_id']))
    json.dump({'since': o['at'], 'at': now, 'changed': ch, 'small': small}, open(D + '/changed.json', 'w')); print('TO RUN AGAIN', len(ch), ','.join(ch))
else: sys.exit(__doc__)
