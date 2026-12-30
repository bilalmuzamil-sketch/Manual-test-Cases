#!/usr/bin/env python3
"""final/make_final_csv.py — the two files of the NEW status page (final round): status.csv (test,case,area,title,state,waiting_on,ticket,site,tested_at; every test of run 90 except retired ones) and tickets.csv (ticket,summary,status,link, as on the hourly page).
A result counts only when it was written after the START of this round (final/START, UTC, written by start.sh; no such file = nothing counts). States: Passed · Failed · Blocked · Run, being checked (a full run is saved here, nothing posted yet) · Waiting for a setting or an answer (waiting.json: case -> "Name: what is needed") · Waiting for Staging · Not run yet.
Usage: python3 make_final_csv.py   (reads the run and Jira, writes nothing outside this folder; a new ticket: add its row to tickets.csv, key and link are enough)"""
import collections, csv, glob, json, os, re, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(H)); from fetch_run90 import g, ST; os.chdir(H)
START = open('START').read().strip() if os.path.exists('START') else ''; W = json.load(open('waiting.json')) if os.path.exists('waiting.json') else {}; OUT = f"/tmp/claude-0/tp/final/{os.environ.get('TP_ROUND', 'final1')}/out"
ran = set()
for f in glob.glob(OUT + '/*/*/result.json'):
    try: j = json.load(open(f))
    except Exception: continue
    if j.get('lines') and START and os.path.getmtime(f) > 0: ran.add(str(j['id']))
items, n = [], 1
while True:
    d = g(f'/runs/90/items?per_page=200&page={n}')['data']; items += d; n += 1
    if len(d) < 200: break
# the run keeps the folder name of the day a test was added; when the library moved it since (30 Dec 2026: "On hold" emptied into the story folders), show the folder of today
def folder(i, _s={}):
    n = i['section_name']
    if not n.startswith('On hold'): return n
    k = json.load(open('folders.json')) if os.path.exists('folders.json') else {}; c = str(i['case_id'])
    if c not in k:
        x = g(f'/cases/{c}'); sid = (x.get('data') or x)['section_id']; _s.setdefault(sid, None); _s[sid] = _s[sid] or g(f'/sections/{sid}')['name']; k[c] = _s[sid]; json.dump(k, open('folders.json', 'w'), indent=0, sort_keys=True)
    return k[c]
rows = []; CASE = {c['id']: c for c in json.load(open('cases.json'))}
for i in items:
    r = i.get('latest_result') or {}; c = str(i['case_id'])
    if i.get('case_deleted') or ST.get(i['current_status']) == 'Skipped': continue
    m = re.match(r'^\s*((?:SV-\d+[,\s]*)+)-\s+', i['title']); tk = m.group(1).strip() if m else ''; t = i['title'][m.end():] if m else i['title']; at = str(r.get('created_at') or '')[:19]; new = bool(START and at and at >= START[:19]); s = ST.get(r.get('status')) if new else None; w = ''; hold = CASE.get(c, {}).get('site') == 'hold'; stg = CASE[c]['site'] == 'staging' if c in CASE else bool(re.search(r'on staging', i['section_name'], re.I))   # where it runs: read from its words (fetch.py)
    if s == 'Passed': st = 'Passed'
    elif s == 'Failed': st, w = 'Failed', W.get(c) or f'Nikola - Developer: Fixes the defect {tk}'   # an entry in waiting.json says who has it once the defect is fixed
    elif s in ('Blocked', 'Retest'): st, w = 'Blocked', W.get(c, 'See the comment in the test run')
    elif c in W and W[c].startswith('PLANNED: '): st, w = 'Not run yet', W[c][9:]   # runs by itself on a later day; it stays in the people table with a name (QA lead 30 Dec 2026: "do not hide it I want everything to be trasparent")
    elif c in W: st, w = 'Waiting for a setting or an answer', W[c]
    elif hold: st, w = 'Not run yet', CASE[c]['why_staging'].split(': ', 1)[-1]   # no person known: say what it waits for, not in the people table (put the person into waiting.json)
    elif stg: st, w = 'Waiting for Staging', 'Nikola - Developer: Puts the report on Staging. Epic: SV-12778. Promised in: [Slack message of 29 Dec, he tells us at least a day before](https://shopview.slack.com/archives/C0D0689QH8F/p1798542803829039?thread_ts=1798525569.920859&cid=C0D0689QH8F). Document: [Technician Production Report PRD](https://shopview.atlassian.net/wiki/spaces/~712020aa00b8d6a71f4259891982a304227c20/pages/1042710552). ' + ((lambda q: {'it is compared with pictures taken on Staging before the release': 'These tests compare it with pictures taken on Staging before the release', 'its words ask for Staging after the release': 'These tests say that they run on Staging', 'it uses records made on Staging before the release': 'These tests use records made on Staging before the release'}.get(q, q[:1].upper() + q[1:]))((CASE.get(c, {}).get('why_staging') or '').partition(': ')[2]) or 'These tests run there')
    elif c in ran: st = 'Run, being checked'
    else: st = 'Not run yet'
    if not new: tk = tk if st == 'Failed' else ''
    rows.append(dict(test=i['id'], case=c, area=re.sub(r' - discuss with.*|^(Story \d+: |\d+ )', '', folder(i)).replace('waiting for the developer', 'waiting for Nikola - Developer'), title=t, state=st, waiting_on=w, ticket=tk, site='Staging' if stg else 'Test site', tested_at=at.replace('T', ' ')[:16] + ' UTC' if new else ''))
