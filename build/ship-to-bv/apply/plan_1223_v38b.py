# C10007908, C10007909, C10007913 build-verified on sv13430 (walk w231, 23 Dec 2026): checked line and marker only.
import sys, os, json; D = sys.argv[1]; os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/../../bill-to-bv'); sys.path.insert(0, 'tms'); from tms_client import TMS
t = TMS(); P = {}; I = {}; old = '<p>AUTOMATION: Not available on Build to test Yet - Not yet checked against a build</p>'
for c in (10007908, 10007909, 10007913):
    k = t.case(c); assert k['created_by'] == 4 and k['automation_status'] != 3 and k['expected'].count(old) == 1, c
    P[c] = {'expected': k['expected'].replace(old, '<p>Last checked against build v26.52.0-4188232 (QA site sv13430) on 12/23/2026.</p><p>AUTOMATION: READY</p>')}; I[c] = {'base_version': k['version_no'], 'updated_by': k['updated_by']}
json.dump(P, open(D + '/plan.json', 'w')); json.dump(I, open(D + '/plan-info.json', 'w')); print(len(P))
