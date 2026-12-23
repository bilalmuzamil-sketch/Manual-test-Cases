# The two QuickBooks credit tests, read 23 Dec 2026 with probe/qb9_credits.mjs. C10007839: all seen. C10007838: all but the country, which QuickBooks never displays for a Canadian address. Checked line + marker only.
import json, sys, re, os; D = os.path.abspath(sys.argv[1]); os.makedirs(D, exist_ok=True); sys.path.insert(0, os.path.abspath('../../bill-to-bv/tms')); os.chdir('../../bill-to-bv'); from tms_client import TMS
t = TMS(); B = 'build v26.50.4-8e20e02 (QA site sv13430) on 12/23/2026'; H = '<p>AUTOMATION: HOLD - not manually testable (developer/automated check only); '
N = {10007839: f'<p>Last checked against {B}.</p>{H}run for the tester in the test browser on 12/23/2026</p>',
 10007838: f'<p>Partly checked against {B}; not seen: the country, which QuickBooks does not display for a Canadian address.</p>{H}released by the QA lead&#039;s decision on the country (asked 12/23/2026)</p>'}
P, I = {}, {}
for c, x in N.items():
    k = t.case(c); assert k['created_by'] == 4 and k['automation_status'] != 3; e, n = re.subn(r'<p>Partly checked against build [^<]*</p>\s*<p>AUTOMATION: [^<]*</p>\s*$', x, k['expected']); assert n == 1; P[c] = {'expected': e}; I[c] = {'base_version': k['version_no'], 'updated_by': k['updated_by']}
json.dump(P, open(f'{D}/plan.json', 'w')); json.dump(I, open(f'{D}/plan-info.json', 'w')); print('planned', len(P))
