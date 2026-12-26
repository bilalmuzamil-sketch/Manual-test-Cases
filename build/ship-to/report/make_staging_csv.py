"""make_staging_csv.py — Ship To run 70 on STAGING: snapshot for the page "Ship To testing on Staging". One row per test (Skipped left out) with its newest result whose comment names Staging
("Passed - Staging …", "Failed - Staging …"; a result from the test site never counts here). Writes staging-status.csv and staging-tickets.csv (defects found on Staging: ticket,summary,status,link, a NEW ticket's row is added by hand,
status and summary read live from Jira). Refresh: python3 make_staging_csv.py → upload both as assets → ArtifactData update datasets/tests + datasets/tickets source.url and updated.at → delete the old blobs. ~30 s."""
import time, collections, csv, json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
os.chdir(os.path.dirname(os.path.abspath(__file__))); subprocess.run([sys.executable, '../run70/fetch_run70.py'], check=True, stdout=subprocess.DEVNULL)
T = open('/tmp/tms/token').read().strip()
def get(u, h=()):
    for _ in range(3):
        try: return json.loads(subprocess.run(['curl', '-s', '-m', '40', '-H', 'Accept: application/json', *h, u], capture_output=True, text=True).stdout)
        except Exception: pass
    sys.exit('not read: ' + u)
def res(r):   # "too many requests" answers have no "data": wait and ask again, never count them as "no result" (26 Dec 2026)
    for k in range(8):
        d = get(f"https://tms.shopview.com/api/v1/run-items/{r['run_test']}/results", ('-H', f'Authorization: Bearer {T}'))
        if 'data' in d: return sorted(d['data'], key=lambda x: x['created_at'], reverse=True)
        time.sleep(3 + 3 * k)
    sys.exit(f"results of {r['case']} not read: {str(d)[:200]}")
R = [r for r in csv.DictReader(open('../run70/PLAN.csv')) if r['status'] != 'Skipped']
with ThreadPoolExecutor(6) as ex: L = list(ex.map(res, R))
WAIT = json.load(open('../run70/staging-waiting.json')) if os.path.exists('../run70/staging-waiting.json') else {}   # {case: "Name: what is needed"}
ST = {1: 'Passed', 5: 'Failed', 2: 'Blocked'}; rows = []
for r, l in zip(R, L):
    m = re.match(r'^\s*((?:SV-\d+[,\s]*)+)-\s+', r['title']); ticket = m.group(1).strip() if m else ''; title = re.sub(r'^Staging - ', '', r['title'][m.end():] if m else r['title'])
    n = next((x for x in l if re.match(r'\W*(Passed|Failed|Blocked|Retest)\b.{0,40}Staging', x.get('comment') or '')), None); w = re.match(r'\W*(\w+)', n['comment']).group(1) if n else ''
    st = {'Passed': 'Passed', 'Failed': 'Failed', 'Blocked': 'Blocked'}.get(w, 'Not run yet'); why = ''
    if r['case'] in WAIT and st != 'Passed': st, why = 'Waiting for a colleague', WAIT[r['case']]
    elif st == 'Failed': why = 'Developer fix' + (f' ({ticket})' if ticket else '')
    elif st == 'Blocked': why = 'See the comment in the test run'
    rows.append(dict(test=r['run_test'], case=r['case'], area=r['section'].replace(' — how it looks', ''), title=title, state=st, waiting_on=why, ticket=ticket if st == 'Failed' else '', tested_at=(n or {}).get('created_at', '')[:16].replace('T', ' ')))
with open('staging-status.csv', 'w', newline='') as f: w = csv.DictWriter(f, rows[0].keys(), lineterminator='\n'); w.writeheader(); w.writerows(rows)
print(len(rows), dict(collections.Counter(r['state'] for r in rows)))
if not os.path.exists('staging-tickets.csv'): open('staging-tickets.csv', 'w').write('ticket,summary,status,link\n')
K = list(csv.DictReader(open('staging-tickets.csv')))
for t in K:
    f = get(f"https://shopview.atlassian.net/rest/api/3/issue/{t['ticket']}?fields=status,summary")['fields']; s = f['status']['name']
    if s != t['status']: print('CHANGED', t['ticket'], t['status'], '->', s)
    t['status'], t['summary'] = s, f['summary']
with open('staging-tickets.csv', 'w', newline='') as f: w = csv.DictWriter(f, ['ticket', 'summary', 'status', 'link'], lineterminator='\n'); w.writeheader(); w.writerows(K)
print('tickets', len(K))
