"""make_status_csv.py — Ship To run 70: snapshot for the status page "Ship To testing status (test site)" https://claude.ai/artifact/GcjUncRbdPxER8fc59qT3V
Reads run70 live through ../run70/fetch_run70.py (PLAN.csv), leaves Skipped out, writes ship-to-status.csv (one row per test) and keeps ship-to-tickets.csv
(ticket,summary,status,link — a NEW ticket's row is added by hand; status and summary are read live from Jira on every run). Refresh: python3 make_status_csv.py → upload both as assets → ArtifactData update datasets/tests
+ datasets/tickets source.url and updated.at → delete the old blobs. ~20 s."""
import csv, collections, os, re, subprocess, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
subprocess.run([sys.executable, '../run70/fetch_run70.py'], check=True, stdout=subprocess.DEVNULL)
def why(r):   # what a waiting test waits for, from its own marker
    m = r['marker'].lower()
    if 'question' in m or 'product owner' in m: return "Chris: answer a question about how this should work"
    if 'dipesh' in m or 'old address' in m: return 'Dipesh: set up a record that only a developer can make'
    if 'developer' in m: return "Dipesh: run the developers' own automatic check"
    return "Dipesh: put the next update on the test site"
if not os.path.exists('ship-to-tickets.csv'): open('ship-to-tickets.csv', 'w').write('ticket,summary,status,link\n')
import json; HOLD = json.load(open('../run70/hold.json'))   # tests held back on purpose, with the plain reason
# Failed only because the test's own wording must be corrected first (the ticket is fixed): {case: 'Name: what is needed'}
WORDING = {'10005833': 'QA lead: yes to correct one step of the test (the fix itself works)'}
rows = []
for r in csv.DictReader(open('../run70/PLAN.csv')):
    if r['status'] == 'Skipped': continue
    m = re.match(r'^\s*((?:SV-\d+[,\s]*)+)-\s+', r['title']); ticket = m.group(1).strip() if m else ''; title = r['title'][m.end():] if m else r['title']
    s, w = r['status'], ''
    if s == 'Passed': st = 'Passed'
    elif s == 'Failed' and r['case'] in WORDING: st, w = 'Waiting for a colleague', WORDING[r['case']]
    elif s == 'Failed': st, w = 'Failed', 'Developer fix' + (f' ({ticket})' if ticket else '')
    elif s == 'Blocked' and r['case'] in HOLD: st, w = 'Waiting for a colleague', HOLD[r['case']]   # run, and only a person's answer is missing (24 Dec 2026)
    elif s == 'Blocked': st, w = 'Blocked', 'See the comment in the test run'
    elif title.startswith('Staging - '): st, w = 'Waiting for Staging', 'Ship To to reach Staging (the address suggestions work there, not on the test site)'
    elif r['case'] in HOLD: st, w = 'Waiting for a colleague', HOLD[r['case']]
    elif r['group'].startswith('F'): st, w = 'Waiting for Staging', 'Ship To to reach Staging (records from before are checked and ready)'
    elif r['group'].startswith(('E', 'G cannot')): st, w = 'Waiting for a colleague', why(r)
    else: st = 'Not run yet'
    rows.append(dict(test=r['run_test'], case=r['case'], area=r['section'].replace(' — how it looks', ''), title=title, site={'staging': 'Staging', 'qb1': 'QuickBooks test site'}.get(r['site'], 'Test site'), state=st, waiting_on=w, ticket=ticket))
with open('ship-to-status.csv', 'w', newline='') as f: w = csv.DictWriter(f, rows[0].keys()); w.writeheader(); w.writerows(rows)
print(len(rows), dict(collections.Counter(r['state'] for r in rows))); print(dict(collections.Counter(r['waiting_on'] for r in rows if r['waiting_on'])))
# live Jira status and title of every ticket on the list (a hand-kept status went stale on 25 Dec 2026)
import subprocess, json, sys
from concurrent.futures import ThreadPoolExecutor
def live(k):
    for _ in range(3):
        try: f = json.loads(subprocess.run(['curl', '-s', '-m', '20', f'https://shopview.atlassian.net/rest/api/3/issue/{k}?fields=status,summary,assignee'], capture_output=True, text=True).stdout)['fields']; return f['status']['name'], f['summary'], (f['assignee'] or {}).get('displayName', 'nobody')
        except Exception: pass
    return None
T = list(csv.DictReader(open('ship-to-tickets.csv')))
with ThreadPoolExecutor(5) as ex: L = list(ex.map(live, [t['ticket'] for t in T]))
bad = [t['ticket'] for t, l in zip(T, L) if not l]
if bad: sys.exit('Jira could not be read for ' + ', '.join(bad) + ' - ship-to-tickets.csv left as it was; do NOT stamp the page as checked now')
for t, (st, su, who) in zip(T, L):
    if st != 'QA Complete': print('OPEN', t['ticket'], st, '- held by', who)
    if t['status'] != st: print('CHANGED', t['ticket'], t['status'], '->', st)
    t['status'], t['summary'] = st, su
with open('ship-to-tickets.csv', 'w', newline='') as f: w = csv.DictWriter(f, T[0].keys(), lineterminator='\n'); w.writeheader(); w.writerows(T)
print('tickets', dict(collections.Counter(t['status'] for t in T)) if 'collections' in globals() else len(T))
