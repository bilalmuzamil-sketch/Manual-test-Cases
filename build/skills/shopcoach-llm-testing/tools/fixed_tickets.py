"""Shop Coach tickets WE created that now need testing. Read-only.
A ticket is listed when its status is a testing one, or someone else commented since the last run.
Code Review is never listed. State (last comment seen per ticket) is kept beside this file."""
import json, os, subprocess, urllib.parse
ME = '712020:6d590212-5c9b-4135-ae11-277f3826110e'
SITE = 'https://shopview.atlassian.net'
STATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fixed_tickets_state.json')
TESTING = {'testing stage', 'testing qa', 'ready for qa', 'ready for stage'}
SKIP = {'code review', 'obsolete', 'done', 'qa complete', 'ready for production'}

def get(path, **p):
    r = subprocess.run(['curl', '-sf', '-m', '40', '-G', SITE + path] + [x for k, v in p.items() for x in ('--data-urlencode', f'{k}={v}')], capture_output=True, text=True)
    if r.returncode: raise SystemExit(f'Jira did not answer (curl {r.returncode}); nothing checked')
    return json.loads(r.stdout)

def text(n):
    if not isinstance(n, dict): return ''
    a = n.get('attrs', {})
    return n.get('text', '') + a.get('text', '') + a.get('url', '') + ' '.join(text(c) for c in n.get('content', []))

jql = f'project = SV AND reporter = "{ME}" AND summary ~ "Coach" ORDER BY key ASC'
issues, tok = [], None
while True:
    p = dict(jql=jql, fields='summary,status,comment,labels', maxResults=100)
    if tok: p['nextPageToken'] = tok
    d = get('/rest/api/3/search/jql', **p); issues += d['issues']; tok = d.get('nextPageToken')
    if not tok: break
old = json.load(open(STATE)) if os.path.exists(STATE) else {}
new, hits, notes, first = {}, [], [], not old
for i in issues:
    st = i['fields']['status']['name']; cs = [c for c in i['fields']['comment']['comments'] if c['author'].get('accountId') != ME]
    new[i['key']] = max([int(c['id']) for c in cs] or [0])
    fresh = [] if first else [c for c in cs if int(c['id']) > old.get(i['key'], 0)]
    # moved past testing without our QAcomplete label = nobody tested it: list it
    if st.lower() in {'done', 'qa complete', 'ready for production'} and 'QAcomplete' not in i['fields']['labels'] and int(i['key'][3:]) >= 15096:
        hits.append((i['key'], st + ' (NOT tested by us)', i['fields']['summary'], fresh)); continue
    if fresh and st.lower() in SKIP: notes.append((i['key'], st, fresh))  # not to be tested, but read the comment
    if st.lower() in SKIP: continue
    if st.lower() in TESTING or fresh: hits.append((i['key'], st, i['fields']['summary'], fresh))
json.dump(new, open(STATE, 'w'), indent=0, sort_keys=True)
review = [i['key'] for i in issues if i['fields']['status']['name'].lower() == 'code review']
print(f'{len(issues)} Shop Coach tickets checked; in Code Review (do not test): {", ".join(review) or "none"}')
if not hits: print('NOTHING FIXED')
for k, st, s, fresh in hits:
    print(f'\n{k} | {st} | {s}')
    for c in fresh: print(f"   {c['created'][:16]} {c['author']['displayName']}: {text(c['body'])[:500]}")
for k, st, fresh in notes:
    print(f'\nNew comment, NOT ready to test: {k} | {st}')
    for c in fresh: print(f"   {c['created'][:16]} {c['author']['displayName']}: {text(c['body'])[:500]}")
