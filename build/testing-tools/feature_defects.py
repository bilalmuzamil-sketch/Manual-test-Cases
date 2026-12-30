#!/usr/bin/env python3
"""feature_defects.py — ALL defects ever reported from the testing of one feature, live from Jira, for the block "All defects of this feature" on its status pages (QA lead 29 Dec 2026: "below it I want to show the total number of bugs/defects reported from a certain feature testing and out of those reported how many have been fixed until now and How many are still to be fixed").
Counted: Story Defect and Bug tickets under any story of the feature's epic(s), or with the feature's name at the start of the title; Obsolete / Duplicate left out (Rule 167.6). state: Fixed (retested and passed: QA Complete, Testing Stage, Ready for Production, Done, Closed, Released) · Waiting for our retest (Ready for QA, Testing QA) · With the developer (all others).
Usage: feature_defects.py --epic SV-13430 [--story SV-1,SV-2] --name "Ship To" --since 2026-12-01 --out all-defects.csv"""
import argparse, csv, json, os, subprocess, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from people import label, RETEST
a = argparse.ArgumentParser(); [a.add_argument(x) for x in ('--epic', '--name', '--since', '--out')]; a.add_argument('--story', default=''); a = a.parse_args(); J = 'https://shopview.atlassian.net'
def find(jql, fields='summary,status,issuetype,created,parent,assignee'):
    out, tok = [], ''
    while True:
        r = subprocess.run(['curl', '-s', '-m', '40', f'{J}/rest/api/3/search/jql?' + urllib.parse.urlencode(dict(jql=jql, fields=fields, maxResults=100, **({'nextPageToken': tok} if tok else {})))], capture_output=True, text=True).stdout
        try: d = json.loads(r); out += d['issues']
        except Exception: sys.exit('Jira could not be read: ' + r[:200] + ' - file left as it was')
        tok = d.get('nextPageToken')
        if not tok: return out
stories = [s for s in a.story.split(',') if s] + ([i['key'] for i in find(f'parent = {a.epic}', 'summary')] if a.epic else [])
if not stories: sys.exit('no story found under the epic: wrong key?')
q = f'project = SV AND issuetype in ("Story Defect", Bug) AND (parent in ({",".join(stories)}) OR summary ~ "\\"{a.name}\\"")' + (f' AND created >= "{a.since}"' if a.since else '')
FIXED = {'qa complete', 'testing stage', 'ready for production', 'done', 'closed', 'released'}; RETEST = {'ready for qa', 'testing qa'}; rows = []
for i in find(q + ' ORDER BY created'):
    f = i['fields']; st = f['status']['name']; t = f['summary']
    if st.lower() in ('obsolete', 'duplicate', "won't do", 'cancelled'): print('left out', i['key'], st, t[:70]); continue
    if (f.get('parent') or {}).get('key') not in stories and not (t.lower().startswith(a.name.lower()) or t.lower().split(' - ', 1)[-1].startswith(a.name.lower())): print('other feature', i['key'], t[:80]); continue
    rows.append(dict(ticket=i['key'], summary=t, status=st, state='Fixed' if st.lower() in FIXED else 'Waiting for our retest' if st.lower() in RETEST else 'With the developer', reported=f['created'][:10], link=f'{J}/browse/{i["key"]}', who=''))
    rows[-1]['who'] = {'Fixed': '', 'Waiting for our retest': RETEST}.get(rows[-1]['state'], label((f.get('assignee') or {}).get('displayName')))   # with whom it is now
with open(a.out, 'w', newline='') as h: w = csv.DictWriter(h, ['ticket', 'summary', 'status', 'state', 'reported', 'link', 'who', 'read_at'], lineterminator='\n'); w.writeheader(); w.writerows([{**r, 'read_at': __import__('time').strftime('%Y-%m-%d %H:%M', __import__('time').gmtime())} for r in rows])   # read_at = UTC, when Jira was read: shown on the page (30 Dec 2026: "the status is Code review for the ticket but it still shows OPEN here")
print(len(rows), 'reported,', sum(r['state'] == 'Fixed' for r in rows), 'fixed,', sum(r['state'] != 'Fixed' for r in rows), 'still to be fixed')
