# C10007907: hold for question 52 (QA lead's yes, 23 Dec 2026). Marker and checked line only; expected results unchanged.
import sys, os, json; D = sys.argv[1]; os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/../../bill-to-bv'); sys.path.insert(0, 'tms'); from tms_client import TMS
k = TMS().case(10007907); old = '<p>AUTOMATION: Not available on Build to test Yet - Not yet checked against a build</p>'
assert k['created_by'] == 4 and k['automation_status'] != 3 and k['expected'].count(old) == 1
new = ('<p>Last checked against build v26.52.0-4188232 (QA site sv13430) on 12/23/2026.</p><p>AUTOMATION: HOLD - the app merges the two assets here, the requirements say it does not; '
       'released when Chris answers question 52 on the Ship To Questions page</p>')
json.dump({10007907: {'expected': k['expected'].replace(old, new)}}, open(D + '/plan.json', 'w')); json.dump({10007907: {'base_version': k['version_no'], 'updated_by': k['updated_by']}}, open(D + '/plan-info.json', 'w'))
