"""tms_pass_on_ruling_334106.py — 8 Dec 2026, ONE-OFF (QA lead's choice "A" for this test only; not a standing rule): record run 66 item 334106 Passed on
Mudassir Qamar's Staging verification of SV-13892 (Jira comment 83073), no screenshots of ours exist (Staging + QuickBooks sessions had expired), so this
bypasses tms_push.py's picture guard on purpose and says so in the result. Then drops the "SV-13892 - " title prefix (Rule 133), snapshot first."""
import json, subprocess
T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'
def c(a):
    r = subprocess.run(['curl', '-s', '--max-time', '60', '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + a, capture_output=True, text=True)
    try: return json.loads(r.stdout)
    except Exception: return {'raw': r.stdout[:300]}
lines = ["Passed on Staging (app.staging.shopview.com, Staging Heavy Duty - 9919 → QuickBooks STAGING Canada), 8 Dec 2026 — verified by Mudassir Qamar after the fix for SV-13892; recorded here on the QA lead's decision.",
 "- Mudassir changed the customer's credit term through the Public API to Net 45 (09:37 UTC): the QuickBooks customer's Terms read Net 45.",
 "- He changed it again to Net 15 (09:40 UTC): QuickBooks read Net 15 within about 30 seconds.",
 "- No invoice was sent for it: the QuickBooks open balance did not change.",
 "- His note: https://shopview.atlassian.net/browse/SV-13892?focusedCommentId=83073",
 "- Ticket SV-13892 https://shopview.atlassian.net/browse/SV-13892 (Ready for Production).",
 "- No screenshots: this result rests on Mudassir's written check; I did not see QuickBooks myself this time (sign-ins had expired)."]
out = {}
out['result'] = c(['-X', 'POST', '-H', 'Content-Type: application/json', '--data', json.dumps({'status': 1, 'comment': '\n'.join(lines), 'version': 'staging (8 Dec 2026)'}), f'{B}/run-items/334106/results'])
d = c([f'{B}/cases/10005497']); d = d.get('data', d); json.dump(d, open('recheck/case-10005497-before-prefix-2026-12-08.json', 'w'))
assert d['created_by'] != 1
if d['title'].startswith('SV-13892 - '):
    c(['-X', 'PATCH', '-H', 'Content-Type: application/json', '--data', json.dumps({'title': d['title'][len('SV-13892 - '):]}), f'{B}/cases/10005497'])
n = c([f'{B}/cases/10005497']); n = n.get('data', n); out['title_now'] = n['title']; out['others_unchanged'] = all(n.get(k) == d.get(k) for k in ('preconditions', 'steps', 'expected'))
out['update_version'] = c(['-X', 'POST', '-H', 'Content-Type: application/json', '--data', json.dumps({'case_ids': [10005497]}), f'{B}/runs/66/items/update-version'])
json.dump(out, open('R-s20-posted.json', 'w'), indent=1); print(json.dumps(out)[:800])
