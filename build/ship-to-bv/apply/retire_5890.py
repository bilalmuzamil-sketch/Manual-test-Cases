# Retire C10005890 (QA lead's yes, 23 Dec 2026): Skipped in run 70 with the reason, moved to the retired folder. Fence with tms_results_guard.py.
import sys, os; sys.path.insert(0, os.path.abspath('../../bill-to-bv/tms')); os.chdir('../../bill-to-bv'); from tms_client import TMS
t = TMS(); c = 10005890; k = t.case(c); assert k['created_by'] == 4 and k['automation_status'] != 3
it = {i['case_id']: i for i in t.get_all('/runs/70/items')}[c]
if it['current_status'] == 3: print('result', t.call('POST', f"/run-items/{it['id']}/results", {'status': 6, 'comment': "Retired (Skipped) on the QA lead's decision, 23 Dec 2026: requirements version 38 say that completing a work order does not merge the two assets, and C10007903 checks that."})[0])
if k['section_id'] != 10000260: print('move', t.move_case(c, 10000260)[0], 'from', k['section_id'])
