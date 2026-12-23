# The tests whose feature part is on the build now: back from "Not Available on Build - 12/23/2026" to their own folders (recorded in not-available-folder-2026-12-23.json; C10007815 from 10000174; C10005594 from "Not runnable by a manual tester" to the Address window folder). They stay Retest in run 70 with a new note, so no earlier result is touched. Usage: back_1223.py <record.json>
import json, sys, os; REC = os.path.abspath(sys.argv[1]); A = json.load(open('../not-available-folder-2026-12-23.json'))['tests']; sys.path.insert(0, os.path.abspath('../../bill-to-bv/tms')); os.chdir('../../bill-to-bv'); from tms_client import TMS
t = TMS(); rec = json.load(open(REC)) if os.path.exists(REC) else {}; save = lambda: json.dump(rec, open(REC, 'w'), indent=1); items = {i['case_id']: i for i in t.get_all('/runs/70/items')}
N = 'Ready to run now. The missing part is on the QA site sv13430 (v26.52.0-4188232); build-verified there on 12/23/2026. Please run this test.'
for c in (10007807, 10007829, 10007847, 10007848, 10007815, 10005594, 10005698, 10007830, 10007850, 10006539):
    r = rec.setdefault(str(c), {}); to = {10007815: 10000174, 10005594: 10000173}.get(c) or A[str(c)]['from']; k = t.case(c); assert k['created_by'] == 4 and k['automation_status'] != 3
    if k['section_id'] != to: r['from'] = k['section_id']; r['move'] = [to, t.move_case(c, to)[0]]; save()
    if 'note' not in r and items[c]['current_status'] == 4: r['note'] = t.call('POST', f"/run-items/{items[c]['id']}/results", {'status': 4, 'comment': N})[0]; save()
    r['now'] = t.case(c)['section_id']; save()
import collections; now = {i['case_id']: i for i in t.get_all('/runs/70/items')}; print({c: (r['now'], r.get('move'), r.get('note'), now[int(c)]['current_status']) for c, r in rec.items()}); print(len(now), collections.Counter(i['current_status'] for i in now.values()))
