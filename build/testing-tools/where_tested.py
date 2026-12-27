#!/usr/bin/env python3
"""where_tested.py <run> <site word> [<site word> …] [--json out.json] — for every test of a TMS run: is its newest result from the asked site? Reads each result's own comment (not the totals): newest status, the site its text names (app.staging.shopview.com / Staging, sv*.qa.shopview.com, app.shopview.com), build, date, number of pictures. Lists every test whose newest result is missing, not Passed, names another site, names no site or has no picture. Reads only.
Example: where_tested.py 70 "app.staging.shopview.com" staging   ·   where_tested.py 90 sv13755"""
import collections, concurrent.futures as cf, html, json, re, signal, subprocess, sys, time
signal.signal(signal.SIGPIPE, signal.SIG_DFL)
T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'; ST = {1: 'Passed', 2: 'Blocked', 3: 'Untested', 4: 'Retest', 5: 'Failed', 6: 'Skipped'}
def g(p):
    for k in range(7):
        r = subprocess.run(['curl', '-s', '-m', '40', '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json', B + p], capture_output=True, text=True).stdout
        try:
            d = json.loads(r)
            if isinstance(d, list) or 'data' in d or 'id' in d: return d
        except Exception: pass
        time.sleep(1.5 + 2 * k)
    sys.exit('TMS did not answer ' + p)
def main(a):
    out = a[a.index('--json') + 1] if '--json' in a else None; a = [x for x in a if x not in ('--json', out)]; run, words = a[0], [w.lower() for w in a[1:]]; I, n = [], 1
    while True:
        d = g(f'/runs/{run}/items?per_page=200&page={n}')['data']; I += d; n += 1
        if len(d) < 200: break
    def one(i):
        R = g(f"/run-items/{i['id']}/results?per_page=50"); R = R.get('data', R) if isinstance(R, dict) else R; R = sorted(R, key=lambda x: x['id'], reverse=True); r = next((x for x in R if x.get('status')), None)
        t = html.unescape(re.sub(r'<[^>]+>', ' ', (r or {}).get('comment') or '')); al = [html.unescape(re.sub(r'<[^>]+>', ' ', x.get('comment') or '')) for x in R]
        sites = sorted(set(re.findall(r'app\.staging\.shopview\.com|sv\w+\.qa\.shopview\.com|qb1\.qa\.shopview\.com|(?<!staging\.)app\.shopview\.com', t))); hit = any(w in t.lower() for w in words); anyhit = any(w in x.lower() for x in al for w in words)
        return dict(case=i['case_id'], item=i['id'], title=i['title'], section=i['section_name'], status=ST.get(i['current_status']), result=(r or {}).get('id'), result_status=ST.get((r or {}).get('status')) if r else None, at=((r or {}).get('created_at') or '')[:16], build=(r or {}).get('version') or '', sites=sites, on_site=hit, ever_on_site=anyhit, results=len(R), pictures=len((r or {}).get('attachments') or []), first=t.strip()[:260])
    with cf.ThreadPoolExecutor(10) as ex: O = list(ex.map(one, I))
    if out: json.dump(O, open(out, 'w'), indent=1, ensure_ascii=False)
    print(f'run {run}: {len(O)} tests', dict(collections.Counter(o['status'] for o in O))); P = [o for o in O if o['status'] == 'Passed']; print('Passed with the newest result naming the asked site:', sum(o['on_site'] for o in P), 'of', len(P)); print('builds:', dict(collections.Counter(o['build'] for o in P).most_common(8)))
    for k, f in (('not Passed', lambda o: o['status'] != 'Passed'), ('Passed, newest result names no asked site', lambda o: o['status'] == 'Passed' and not o['on_site']), ('Passed, no picture on the newest result', lambda o: o['status'] == 'Passed' and not o['pictures'])):
        L = [o for o in O if f(o)]; print(f'-- {k}: {len(L)}'); [print('  ', o['case'], o['status'], o['at'], o['sites'], 'ever' if o['ever_on_site'] else '', o['title'][:80], '|', o['first'][:110] if 'site' in k else '') for o in L[:40]]
if __name__ == '__main__': main(sys.argv[1:])
