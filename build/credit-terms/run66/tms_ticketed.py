"""tms_ticketed.py - 4 Dec 2026: post a result that carries a Jira ticket (Rules 113/123/133): "Follow the status here <link>" first, then the
failing/blocked step line, bullets, ticket line; attaches pictures; puts the ticket in `defects`; prefixes the case title "SV-x - " (once);
refreshes the run item to the case's new version; reads back that `expected` did not change. Usage: python3 tms_ticketed.py <plan.json>
plan: {"<run_item_id>": {"case_id": N, "status": "Blocked|Failed", "ticket": "SV-x", "ticket_status": "Open", "head": "Blocked at step N: ...",
       "source": "(Failed only) quoted rule", "who": "Admin", "build": "...", "lines": [...], "pictures": [...]}}"""
import json, sys, subprocess
ST = {'blocked': 2, 'failed': 5}; T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'
def c(a):
    r = subprocess.run(['curl', '-s', '--max-time', '60', '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + a, capture_output=True, text=True)
    try: return json.loads(r.stdout)
    except Exception: return {'raw': r.stdout[:300]}
plan = json.load(open(sys.argv[1])); out = {}
for iid, r in plan.items():
    st = r['status'].lower(); assert st in ST and r.get('pictures') and r.get('head')
    L = f"https://shopview.atlassian.net/browse/{r['ticket']}"
    body = [f'Follow the status here {L}', r['head']] + (['Fails against: ' + r['source']] if st == 'failed' else []) + \
           [r.get('site_line') or f"{r['status']} on the QA site sv-11638-credit-te-fedc26 (build {r['build']}), signed in as {r.get('who', 'Admin')}."] + ['- ' + x for x in r['lines']] + \
           [f"- Ticket: {r['ticket']} {L} ({r.get('ticket_status', 'Open')}).", '- Annotated screenshots attached.']
    j = c(['-X', 'POST', '-H', 'Content-Type: application/json', '--data', json.dumps({'status': ST[st], 'comment': '\n'.join(body), 'version': r['build'], 'defects': r['ticket']}), f'{B}/run-items/{iid}/results'])
    if 'id' not in j: print('FAILED', iid, j); continue
    att = [c(['-X', 'POST', '-F', f'file=@{f};type=image/png', f'{B}/results/{j["id"]}/attachments']).get('id') for f in r['pictures']]
    cs = c([f'{B}/cases/{r["case_id"]}']); cs = cs.get('data', cs); t = cs['title']; exp = cs.get('expected'); newt = t
    if not t.startswith(r['ticket'] + ' - '):
        p = c(['-X', 'PATCH', '-H', 'Content-Type: application/json', '--data', json.dumps({'title': f"{r['ticket']} - {t}"}), f'{B}/cases/{r["case_id"]}']); newt = p.get('data', p).get('title')
    uv = c(['-X', 'POST', '-H', 'Content-Type: application/json', '--data', json.dumps({'case_ids': [r['case_id']]}), f'{B}/runs/66/items/update-version'])
    cs2 = c([f'{B}/cases/{r["case_id"]}']); cs2 = cs2.get('data', cs2)
    out[iid] = {'result': j['id'], 'att': att, 'title': newt, 'update_version': uv, 'expected_unchanged': cs2.get('expected') == exp}; print(iid, out[iid])
json.dump(out, open(sys.argv[1].replace('.json', '-posted.json'), 'w'), indent=1)
