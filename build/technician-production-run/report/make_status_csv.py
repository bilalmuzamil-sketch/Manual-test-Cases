"""make_status_csv.py — Technician Production run 90: snapshot for the status page (test-site style, Rule 167). Reads run 90 live (run-items only), writes tp-status.csv and keeps tp-tickets.csv (ticket,summary,status,link: a NEW ticket's row is added by hand; status and title are read live from Jira on every run).
Refresh: python3 make_status_csv.py → upload both CSVs as assets → ArtifactData batch on datasets/tests + datasets/tickets (source.url, updated.at) → delete the old blobs. ~20 s. Page address and data versions: ../RESUME.md."""
import collections, csv, json, os, re, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(H)); from fetch_run90 import g, ST; os.chdir(H)   # fetch_run90 changes the folder when it is read
W = json.load(open('waiting.json')); items, n = [], 1
while True:
    d = g(f'/runs/90/items?per_page=200&page={n}')['data']; items += d; n += 1
    if len(d) < 200: break
if not os.path.exists('tp-tickets.csv'): open('tp-tickets.csv', 'w').write('ticket,summary,status,link\n')
rows = []
for i in items:
    s = ST.get(i['current_status']); m = re.match(r'^\s*((?:SV-\d+[,\s]*)+)-\s+', i['title']); tk = m.group(1).strip() if m else ''; t = i['title'][m.end():] if m else i['title']; c = str(i['case_id'])
    if s == 'Skipped' or c == '10008098': continue
    w = ''
    if s == 'Passed': st = 'Passed'
    elif s == 'Failed': st, w = 'Failed', f'Developer fix ({tk})' if tk else 'Developer fix'
    elif s == 'Blocked': st, w = 'Blocked', W.get(c, 'See the comment in the test run')
    elif c in W: st, w = 'Waiting for a colleague', W[c]
    elif re.search(r'on staging$', t) or c in ('10008099', '10008100', '10008149', '10008150', '10008158', '10008160', '10008164'): st, w = 'Waiting for Staging', 'Technician Production to reach Staging'
    else: st = 'Not run yet'
    rows.append(dict(test=i['id'], case=c, area=re.sub(r' - discuss with.*|^(Story \d+: |\d+ )', '', i['section_name']), title=t, site='Test site', state=st, waiting_on=w, ticket=tk))
with open('tp-status.csv', 'w', newline='') as f: w = csv.DictWriter(f, rows[0].keys(), lineterminator='\n'); w.writeheader(); w.writerows(rows)
print(len(rows), dict(collections.Counter(r['state'] for r in rows)))
T = list(csv.DictReader(open('tp-tickets.csv')))
for t in T:
    r = subprocess.run(['curl', '-s', '-m', '20', f"https://shopview.atlassian.net/rest/api/3/issue/{t['ticket']}?fields=status,summary"], capture_output=True, text=True).stdout
    try: f = json.loads(r)['fields']; t['status'], t['summary'] = f['status']['name'], f['summary']
    except Exception: sys.exit('Jira could not be read for ' + t['ticket'] + '; do NOT stamp the page as checked now')
with open('tp-tickets.csv', 'w', newline='') as f: w = csv.DictWriter(f, ['ticket', 'summary', 'status', 'link'], lineterminator='\n'); w.writeheader(); w.writerows(T)
print('tickets', dict(collections.Counter(t['status'] for t in T)))
