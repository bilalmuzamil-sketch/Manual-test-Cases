"""tms_failed.py — 9 Dec 2026, Bill To run 62: post a Failed/Blocked result that carries its Jira ticket (Rules 113/123/133/148):
comment = "Follow the status here <link>" + the plain result text file; pictures attached in order; `defects` set; case title prefixed "SV-x - " once;
run item refreshed to the new case version (run 62); Expected read back unchanged. Usage: python3 tms_failed.py <item> <case_id> <failed|blocked> <SV-x> <comment.txt> <build> pics…"""
import json, re, subprocess, sys
ST = {'blocked': 2, 'failed': 5}; T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'
def c(a):
    r = subprocess.run(['curl', '-s', '--max-time', '60', '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + a, capture_output=True, text=True)
    try: return json.loads(r.stdout)
    except Exception: return {'raw': r.stdout[:300]}
iid, cid, st, tk, txt, build, pics = sys.argv[1], sys.argv[2], sys.argv[3].lower(), sys.argv[4], open(sys.argv[5]).read().strip(), sys.argv[6], sys.argv[7:]
assert pics
L = f'https://shopview.atlassian.net/browse/{tk}'; body = f'Follow the status here {L}\n\n{txt}'
j = c(['-X', 'POST', '-H', 'Content-Type: application/json', '--data', json.dumps({'status': ST[st], 'comment': body, 'version': build, 'defects': tk}), f'{B}/run-items/{iid}/results'])
if 'id' not in j: print('FAILED', j); sys.exit(1)
att = [c(['-X', 'POST', '-F', f'file=@{f};type=image/png', f'{B}/results/{j["id"]}/attachments']).get('id') for f in pics]
cs = c([f'{B}/cases/{cid}']); cs = cs.get('data', cs); t = cs['title']; exp = cs.get('expected'); newt = t
VLAD = cs.get('created_by') == 2  # Vladimir's cases (TMS user 2) are never changed (Rule 38) — no title prefix, no version refresh
if not VLAD and not t.startswith(tk + ' - '):
    t = re.sub(r'^(SV-\d+(, SV-\d+)* - )', '', t)  # 10 Dec: one prefix kept current (Rule 133) - drop an older ticket's prefix first
    p = c(['-X', 'PATCH', '-H', 'Content-Type: application/json', '--data', json.dumps({'title': f'{tk} - {t}'}), f'{B}/cases/{cid}']); newt = p.get('data', p).get('title')
uv = 'skipped (Vladimir)' if VLAD else c(['-X', 'POST', '-H', 'Content-Type: application/json', '--data', json.dumps({'case_ids': [int(cid)]}), f'{B}/runs/62/items/update-version'])
cs2 = c([f'{B}/cases/{cid}']); cs2 = cs2.get('data', cs2)
print(json.dumps({'item': iid, 'result': j['id'], 'att': att, 'title': newt, 'update_version': str(uv)[:120], 'expected_unchanged': cs2.get('expected') == exp}))
