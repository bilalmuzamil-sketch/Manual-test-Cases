# The four US tax tests after the test-writing session's change of 14:14 UTC (which QuickBooks tax ShopView's tax is matched to). Seen 23 Dec: Settings → QuickBooks → "ShopView Taxes" offers TAX, California and Out of scope (w227); QuickBooks lists a California agency and no Texas one (qb4). Only the checked line and marker change.
import sys, os, re, json; D = sys.argv[1]; os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/../../bill-to-bv'); sys.path.insert(0, 'tms'); from tms_client import TMS
t = TMS(); P = {}; I = {}
for c in (10005767, 10005768, 10007835, 10007902):
    k = t.case(c); assert k['created_by'] == 4 and k['automation_status'] != 3 and 'Not yet checked against a build' in k['expected']
    e, n = re.subn(r'<p>AUTOMATION: [^<]*</p>\s*$', '<p>Last checked against build v26.52.0-4188232 (QA site sv13430) on 12/23/2026.</p><p>AUTOMATION: READY</p>', k['expected']); assert n == 1; P[c] = {'expected': e}; I[c] = {'base_version': k['version_no'], 'updated_by': k['updated_by']}
json.dump(P, open(D + '/plan.json', 'w')); json.dump(I, open(D + '/plan-info.json', 'w')); print(len(P))
