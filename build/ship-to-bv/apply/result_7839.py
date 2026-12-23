# Passed result for C10007839 in run 70, like the 14 others run for the tester (results_sixteen.py). Skips if the entry already has a result.
import sys, os; sys.path.insert(0, os.path.abspath('../../bill-to-bv/tms')); os.chdir('../../bill-to-bv'); from tms_client import TMS
t = TMS(); i = {x['case_id']: x for x in t.get_all('/runs/70/items')}[10007839]
if i['current_status'] == 3: print(t.call('POST', f"/run-items/{i['id']}/results", {'status': 1, 'comment': 'Run for the tester in the test browser on QA site sv13430, v26.50.4-8e20e02, 12/23/2026, on our own test records.\nSeen: both credits (CM-4418 of a work order, CM-4419 of a part sale) are in QuickBooks QA 1 US as credit memos, and the shipping address QuickBooks holds on each reads "9 Frank H Ogawa Plaza", "Unit 5", "Oakland, California 94612 USA".'})[0])
else: print('has a result already', i['current_status'])