with open('status.csv', 'w', newline='') as f: w = csv.DictWriter(f, rows[0].keys(), lineterminator='\n'); w.writeheader(); w.writerows(rows)
print(len(rows), 'tests', dict(collections.Counter(r['state'] for r in rows)), '| start', START or 'not started')
# 29 Dec 2026 (QA lead): two blocks on the page: the defects of THIS run (tickets.csv: reported since the start) and all defects of the feature so far (all-defects.csv)
r = subprocess.run([sys.executable, '../../testing-tools/feature_defects.py', '--epic', 'SV-12778', '--name', 'Technician Production', '--since', '2026-11-01', '--out', 'all-defects.csv'], capture_output=True, text=True)
if r.returncode: sys.exit(r.stdout + r.stderr + ' do NOT stamp the page as checked now')
A = list(csv.DictReader(open('all-defects.csv'))); T = [{k: a[k] for k in ('ticket', 'summary', 'status', 'link', 'who')} for a in A if START and a['reported'] >= str(START)[:10]]
# defects filed during this run that the report did not cause (final/defects.json): in this run's list, with a note, not in the feature's own list
import sys as _s; _s.path.insert(0, '../../testing-tools'); import jira_comment_as_him as _J
for k, t in json.load(open('defects.json')).get('filed', {}).items():
    if any(a['ticket'] == k for a in A): continue
    s_, j_ = _J.call('GET', f'/issue/{k}?fields=status,assignee'); T.append({'ticket': k, 'summary': t + ' (found on the way, not caused by this report)', 'status': j_['fields']['status']['name'] if s_ == 200 else 'not read', 'link': f'https://shopview.atlassian.net/browse/{k}', 'who': __import__('people').label((j_['fields'].get('assignee') or {}).get('displayName')) if s_ == 200 else ''})
# 30 Dec 2026 (QA lead: "still to be fixed need to be made logical"): what counts is whether the fix WORKS on the site, not where the ticket stands in Jira. defects.json "fix_seen" = tested by us and works while Jira still says Open / In Progress: state Fixed; the status column stays what Jira says and the page says who has to move the ticket.
# The defects found on the way are in the list of all runs too, so "all runs" is never smaller than the current run.
FX = json.load(open('defects.json')); FS = FX.get('fix_seen', []); early = lambda s: re.match(r'(?i)(open|to do|in progress|code review|reopened|ready to fix)', s or '')
for t in T:
    if any(a['ticket'] == t['ticket'] for a in A): continue
    s_, j_ = _J.call('GET', f"/issue/{t['ticket']}?fields=created"); st = t['status'].lower()
    A.append({**{k: '' for k in A[0]}, **t, 'state': 'Fixed' if re.search('qa complete|testing stage|ready for production|done|closed|released', st) else 'Waiting for our retest' if st in ('ready for qa', 'testing qa') else 'With the developer', 'reported': j_['fields']['created'][:10], 'read_at': A[0]['read_at']})
for x in A:
    if x['ticket'] in FS and early(x['status']): x['state'] = 'Fixed'
A.sort(key=lambda x: -int(x['ticket'][3:])); ST_ = {x['ticket']: x['state'] for x in A}
for t in T: t['state'] = ST_[t['ticket']]
for n, L, F in (('all-defects.csv', A, list(A[0])), ('tickets.csv', T, ['ticket', 'summary', 'status', 'state', 'link', 'who'])):
    with open(n, 'w', newline='') as f: w = csv.DictWriter(f, F, lineterminator='\n'); w.writeheader(); w.writerows(L)
print('this run and all runs:', *[{s: sum(x['state'] == s for x in L) for s in ('Fixed', 'Waiting for our retest', 'With the developer')} for L in (T, A)])
