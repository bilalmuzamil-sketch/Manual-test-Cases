# C10005589, C10005590, C10005591: last line only, READY -> HOLD until Ship To is on Staging (QA lead's yes, 24 Dec 2026). Everything the other session wrote stays.
import sys, os, json; D = sys.argv[1]; os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/../../bill-to-bv'); sys.path.insert(0, 'tms'); from tms_client import TMS
t = TMS(); old = '<p>AUTOMATION: READY</p>'; P, I = {}, {}
new = '<p>AUTOMATION: HOLD - Google address suggestions do not open on the QA site sv13430; released when Ship To is on Staging, where they work</p>'
for c in (10005589, 10005590, 10005591):
    k = t.case(c); assert k['version_no'] == 4 and k['updated_by'] == 4 and k['created_by'] == 4 and k['automation_status'] != 3 and k['title'].startswith('Staging - ')
    assert k['expected'].count(old) == 1 and k['expected'].endswith(old)
    P[c] = {'expected': k['expected'][:-len(old)] + new}; I[c] = {'base_version': k['version_no'], 'updated_by': k['updated_by']}
json.dump(P, open(D + '/plan.json', 'w')); json.dump(I, open(D + '/plan-info.json', 'w')); print('planned', len(P))
