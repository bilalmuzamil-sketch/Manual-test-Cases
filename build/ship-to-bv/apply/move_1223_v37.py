# After plan_1223_v37b.py: the ten tests whose rule is not on the site yet go to "Not Available on Build - 12/23/2026" and are marked Retest; C10005674, C10005675, C10005699 (already Retest) get a "ready to run" note; C10007838 gets its Passed result. Usage: move_1223_v37.py <record.json> <plan dir>
import json, sys, os; REC, D = map(os.path.abspath, sys.argv[1:3]); sys.path.insert(0, os.path.abspath('../../bill-to-bv/tms')); os.chdir('../../bill-to-bv'); from tms_client import TMS
t = TMS(); rec = json.load(open(REC)) if os.path.exists(REC) else {}; save = lambda: json.dump(rec, open(REC, 'w'), indent=1); items = {i['case_id']: i for i in t.get_all('/runs/70/items')}; MISS = {int(k): v for k, v in json.load(open(D + '/miss.json')).items()}
def res(c, st, com):
    r = rec.setdefault(str(c), {})
    if 'result' not in r: code, d = t.call('POST', f"/run-items/{items[c]['id']}/results", {'status': st, 'comment': com}); assert code in (200, 201), (code, d); r['result'] = [st, code]; save()
for c, m in MISS.items():
    r = rec.setdefault(str(c), {}); k = t.case(c); assert k['created_by'] == 4 and k['automation_status'] != 3
    if k['section_id'] != 10000259: r['from'] = k['section_id']; r['move'] = t.move_case(c, 10000259)[0]; save()
    if items[c]['current_status'] in (3, 4): res(c, 4, f'Retest - not available on the build yet (QA site sv13430, v26.52.0-4188232, checked 12/23/2026).\nMissing: {m}.\nWaiting for Dipesh\'s change (asked 12/23/2026). Run this test when it arrives.')
for c in (10005674, 10005675, 10005699):
    if items[c]['current_status'] == 4: res(c, 4, 'Ready to run now. The test follows the Product Owner\'s answer of 12/23/2026 and was build-verified on the QA site sv13430 (v26.52.0-4188232) on 12/23/2026. Please run this test.')
if items[10007838]['current_status'] == 3: res(10007838, 1, 'Run for the tester in the test browser on QA site sv13430, v26.50.4-8e20e02, 12/23/2026, on our own test records.\nSeen: both credits (CM-4417 of a work order, CM-4420 of a part sale) are in QuickBooks QA 1 CA as credit memos, and the shipping address QuickBooks holds on each reads "1316 Ellis Street", "Unit 5", "Kelowna British Columbia", "V1Y 8F6". QuickBooks does not display the country of a Canadian address.')
import collections; now = {i['case_id']: i for i in t.get_all('/runs/70/items')}; print({c: (r.get('move'), r.get('result'), now[int(c)]['current_status']) for c, r in rec.items()}); print(len(now), collections.Counter(i['current_status'] for i in now.values()))
