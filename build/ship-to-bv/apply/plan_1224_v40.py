# 24 Dec 2026, QA lead's yes for C10007907 and C10005674 "if not already corrected by the other session". Both were (02:36 UTC, versions 3 and 8) and both are right:
# C10005674 left alone; C10007907 only loses the two requirement codes from the text testers read (Rule 115; its References field keeps them).
import sys, os, json; D = sys.argv[1]; os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/../../bill-to-bv'); sys.path.insert(0, 'tms'); from tms_client import TMS
k = TMS().case(10007907); assert k['created_by'] == 4 and k['automation_status'] != 3 and k['version_no'] == 3 and 'S7-R10' in k['refs']; e = k['expected']
for a in (' (S7-R10, version 40)', ' (S7-R10)'): assert e.count(a) == 1, a; e = e.replace(a, '')
json.dump({10007907: {'expected': e}}, open(D + '/plan.json', 'w')); json.dump({10007907: {'base_version': 3, 'updated_by': k['updated_by']}}, open(D + '/plan-info.json', 'w')); print('plan ready')
