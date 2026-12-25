#!/usr/bin/env python3
"""tms_unstage.py — 10 Dec 2026: UNDO a Rule 144 move to Staging (credit-terms/run66/tms_staging.py) once the missing feature has been made available on
the QA branch (e.g. the Public API "openapi" organization feature switched on, L0799). For each case: the title loses its "Staging - " prefix and the
preconditions lose the first paragraph that says "... not enabled on the QA branch, will be tested on Staging environment"; the run item is moved to the
new case version. Nothing else is sent — the Expected field is never touched (Rule 114) and is checked unchanged after; Vladimir's cases are refused (38).
The result itself (Passed/Failed …) is posted separately (tms_plain_result.py), so the run shows why the test is back on the QA branch.
Usage: RUN=62 python3 build/testing-tools/tms_unstage.py <case_id> [<case_id> …] [--dry]"""
import json, os, re, subprocess, sys
import os as _o, sys as _s; _s.path.insert(0, _o.path.join(_o.popen('git rev-parse --show-toplevel').read().strip(), 'build/testing-tools')); import case_edit_guard
T = open('/tmp/tms/token').read().strip(); B = 'https://tms.shopview.com/api/v1'; RUN = os.environ.get('RUN', '62')
def call(m, url, body=None):
    a = ['curl', '-s', '--max-time', '90', '-X', m, '-H', 'Authorization: Bearer ' + T, '-H', 'Accept: application/json']
    if body is not None: a += ['-H', 'Content-Type: application/json', '--data', json.dumps(body)]
    r = subprocess.run(a + [B + url], capture_output=True, text=True)
    try: return json.loads(r.stdout)
    except Exception: return {'raw': r.stdout[:300]}
dry = '--dry' in sys.argv; LINE = re.compile(r"^\s*<p>[^<]*not enabled on the QA branch[^<]*?,? will be tested on Staging environment\.?</p>\s*", re.I)  # 10 Dec: also "... QA branch (its accounting service is unavailable there), will be ..."
for cid in [a for a in sys.argv[1:] if a.isdigit()]:
    c = call('GET', f'/cases/{cid}'); c = c.get('data', c); o = {'case': cid}
    if str(c.get('created_by')) in ('1', '2'): print(json.dumps({**o, 'skip': 'Vladimir (Rule 38)'})); continue
    title = re.sub(r'^Staging - ', '', c['title']); m = re.match(r'^((?:SV-\d+(?:, SV-\d+)* - )?)Staging - (.*)$', c['title'])
    if m: title = m.group(1) + m.group(2)
    pre = LINE.sub('', c.get('preconditions') or '', count=1); o.update(title_from=c['title'], title_to=title, pre_line_removed=pre != (c.get('preconditions') or ''))
    if title == c['title'] and not o['pre_line_removed']: print(json.dumps({**o, 'note': 'nothing to undo'})); continue
    if not dry:
        case_edit_guard.require(cid, 'title and set-up'); r = call('PATCH', f'/cases/{cid}', {'title': title, 'preconditions': pre}); after = call('GET', f'/cases/{cid}'); after = after.get('data', after)
        o.update(read_back=after.get('title'), ok=after.get('title') == title and not LINE.match(after.get('preconditions') or ''), expected_unchanged=after.get('expected') == c.get('expected'),
                 update_version=call('POST', f'/runs/{RUN}/items/update-version', {'case_ids': [int(cid)]}))
    print(json.dumps(o, ensure_ascii=False)[:500])
