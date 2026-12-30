"""make_final_csv.py — data of the page "Ship To, final tests before release" (QA lead, 29 Dec 2026: "Now run ALL the Ship to tests again and create a new artifact for Ship to final tests before release"). A test counts only with a result posted in run 70 AFTER this run began
(START); a test that has run on this computer since then and whose result is still being looked at says "Run, being checked". Writes final/status.csv (tickets: the same staging-tickets.csv). Refresh: refresh_repeat.sh"""
import time, collections, csv, glob, json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); subprocess.run([sys.executable, '../run70/fetch_run70.py'], check=True, stdout=subprocess.DEVNULL)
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
START = float(open('/tmp/claude-0/shipto/r30.start').read()) if os.path.exists('/tmp/claude-0/shipto/r30.start') else time.time()   # before the green signal every test reads "Not run yet"
TAGS = r'/st-\w*30'; ISO = time.strftime('%Y-%m-%dT%H:%M', time.gmtime(START)); RAN = {}
for f in glob.glob('/tmp/claude-0/out/st-g*/*/result.json'):
    if os.path.getmtime(f) > START and not re.search(r'/st-g9[12]', f):
        RAN[json.load(open(f))['id']] = os.path.getmtime(f)
HELD = json.load(open('final/held.json')) if os.path.exists('final/held.json') else {}   # ran and matches, waits for an answer
ST = {1: 'Passed', 5: 'Failed', 2: 'Blocked'}; rows = []
for r, l in zip(R, L):
    m = re.match(r'^\s*((?:SV-\d+[,\s]*)+)-\s+', r['title']); ticket = m.group(1).strip() if m else ''; title = re.sub(r'^Staging - ', '', r['title'][m.end():] if m else r['title'])
    n = next((x for x in l if x['created_at'][:16] >= ISO and re.match(r'\W*(Passed|Failed|Blocked|Retest)\b.{0,40}Staging', x.get('comment') or '')), None); w = re.match(r'\W*(\w+)', n['comment']).group(1) if n else ''
    st = {'Passed': 'Passed', 'Failed': 'Failed', 'Blocked': 'Blocked'}.get(w, 'Not run yet'); why = ''
    if st == 'Not run yet' and r['case'] in RAN: st = 'Run, being checked'; why = HELD.get(r['case'], '')
    elif st == 'Not run yet' and r['case'] in WAIT: why = WAIT[r['case']]   # this page has no box "waiting": the test stands under Not run yet, with its reason
    elif st == 'Failed': why = 'Not assigned yet - Developer: Fixes the defect'
    elif st == 'Blocked': why = 'See the comment in the test run'
    rows.append(dict(test=r['run_test'], case=r['case'], area=r['section'].replace(' — how it looks', ''), title=title, state=st, waiting_on=why, ticket=ticket if st == 'Failed' else '', tested_at=(n or {}).get('created_at', '')[:16].replace('T', ' ')))
with open('final/status.csv', 'w', newline='') as f: w = csv.DictWriter(f, rows[0].keys(), lineterminator='\n'); w.writeheader(); w.writerows(rows)
print(len(rows), dict(collections.Counter(r['state'] for r in rows)))
if not os.path.exists('staging-tickets.csv'): open('staging-tickets.csv', 'w').write('ticket,summary,status,link\n')
K = list(csv.DictReader(open('staging-tickets.csv')))
for t in K:
    f = get(f"https://shopview.atlassian.net/rest/api/3/issue/{t['ticket']}?fields=status,summary")['fields']; s = f['status']['name']
    if s != t['status']: print('CHANGED', t['ticket'], t['status'], '->', s)
    t['status'], t['summary'] = s, f['summary']
with open('staging-tickets.csv', 'w', newline='') as f: w = csv.DictWriter(f, ['ticket', 'summary', 'status', 'link'], lineterminator='\n'); w.writeheader(); w.writerows(K)
print('tickets', len(K))
