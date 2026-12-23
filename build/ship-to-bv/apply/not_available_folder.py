# QA lead, 23 Dec 2026: the tests not available on the build go "in "Not Available on Build Folder with Today's date on folder" and the test cases should be marked as RETEST"; C10005682 is retired (folder as in Bill To, 10000202; Skipped in run 70).
# Records each test's own folder first, so it can go back. Usage: not_available_folder.py <record.json> [limit]. Fence with tms_results_guard.py.
import json, sys, os, re, html; REC = os.path.abspath(sys.argv[1]); LIM = int(sys.argv[2]) if len(sys.argv) > 2 else 99; sys.path.insert(0, os.path.abspath('../../bill-to-bv/tms')); os.chdir('../../bill-to-bv'); from tms_client import TMS
t = TMS(); SHIP = 10000170; rec = json.load(open(REC)) if os.path.exists(REC) else {'folders': {}, 'tests': {}}; save = lambda: json.dump(rec, open(REC, 'w'), indent=1)
F = {'na': ('Not Available on Build - 12/23/2026', 'Tests whose feature part is not on the test build yet (QA site sv13430, checked 12/23/2026). Marked Retest in the run. Each test goes back to its own folder when the part arrives and it has been checked.'),
     'ret': ('Skipped - retired, covered by another test', 'Skipped: retired on the QA lead\'s decision (23 Dec 2026). It can never run as written and other tests cover it.')}
for k, (n, d) in F.items():
    if k not in rec['folders']:
        code, r = t.create_section(1, n, SHIP, d); r = r.get('data', r); assert code in (200, 201), (code, r); rec['folders'][k] = r['id']; save()
WAIT = {10005674: 'a "Merge" button on the asset page. Waiting for the Product Owner\'s answer to question 45.', 10005675: 'a "Merge" button on the asset page. Waiting for the Product Owner\'s answer to question 45.', 10005699: 'changing the customer of an invoiced work order. Waiting for the Product Owner\'s answer to question 44.',
  10005698: 'an old paid work order whose status is Complete. Waiting for a developer to set one on the test site.', 10006539: 'an old paid work order whose status is Complete. Waiting for a developer to set one on the test site.',
  10007848: 'the blue "Show all" link. Waiting for Dipesh\'s change.', 10007847: 'documents you can\'t edit listed first. Waiting for Dipesh\'s change.', 10007850: 'the message about more than 500 documents. Waiting for Dipesh\'s change.',
  10007807: 'deleting a tax straight after its only work order is deleted. Waiting for Dipesh\'s change.', 10007829: 'deleting a tax straight after its only part sale is deleted. Waiting for Dipesh\'s change.', 10007830: 'an older version compared with the customer\'s address as it is now. Waiting for Dipesh\'s change.'}
items = {i['case_id']: i for i in t.get_all('/runs/70/items')}
todo = [(c, 'na', 4, f'Retest - not available on the build yet (QA site sv13430, v26.50.4-8e20e02, checked 12/23/2026).\nMissing: {w}\nTo do: run this test again when it arrives.') for c, w in WAIT.items()] + [(10005682, 'ret', 6, 'Retired (Skipped) on the QA lead\'s decision, 23 Dec 2026: the New Work Order window always asks for an asset, so this test can never run as written.\nCovered by C10005681 (a new work order takes the customer\'s default) and C10005686 (part sale).')]
for c, k, st, com in todo[:LIM]:
    r = rec['tests'].setdefault(str(c), {}); case = t.case(c); assert case['created_by'] == 4 and case['automation_status'] != 3
    if 'from' not in r: r['from'] = case['section_id']; save()
    if case['section_id'] != rec['folders'][k]: code, d = t.move_case(c, rec['folders'][k]); r['move'] = code
    if 'result' not in r: code, d = t.call('POST', f"/run-items/{items[c]['id']}/results", {'status': st, 'comment': com}); r['result'] = code; assert code in (200, 201), (code, d)
    r['now'] = t.case(c)['section_id']; save(); print(c, r)
now = {i['case_id']: i for i in t.get_all('/runs/70/items')}; print('entries', len(now), 'status', {c: now[c]['current_status'] for c, *_ in todo[:LIM]})
