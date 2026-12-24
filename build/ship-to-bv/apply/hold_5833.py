# C10005833: hold for question 57 (QA lead's yes, 24 Dec 2026, only if no other session edited or attempted it). Marker only; build line and expected results unchanged.
import sys, os, json; D = sys.argv[1]; os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/../../bill-to-bv'); sys.path.insert(0, 'tms'); from tms_client import TMS
t = TMS(); k = t.case(10005833); old = '<p>AUTOMATION: READY</p>'; it = [i for i in t.get_all('/runs/70/items') if i['case_id'] == 10005833]
assert k['version_no'] == 3 and k['updated_by'] == 4 and k['created_by'] == 4 and k['automation_status'] != 3 and k['expected'].count(old) == 1 and k['expected'].endswith(old)
assert len(it) == 1 and it[0]['current_status'] == 3 and not it[0]['latest_result']
new = ('<p>AUTOMATION: HOLD - the requirements do not say how a very long Ship To name shows on the work order Customer card; '
       'released when Chris answers question 57 on the Ship To Questions page</p>')
json.dump({10005833: {'expected': k['expected'].replace(old, new)}}, open(D + '/plan.json', 'w')); json.dump({10005833: {'base_version': k['version_no'], 'updated_by': k['updated_by']}}, open(D + '/plan-info.json', 'w')); print('planned')
