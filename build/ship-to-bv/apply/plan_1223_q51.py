# C10007903, C10005890 on hold for question 51 (QA lead: yes, 23 Dec 2026). Checked line and marker only; expected results stay.
import sys, os, re, json; D = sys.argv[1]; os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/../../bill-to-bv'); sys.path.insert(0, 'tms'); from tms_client import TMS
t = TMS(); P = {}; I = {}; new = '<p>Last checked against build v26.52.0-4188232 (QA site sv13430) on 12/23/2026.</p><p>AUTOMATION: HOLD - waiting for the product owner\'s answer to Ship To question 51 (do two assets merge while completing a work order)</p>'
for c in (10007903, 10005890):
    k = t.case(c); assert k['created_by'] == 4 and k['automation_status'] != 3; e, n = re.subn(r'(?:<p>(?:Partly|Last) checked[^<]*</p>\s*)?<p>AUTOMATION: [^<]*</p>\s*$', lambda m: new, k['expected']); assert n == 1, c
    P[c] = {'expected': e}; I[c] = {'base_version': k['version_no'], 'updated_by': k['updated_by']}
json.dump(P, open(D + '/plan.json', 'w')); json.dump(I, open(D + '/plan-info.json', 'w')); print(len(P))
