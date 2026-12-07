"""tms_ruling_edits_2026-12-07.py — Rule 114(d)/(c), QA lead 7 Dec 2026 ("1. a", the permission named to cover these three too): tests passed on his 4 Dec production
ruling get the one Expected line that the ruling changed, stated as the screen behaves, with his ruling as one dated line. Only that phrase is replaced; read back."""
import json, subprocess
T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'
def c(a):
    r = subprocess.run(['curl', '-s', '--max-time', '60', '-H', f'Authorization: Bearer {T}', '-H', 'Accept: application/json'] + a, capture_output=True, text=True)
    try: return json.loads(r.stdout)
    except Exception: return {'raw': r.stdout[:200]}
snap = json.load(open('recheck/ruling-cases-before-2026-12-07.json'))
RUL = 'QA lead, 4 Dec 2026: expected, because production behaves the same way.'
E = {
 '333965': [('The invoice is still listed on the Finance tab.', 'Closing the window takes the invoice back off: the work order is back to Complete and Create Invoice shows again. ' + RUL)],
 '333921': [('The invoice stays (it is not removed, unlike a COD invoice).', 'Closing the window takes the invoice back off, as for a Net 30 customer: the work order is back to Complete and Create Invoice shows again. ' + RUL)],
 '333935': [('The report holds nothing for this invoice (nothing was sent).', 'The report lists the invoice as not sent, with the message “QuickBooks needs to be reconnected…”. ' + RUL)],
}
out = {}
for k, reps in E.items():
    d = snap[k]; e = d['expected']; n = {}
    for old, new in reps:
        n[old] = e.count(old); assert e.count(old) >= 1, (k, old)
        e = e.replace(old, new)
    c(['-X', 'PATCH', '-H', 'Content-Type: application/json', '--data', json.dumps({'expected': e}), f"{B}/cases/{d['id']}"])
    bk = c([f"{B}/cases/{d['id']}"]); bk = bk.get('data', bk)
    out[k] = {'replaced': n, 'expected_ok': bk['expected'] == e, 'steps_same': bk['steps'] == d['steps'], 'pre_same': bk['preconditions'] == d['preconditions'], 'title_same': bk['title'] == d['title']}
out['update_version'] = c(['-X', 'POST', '-H', 'Content-Type: application/json', '--data', json.dumps({'case_ids': [snap[k]['id'] for k in E]}), f'{B}/runs/66/items/update-version'])
json.dump(out, open('recheck/ruling-edits-2026-12-07.json', 'w'), indent=1); print(json.dumps(out))
