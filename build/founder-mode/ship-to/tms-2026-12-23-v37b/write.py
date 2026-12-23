#!/usr/bin/env python3
"""Ship To - QA lead's yes of 23 Dec 2026 ("Yes, do both for Ship To"): one sentence added to C10007838 and C10007905; run 70 entries of C10005674, C10005675,
C10005699 (they hold a Retest result, approved by name) and of the two edited cases (no result) moved to the newest wording. Dry run unless --apply."""
import sys, json
sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools')
from tms_client import TMS, case_payload
F = ('title', 'template', 'preconditions', 'steps', 'steps_separated', 'expected', 'priority', 'is_deferred', 'type', 'automation_status', 'automation_type', 'test_layer', 'refs')
t = TMS(log_path='ops.jsonl'); B = json.load(open('snap-before.json')); get = lambda i: (lambda d: d.get('data', d))(t.case(i))
OLD = 'and the country Canada.</li>'; NEW = 'and the country Canada. QuickBooks does not show the country of a Canadian address.</li>'
plan, copy = {}, {}
for i in (10007838, 10007905):
    c = get(i); copy[i] = c
    if c['version_no'] != B['case_state'][str(i)]['version_no'] or c['expected'].count(OLD) != 1: sys.exit('REFUSED %d' % i)
    plan[i] = {k: c[k] for k in F if c.get(k) is not None}; plan[i]['expected'] = c['expected'].replace(OLD, NEW)
json.dump(copy, open('before-copy.json', 'w'), indent=1, ensure_ascii=False)
if '--apply' not in sys.argv: print('DRY RUN ok'); sys.exit()
for i, new in plan.items():
    code, _ = t.update_case(i, case_payload(**new)); b = get(i); bad = [k for k in F if b.get(k) != (new.get(k) if k in new else copy[i].get(k))]
    t.log('verify_update', i, code, bad or 'OK'); print(i, code, 'v%s' % b['version_no'], bad or 'OK')
    if code >= 300 or bad: sys.exit('STOP')
ids = [10005674, 10005675, 10005699, 10007838, 10007905]
code, d = t.call('POST', '/runs/70/items/update-version', {'case_ids': ids}); t.log('update_run_item_versions', 70, code, json.dumps(ids)); print('run 70', code)
