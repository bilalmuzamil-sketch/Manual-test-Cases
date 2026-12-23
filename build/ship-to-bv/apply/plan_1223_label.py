# C10005765, C10007834: the invoice is paid, so "New Payment" is not on the page (seen in w229, w92). Same label as in C10007905. Steps only.
import sys, os, json; D = sys.argv[1]; os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/../../bill-to-bv'); sys.path.insert(0, 'tms'); from tms_client import TMS
t = TMS(); P = {}; I = {}
for c in (10005765, 10007834):
    k = t.case(c); assert k['created_by'] == 4 and k['automation_status'] != 3; s = k['steps']; Q = '&#34;' if '&#34;New Payment' in s else '"'; a = f'the three dots beside {Q}New Payment{Q} on the Finance tab'; assert s.count(a) == 1, s[:900]
    P[c] = {'steps': s.replace(a, f'the last three dots at the top right of the Finance tab (beside the gear; a paid work order shows no {Q}New Payment{Q})')}; I[c] = {'base_version': k['version_no'], 'updated_by': k['updated_by']}
json.dump(P, open(D + '/plan.json', 'w')); json.dump(I, open(D + '/plan-info.json', 'w')); print(len(P))
