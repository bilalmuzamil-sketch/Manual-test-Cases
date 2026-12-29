#!/usr/bin/env python3
"""Is every test of a run build verified, AFTER its last text change? Reads only.
  checked_since_change.py <run> <out.json> [--walked walked.json] [--only id,id]
For each test: the version where today's "Last checked" line first stood, and any later version whose text (without the ending lines) differs.
VERIFIED · WALKED (seen by us, line not written: walked.json {id: {version, build, date}}) · REWORDED since the check · NEVER checked · NOT READY (marked hold / not available / expect fail) · RETIRED."""
import sys, re, json, html; sys.path.insert(0, 'build/bill-to-bv/tms')
from tms_client import TMS
from concurrent.futures import ThreadPoolExecutor
from collections import defaultdict
a = sys.argv; run, out = int(a[1]), a[2]; opt = lambda k: a[a.index(k) + 1] if k in a else None
walked = {int(k): v for k, v in json.load(open(opt('--walked'))).items()} if opt('--walked') else {}
only = {int(x) for x in opt('--only').split(',')} if opt('--only') else None
t = TMS(); un = lambda r: r.get('data', r) if isinstance(r, dict) else r
P = lambda s: re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', s or ''))).strip()
LINE = re.compile(r'Last checked against build (\S+) \(([^)]*)\) on (\d+/\d+/\d{4})')
def body(v):
    e = re.split(r'Last checked against build|Not yet checked against|AUTOMATION:', P(v.get('expected')))[0].strip()
    return {'title': P(v.get('title')), 'set-up': P(v.get('preconditions')), 'steps': P(v.get('steps')), 'expected': e}
def one(it):
    i = it['case_id']; c = un(t.call('GET', f'/cases/{i}')[1]); e = P(c['expected']); L = LINE.search(e); mark = (re.findall(r'AUTOMATION:\s*(.*)$', e) or ['none'])[-1]
    r = {'id': i, 'title': c['title'], 'version': c['version_no'], 'mark': mark[:120], 'checked': L.groups() if L else None, 'run': it['current_status'], 'result': (it.get('latest_result') or {}).get('created_at'), 'auto': c['automation_status'], 'by': c['created_by']}
    now = body(c); why = []
    if it['current_status'] == 6: r['group'] = 'RETIRED'; return r
    if L:
        n = c['version_no']; since = n
        while n > 1:                                   # back to where this exact line first stood
            n -= 1; v = un(t.call('GET', f'/cases/{i}/versions/{n}')[1])
            if L.group(0) not in P(v.get('expected')): break
            since = n; b = body(v); why = [k for k in now if b[k] != now[k]]   # text when the check was written against text now; changed and changed back = same
        r['line since version'] = since
    if i in walked and walked[i]['version'] == c['version_no']: r['group'] = 'WALKED'; r['walk'] = walked[i]
    elif not L: r['group'] = 'NEVER'
    elif why: r['group'] = 'REWORDED'; r['changed'] = why
    else: r['group'] = 'VERIFIED' if mark.strip() == 'READY' else 'NOT READY'
    return r
items = [x for x in t.get_all(f'/runs/{run}/items') if not only or x['case_id'] in only]
with ThreadPoolExecutor(8) as ex: R = list(ex.map(one, items))
json.dump(R, open(out, 'w'), indent=1); g = defaultdict(list); [g[r['group']].append(r) for r in R]
print('tests', len(R), '|', ' · '.join(f'{k} {len(v)}' for k, v in sorted(g.items())))
for k in ('REWORDED', 'NEVER', 'NOT READY', 'RETIRED', 'WALKED'):
    for r in g[k]: print(k, r['id'], 'v' + str(r['version']), r.get('changed', ''), (r['checked'] or ('',) * 3)[2], '|', r['mark'][:70])
